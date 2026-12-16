
"""Unit tests for the serverless calculator Lambda function."""

import json
import sys
import unittest
from pathlib import Path
from unittest.mock import patch

SCRIPTS_DIR = Path(__file__).resolve().parents[1] / "scripts"
sys.path.insert(0, str(SCRIPTS_DIR))

import calculator_function as calculator


def create_event(operation="add", num1="10", num2="10"):
    """Generate a simulated API Gateway request event."""
    return {
        "queryStringParameters": {
            "operation": operation,
            "num1": num1,
            "num2": num2
        }
    }


class TestCalculatorFunction(unittest.TestCase):
    """Validate calculator logic and Lambda HTTP responses."""

    def assert_success(self, event, expected_result):
        """Verify a successful calculation response."""
        response = calculator.lambda_handler(event, None)
        body = json.loads(response["body"])

        self.assertEqual(response["statusCode"], 200)
        self.assertEqual(body["status"], "success")
        self.assertEqual(
            body["operation"],
            event["queryStringParameters"]["operation"]
        )
        self.assertAlmostEqual(
            body["result"],
            expected_result
        )

    def assert_error(self, event, expected_message):
        """Verify an invalid request response."""
        response = calculator.lambda_handler(event, None)
        body = json.loads(response["body"])

        self.assertEqual(response["statusCode"], 400)
        self.assertEqual(body["status"], "error")
        self.assertEqual(body["message"], expected_message)

    def test_addition(self):
        self.assert_success(
            create_event("add", "10", "10"),
            20.0
        )

    def test_subtraction(self):
        self.assert_success(
            create_event("subtract", "20", "5"),
            15.0
        )

    def test_multiplication(self):
        self.assert_success(
            create_event("multiply", "6", "7"),
            42.0
        )

    def test_division(self):
        self.assert_success(
            create_event("divide", "20", "4"),
            5.0
        )

    def test_negative_numbers(self):
        self.assert_success(
            create_event("add", "-10", "5"),
            -5.0
        )

    def test_decimal_numbers(self):
        self.assert_success(
            create_event("add", "0.1", "0.2"),
            0.3
        )

    def test_division_by_zero(self):
        self.assert_error(
            create_event("divide", "10", "0"),
            "Division by zero is not allowed."
        )

    def test_unsupported_operation(self):
        self.assert_error(
            create_event("modulo", "10", "3"),
            "Unsupported arithmetic operation."
        )

    def test_missing_operation(self):
        event = create_event()
        del event["queryStringParameters"]["operation"]

        self.assert_error(
            event,
            "Unsupported arithmetic operation."
        )

    def test_missing_numeric_parameter(self):
        event = create_event()
        del event["queryStringParameters"]["num2"]

        self.assert_error(
            event,
            "Two valid numeric values are required."
        )

    def test_invalid_numeric_input(self):
        self.assert_error(
            create_event("add", "invalid", "10"),
            "Two valid numeric values are required."
        )

    def test_missing_query_parameters(self):
        self.assert_error(
            {},
            "Query parameters are required."
        )

    def test_invalid_event_structure(self):
        self.assert_error(
            None,
            "Invalid request event."
        )

    def test_nan_input(self):
        self.assert_error(
            create_event("add", "NaN", "10"),
            "Numeric values must be finite."
        )

    def test_infinity_input(self):
        self.assert_error(
            create_event("add", "Infinity", "10"),
            "Numeric values must be finite."
        )

    def test_numeric_result_overflow(self):
        self.assert_error(
            create_event("multiply", "1e308", "1e308"),
            "Calculation exceeds the supported numeric range."
        )

    @patch("calculator_function.calculate")
    def test_unexpected_internal_error(self, mock_calculate):
        mock_calculate.side_effect = RuntimeError(
            "Simulated internal failure."
        )

        response = calculator.lambda_handler(
            create_event(),
            None
        )

        body = json.loads(response["body"])

        self.assertEqual(response["statusCode"], 500)
        self.assertEqual(body["status"], "error")
        self.assertEqual(
            body["message"],
            "An internal server error occurred."
        )

        self.assertNotIn(
            "Simulated internal failure",
            response["body"]
        )

    def test_json_response_structure(self):
        response = calculator.lambda_handler(
            create_event(),
            None
        )

        self.assertEqual(
            response["headers"]["Content-Type"],
            "application/json"
        )

        self.assertIsInstance(response["body"], str)

        body = json.loads(response["body"])

        self.assertEqual(
            set(body.keys()),
            {"status", "operation", "result"}
        )

        self.assertIsInstance(body["result"], float)


if __name__ == "__main__":
    unittest.main()