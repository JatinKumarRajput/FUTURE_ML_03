from flask import Flask, request, jsonify
from openai import OpenAI
import os
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def dialogflow_response(text):
    return {
        "fulfillmentText": text,
        "fulfillmentMessages": [
            {
                "text": {
                    "text": [text]
                }
            }
        ]
    }

@app.route("/webhook", methods=["POST"])
def webhook():
    try:
        req = request.get_json(force=True)
        print("Incoming request:", req)

        user_query = req["queryResult"]["queryText"]

        response = client.responses.create(
            model="gpt-5-mini",
            input=[
                {"role": "system", "content": "You are a polite and helpful customer support assistant."},
                {"role": "user", "content": user_query}
            ]
        )

        answer = None

        if hasattr(response, "output_text") and response.output_text:
            answer = response.output_text

        if not answer:
            for item in getattr(response, "output", []):
                for block in item.get("content", []):
                    if block.get("type") == "output_text":
                        answer = block.get("text")

        if not answer:
            answer = (
                "Thanks for reaching out. Our support team stays calm, listens carefully, "
                "and works to resolve customer concerns as quickly as possible."
            )

        return jsonify(dialogflow_response(answer))

    except Exception as e:
        error_msg = str(e)
        print("Webhook error:", error_msg)

        if "insufficient_quota" in error_msg or "quota" in error_msg or "429" in error_msg:
            return jsonify(dialogflow_response(
                "Our AI assistant is temporarily unavailable due to usage limits. "
                "Please contact human support or try again later."
            ))

        return jsonify(dialogflow_response(
            "Sorry, I’m facing a technical issue right now. Please try again shortly."
        ))

if __name__ == "__main__":
    app.run(port=5000, debug=True)
