import os
import json
import anthropic
from flask import Flask, render_template, request, jsonify
from dotenv import load_dotenv

load_dotenv()  # This reads your .env file automatically

app = Flask(__name__)
client = anthropic.Anthropic(api_key=os.environ.get("ANTHROPIC_API_KEY"))


def verify_news(text):


    prompt = f"""You are a professional fact-checker and journalist. A user has submitted the following news claim for verification:

"{text}"

Your job:
1. Use the web_search tool to search for this news from multiple reliable sources
2. Check if this is currently true, false, misleading, or unverifiable
3. Look for the most recent and credible information available

After searching, respond ONLY with a valid JSON object in this exact format:
{{
  "verdict": "REAL" or "FAKE" or "MISLEADING" or "UNVERIFIED",
  "confidence": <number between 0 and 100>,
  "summary": "<2-3 sentence explanation of your finding>",
  "sources": ["<source name 1>", "<source name 2>"],
  "search_performed": true
}}

Rules:
- REAL = confirmed by credible sources
- FAKE = debunked or factually incorrect
- MISLEADING = has some truth but is twisted or missing context
- UNVERIFIED = cannot confirm or deny with current information
- Be honest about uncertainty. If you cannot find information, say UNVERIFIED.
- Never say something is REAL just because it sounds calm or professional.
"""

    # Call Claude with web search enabled
    response = client.messages.create(
        model="claude-opus-4-5",
        max_tokens=1024,
        tools=[
            {
                "type": "web_search_20250305",
                "name": "web_search"
            }
        ],
        messages=[
            {"role": "user", "content": prompt}
        ]
    )

    # Extract the JSON response from Claude's reply
    result_text = ""
    for block in response.content:
        if block.type == "text":
            result_text += block.text

    # Parse the JSON
    # Strip markdown code fences if present
    clean = result_text.strip()
    if clean.startswith("```"):
        clean = clean.split("```")[1]
        if clean.startswith("json"):
            clean = clean[4:]
    clean = clean.strip()

    result = json.loads(clean)
    return result


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/verify", methods=["POST"])
def verify():
    body = request.get_json()
    text = body.get("text", "").strip()

    if not text:
        return jsonify({"error": "Please enter a news claim."}), 400

    if len(text) < 10:
        return jsonify({"error": "Too short — enter a full sentence or headline."}), 400

    if len(text) > 1000:
        return jsonify({"error": "Too long — keep it under 1000 characters."}), 400

    try:
        result = verify_news(text)
        return jsonify(result)
    except json.JSONDecodeError:
        return jsonify({"error": "AI response parsing failed. Try again."}), 500
    except anthropic.AuthenticationError:
        return jsonify({"error": "Invalid API key. Check your ANTHROPIC_API_KEY."}), 401
    except Exception as e:
        return jsonify({"error": f"Verification failed: {str(e)}"}), 500


if __name__ == "__main__":
    app.run(debug=True)
