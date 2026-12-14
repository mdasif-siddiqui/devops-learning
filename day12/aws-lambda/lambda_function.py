import json


def lambda_handler(event, context):
    name = event.get("name", "Guest")
    city = event.get("city", "Unknown")
    profession = event.get("profession", "Unknown")
    country = event.get("country", "Unknown")
    learning_day = event.get("learning_day", "0")

    return {
        "statusCode": 200,
        "body": json.dumps({
            "message": f"Hello {name}!",
            "city": city,
            "service": "AWS Lambda",
	    "profession": profession,
            "country": country,
            "learning_day": learning_day
        })
    }


if __name__ == "__main__":
    test_event = {
        "name": "Asif",
        "city": "Bremen",
	"profession": "DevOps Engineer",
	"country": "Germany",
	"learning_day": "12"
    }

    result = lambda_handler(test_event, None)

    print(json.dumps(result, indent=4))
