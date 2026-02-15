import json

def lambda_handler(event, context):
    http_method = event.get("httpMethod")

    if http_method == "GET":
        return {
            "statusCode": 200,
            "body": json.dumps({"message": "Hello World"})
        }

    elif http_method == "POST":
        try:
            body = json.loads(event.get("body", "{}"))
            name = body.get("name", "Guest")

            return {
                "statusCode": 200,
                "body": json.dumps({"message": f"Hello {name}"})
            }

        except Exception:
            return {
                "statusCode": 400,
                "body": json.dumps({"error": "Invalid request body"})
            }

    return {
        "statusCode": 405,
        "body": json.dumps({"error": "Method not allowed"})
    }
