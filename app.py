from datetime import datetime, timezone
from flask import Flask, jsonify
import requests
from decouple import config

app = Flask(__name__)

CAT_FACTS_API_URL = "https://catfact.ninja/fact"
EMAIL = config("EMAIL")
NAME = config("NAME")
STACK = config("STACK")
CAT_API_TIMEOUT = 5


def get_cat_fact():
    """
    Fetch a random cat fact from the Cat Facts API.
    Returns the fact string or None if the API call fails.
    """
    try:
        response = requests.get(CAT_FACTS_API_URL, timeout=CAT_API_TIMEOUT)

        if response.status_code == 200:
            data = response.json()
            return data.get("fact")
        else:
            app.logger.error(
                f"Cat Facts API returned status code: {response.status_code}"
            )
            return None

    except requests.exceptions.Timeout:
        app.logger.error("Cat Facts API request timed out")
        return None
    except requests.exceptions.RequestException as e:
        app.logger.error(f"Error fetching cat fact: {str(e)}")
        return None
    except Exception as e:
        app.logger.error(f"Unexpected error: {str(e)}")
        return None


@app.route("/")
def hello():
    return "Hello world"


@app.route("/me", methods=["GET"])
def me():
    """
    Profile endpoint that returns user information and a random cat fact.
    Returns a JSON response with status, user info, timestamp, and cat fact.
    """
    try:
        cat_fact = get_cat_fact()

        if cat_fact is None:
            cat_fact = "Unable to fetch cat fact at this time."

        response = {
            "status": "success",
            "user": {"email": EMAIL, "name": NAME, "stack": STACK},
            "timestamp": datetime.now(timezone.utc).isoformat(),
            "fact": cat_fact,
        }

        return jsonify(response), 200

    except Exception as e:
        app.logger.error(f"Error in /me endpoint: {str(e)}")
        return jsonify({"status": "error", "message": "Internal server error"}), 500


if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0", port=5000)
