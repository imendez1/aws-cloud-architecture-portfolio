
"""Unit tests for the EC2 instance resizing Lambda function."""

import sys
import unittest
from pathlib import Path
from unittest.mock import MagicMock, call, patch

from botocore.exceptions import ClientError

SCRIPTS_DIR = Path(__file__).resolve().parents[1] / "scripts"
sys.path.insert(0, str(SCRIPTS_DIR))

import resize_ec2_instance as resize


INSTANCE_ID = "i-0123456789abcdef0"
ORIGINAL_TYPE = "t3.micro"
TARGET_TYPE = "t3.small"


def instance_response(instance_type, state):
    """Generate a simulated EC2 DescribeInstances response."""
    return {
        "Reservations": [
            {
                "Instances": [
                    {
                        "InstanceId": INSTANCE_ID,
                        "InstanceType": instance_type,
                        "State": {
                            "Name": state
                        }
                    }
                ]
            }
        ]
    }


class TestResizeEC2Instance(unittest.TestCase):
    """Validate EC2 resizing logic without live AWS API calls."""

    def setUp(self):
        self.ec2 = MagicMock()

        self.event = {
            "instanceId": INSTANCE_ID,
            "targetInstanceType": TARGET_TYPE
        }

    def test_valid_event(self):
        result = resize.validate_event(self.event)

        self.assertEqual(
            result,
            (INSTANCE_ID, TARGET_TYPE)
        )

    def test_invalid_instance_id(self):
        self.event["instanceId"] = "invalid-instance"

        with self.assertRaises(ValueError):
            resize.validate_event(self.event)

    def test_missing_target_instance_type(self):
        del self.event["targetInstanceType"]

        with self.assertRaises(ValueError):
            resize.validate_event(self.event)

    def test_invalid_target_instance_type(self):
        self.event["targetInstanceType"] = "invalid-type"

        with self.assertRaises(ValueError):
            resize.validate_event(self.event)

    def test_resize_running_instance(self):
        self.ec2.describe_instances.side_effect = [
            instance_response(ORIGINAL_TYPE, "running"),
            instance_response(TARGET_TYPE, "running")
        ]

        result = resize.resize_instance(
            self.ec2,
            INSTANCE_ID,
            TARGET_TYPE
        )

        self.assertEqual(result["status"], "success")
        self.assertEqual(
            result["previousInstanceType"],
            ORIGINAL_TYPE
        )
        self.assertEqual(
            result["currentInstanceType"],
            TARGET_TYPE
        )
        self.assertEqual(result["currentState"], "running")

        self.assertEqual(
            self.ec2.mock_calls,
            [
                call.describe_instances(
                    InstanceIds=[INSTANCE_ID]
                ),
                call.stop_instances(
                    InstanceIds=[INSTANCE_ID]
                ),
                call.get_waiter("instance_stopped"),
                call.get_waiter().wait(
                    InstanceIds=[INSTANCE_ID],
                    WaiterConfig={
                        "Delay": 5,
                        "MaxAttempts": 40
                    }
                ),
                call.modify_instance_attribute(
                    InstanceId=INSTANCE_ID,
                    InstanceType={"Value": TARGET_TYPE}
                ),
                call.start_instances(
                    InstanceIds=[INSTANCE_ID]
                ),
                call.get_waiter("instance_running"),
                call.get_waiter().wait(
                    InstanceIds=[INSTANCE_ID],
                    WaiterConfig={
                        "Delay": 5,
                        "MaxAttempts": 40
                    }
                ),
                call.describe_instances(
                    InstanceIds=[INSTANCE_ID]
                )
            ]
        )

    def test_resize_stopped_instance(self):
        self.ec2.describe_instances.side_effect = [
            instance_response(ORIGINAL_TYPE, "stopped"),
            instance_response(TARGET_TYPE, "stopped")
        ]

        result = resize.resize_instance(
            self.ec2,
            INSTANCE_ID,
            TARGET_TYPE
        )

        self.assertEqual(result["status"], "success")
        self.assertEqual(result["currentState"], "stopped")

        self.ec2.modify_instance_attribute.assert_called_once_with(
            InstanceId=INSTANCE_ID,
            InstanceType={"Value": TARGET_TYPE}
        )

        self.ec2.stop_instances.assert_not_called()
        self.ec2.start_instances.assert_not_called()
        self.ec2.get_waiter.assert_not_called()

    def test_instance_type_already_matches(self):
        self.ec2.describe_instances.return_value = (
            instance_response(TARGET_TYPE, "running")
        )

        result = resize.resize_instance(
            self.ec2,
            INSTANCE_ID,
            TARGET_TYPE
        )

        self.assertEqual(result["status"], "no_change")
        self.assertEqual(result["instanceType"], TARGET_TYPE)

        self.ec2.stop_instances.assert_not_called()
        self.ec2.modify_instance_attribute.assert_not_called()
        self.ec2.start_instances.assert_not_called()

    def test_unsupported_instance_state(self):
        self.ec2.describe_instances.return_value = (
            instance_response(ORIGINAL_TYPE, "pending")
        )

        with self.assertRaises(ValueError):
            resize.resize_instance(
                self.ec2,
                INSTANCE_ID,
                TARGET_TYPE
            )

        self.ec2.modify_instance_attribute.assert_not_called()
        self.ec2.stop_instances.assert_not_called()
        self.ec2.start_instances.assert_not_called()

    def test_instance_type_verification_failure(self):
        self.ec2.describe_instances.side_effect = [
            instance_response(ORIGINAL_TYPE, "stopped"),
            instance_response(ORIGINAL_TYPE, "stopped")
        ]

        with self.assertRaisesRegex(
            RuntimeError,
            "Instance type verification failed"
        ):
            resize.resize_instance(
                self.ec2,
                INSTANCE_ID,
                TARGET_TYPE
            )

    def test_instance_state_verification_failure(self):
        self.ec2.describe_instances.side_effect = [
            instance_response(ORIGINAL_TYPE, "running"),
            instance_response(TARGET_TYPE, "stopped")
        ]

        with self.assertRaisesRegex(
            RuntimeError,
            "Instance state verification failed"
        ):
            resize.resize_instance(
                self.ec2,
                INSTANCE_ID,
                TARGET_TYPE
            )

    @patch("resize_ec2_instance.boto3.client")
    def test_aws_api_failure(self, mock_client):
        mock_client.return_value = self.ec2

        self.ec2.describe_instances.return_value = (
            instance_response(ORIGINAL_TYPE, "stopped")
        )

        self.ec2.modify_instance_attribute.side_effect = ClientError(
            {
                "Error": {
                    "Code": "UnauthorizedOperation",
                    "Message": "Simulated permission failure."
                }
            },
            "ModifyInstanceAttribute"
        )

        with self.assertRaises(ClientError):
            resize.lambda_handler(self.event, None)

        self.ec2.start_instances.assert_not_called()

    @patch("resize_ec2_instance.boto3.client")
    def test_lambda_handler_invocation(self, mock_client):
        mock_client.return_value = self.ec2

        self.ec2.describe_instances.side_effect = [
            instance_response(ORIGINAL_TYPE, "stopped"),
            instance_response(TARGET_TYPE, "stopped")
        ]

        result = resize.lambda_handler(self.event, None)

        mock_client.assert_called_once_with("ec2")

        self.assertEqual(result["status"], "success")
        self.assertEqual(
            result["currentInstanceType"],
            TARGET_TYPE
        )


if __name__ == "__main__":
    unittest.main()