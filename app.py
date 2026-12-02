import os
from flask import Flask, request


app = Flask(__name__)


def is_palindrome(text):
    """Return whether text reads the same forward and backward."""
    if not isinstance(text, str):
        return False

    normalized = "".join(character.lower() for character in text if character.isalnum())
    return normalized == normalized[::-1]


@app.route("/")
def home():
    return "Hello from SDP!"


@app.route("/palindrome", methods=["GET"])
@app.route("/palindrome/<path:text>", methods=["GET"])
def palindrome(text=None):
    text = text if text is not None else request.args.get("text", "")
    return {"text": text, "palindrome": is_palindrome(text)}


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.getenv("PORT", 5000)))