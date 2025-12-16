import os
from flask import Flask, request, jsonify, render_template_string
from dotenv import load_dotenv
from openai import OpenAI

# Load environment variables
load_dotenv()

# Flask app
app = Flask(__name__)

# OpenAI client
client = OpenAI(api_key=os.environ.get("OPENAI_API_KEY"))

# Simple HTML UI
HTML = """
<!DOCTYPE html>
<html>
<head>
    <title>Flask Chatbot</title>
    <style>
        body { font-family: Arial; margin: 40px; }
        textarea { width: 100%; height: 100px; }
        button { padding: 10px 20px; }
        pre { background: #f4f4f4; padding: 15px; }
    </style>
</head>
<body>
    <h2>Flask Chatbot</h2>
    <form method="POST">
        <textarea name="message" placeholder="Type your message..."></textarea><br><br>
        <button type="submit">Send</button>
    </form>

    {% if response %}
        <h3>Bot Response:</h3>
        <pre>{{ response }}</pre>
    {% endif %}
</body>
</html>
"""

@app.route("/", methods=["GET", "POST"])
def chat():
    response_text = None

    if request.method == "POST":
        user_message = request.form.get("message")

        if user_message:
            response = client.responses.create(
                model="gpt-4.1-mini",
                input=user_message
            )
            response_text = response.output_text

    return render_template_string(HTML, response=response_text)

if __name__ == "__main__":
    app.run(debug=True)
