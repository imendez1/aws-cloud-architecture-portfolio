
"""Automate EC2 vertical scaling through an AWS Lambda function."""

import logging
import re

import boto3
from botocore.exceptions import BotoCoreError, ClientError

logger = logging.getLogger(__name__)
logger.setLevel(logging.INFO)


def validate_event(event):
    """Validate the required Lambda event parameters."""
    if not isinstance(event, dict):
        raise ValueError("Event must be a JSON object.")

    instance_id = event.get("instanceId")
    target_type = event.get("targetInstanceType")

    if not isinstance(instance_id, str) or not re.fullmatch(
        r"i-(?:[0-9a-f]{8}|[0-9a-f]{17})", instance_id
    ):
        raise ValueError("A valid EC2 instance ID is required.")

    if not isinstance(target_type, str) or not re.fullmatch(
        r"[a-z0-9-]+\.[a-z0-9-]+", target_type
    ):
        raise ValueError("A valid target instance type is required.")

    return instance_id, target_type


def get_instance_details(ec2, instance_id):
    """Retrieve the current instance type and operational state."""
    response = ec2.describe_instances(
        InstanceIds=[instance_id]
    )

    instance = response["Reservations"][0]["Instances"][0]

    return {
        "instanceType": instance["InstanceType"],
        "state": instance["State"]["Name"]
    }


def wait_for_state(ec2, instance_id, state):
    """Wait until the instance reaches the requested state."""
    logger.info(
        "Waiting for instance %s to become %s",
        instance_id,
        state
    )

    waiter = ec2.get_waiter(f"instance_{state}")

    waiter.wait(
        InstanceIds=[instance_id],
        WaiterConfig={
            "Delay": 5,
            "MaxAttempts": 40
        }
    )


def resize_instance(ec2, instance_id, target_type):
    """Resize an EC2 instance and preserve its original power state."""
    details = get_instance_details(ec2, instance_id)

    original_type = details["instanceType"]
    original_state = details["state"]

    logger.info(
        "Instance=%s CurrentType=%s TargetType=%s State=%s",
        instance_id,
        original_type,
        target_type,
        original_state
    )

    if original_state not in ("running", "stopped"):
        raise ValueError(
            f"Cannot resize an instance in the {original_state} state."
        )

    if original_type == target_type:
        return {
            "status": "no_change",
            "instanceId": instance_id,
            "instanceType": original_type,
            "state": original_state
        }

    if original_state == "running":
        logger.info("Stopping instance %s", instance_id)

        ec2.stop_instances(
            InstanceIds=[instance_id]
        )

        wait_for_state(ec2, instance_id, "stopped")

    logger.info(
        "Changing instance type from %s to %s",
        original_type,
        target_type
    )

    ec2.modify_instance_attribute(
        InstanceId=instance_id,
        InstanceType={"Value": target_type}
    )

    if original_state == "running":
        logger.info("Restarting instance %s", instance_id)

        ec2.start_instances(
            InstanceIds=[instance_id]
        )

        wait_for_state(ec2, instance_id, "running")

    final_details = get_instance_details(ec2, instance_id)

    if final_details["instanceType"] != target_type:
        raise RuntimeError("Instance type verification failed.")

    if final_details["state"] != original_state:
        raise RuntimeError("Instance state verification failed.")

    logger.info("Instance resizing completed successfully.")

    return {
        "status": "success",
        "instanceId": instance_id,
        "previousInstanceType": original_type,
        "currentInstanceType": final_details["instanceType"],
        "previousState": original_state,
        "currentState": final_details["state"]
    }


def lambda_handler(event, context):
    """AWS Lambda entry point."""
    try:
        instance_id, target_type = validate_event(event)

        ec2 = boto3.client("ec2")

        return resize_instance(
            ec2,
            instance_id,
            target_type
        )

    except (ValueError, RuntimeError, ClientError, BotoCoreError):
        logger.exception("EC2 resizing operation failed.")
        raise