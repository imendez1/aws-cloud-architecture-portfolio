
"""Serverless calculator backend for Amazon API Gateway and AWS Lambda."""

import json
import logging
import math
import operator

logger = logging.getLogger(__name__)
logger.setLevel(logging.INFO)

OPERATIONS = {
    "add": operator.add,
    "subtract": operator.sub,
    "multiply": operator.mul,
    "divide": operator.truediv
}


def build_response(status_code, payload):
    """Build a JSON response compatible with API Gateway."""
    return {
        "statusCode": status_code,
        "headers": {
            "Content-Type": "application/json"
        },
        "body": json.dumps(payload, allow_nan=False)
    }


def parse_parameters(event):
    """Extract and validate calculator request parameters."""
    if not isinstance(event, dict):
        raise ValueError("Invalid request event.")

    parameters = event.get("queryStringParameters")

    if not isinstance(parameters, dict):
        raise ValueError("Query parameters are required.")

    operation = parameters.get("operation")

    if not isinstance(operation, str) or operation not in OPERATIONS:
        raise ValueError("Unsupported arithmetic operation.")

    try:
        first_number = float(parameters["num1"])
        second_number = float(parameters["num2"])

    except (KeyError, TypeError, ValueError, OverflowError):
        raise ValueError("Two valid numeric values are required.")

    if not all(math.isfinite(number) for number in (
        first_number, second_number
    )):
        raise ValueError("Numeric values must be finite.")

    return operation, first_number, second_number


def calculate(operation, first_number, second_number):
    """Perform the requested arithmetic operation."""
    if operation not in OPERATIONS:
        raise ValueError("Unsupported arithmetic operation.")

    if operation == "divide" and second_number == 0:
        raise ValueError("Division by zero is not allowed.")

    result = OPERATIONS[operation](
        first_number,
        second_number
    )

    if not math.isfinite(result):
        raise ValueError("Calculation exceeds the supported numeric range.")

    return result


def lambda_handler(event, context):
    """Process calculator requests from Amazon API Gateway."""
    try:
        operation, first_number, second_number = parse_parameters(event)

        result = calculate(
            operation,
            first_number,
            second_number
        )

        logger.info(
            "Calculation completed. Operation=%s",
            operation
        )

        return build_response(
            200,
            {
                "status": "success",
                "operation": operation,
                "result": result
            }
        )

    except ValueError as error:
        logger.warning("Invalid calculator request: %s", error)

        return build_response(
            400,
            {
                "status": "error",
                "message": str(error)
            }
        )

    except Exception:
        logger.exception("Unexpected calculator error.")

        return build_response(
            500,
            {
                "status": "error",
                "message": "An internal server error occurred."
            }
        )