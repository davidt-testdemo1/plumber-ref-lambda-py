"""Lambda control fixture for the Plumber campaign.

The generated deploy workflow hardcodes the handler as
`lambda_function.lambda_handler` and copies only root-level `./*.py` into the
package, so the module name, the function name and the flat layout are all part
of the contract rather than a style choice.

Returns an API Gateway HTTP API (payload format 2.0) proxy response.
"""

import json
import os


def lambda_handler(event, context):
    return {
        "statusCode": 200,
        "headers": {"Content-Type": "application/json"},
        "body": json.dumps(
            {
                "service": "plumber-ref-lambda-py",
                "status": "ok",
                "path": (event or {}).get("rawPath", "/"),
                "requestId": getattr(context, "aws_request_id", None),
                "runtime": os.environ.get("AWS_EXECUTION_ENV"),
            }
        ),
    }
