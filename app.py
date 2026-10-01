import os
import re
import json
import time

from flask import Flask, render_template, request
from dotenv import load_dotenv
from google import genai


# --------------------------------------------------
# LOAD ENVIRONMENT VARIABLES
# --------------------------------------------------

load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")

if not API_KEY:
    raise ValueError(
        "GEMINI_API_KEY is missing. Please check your .env file."
    )


# --------------------------------------------------
# FLASK APP
# --------------------------------------------------

app = Flask(__name__)


# --------------------------------------------------
# GEMINI CONFIGURATION
# --------------------------------------------------

client = genai.Client(api_key=API_KEY)

MODEL_NAME = "gemini-3.5-flash-lite"


# --------------------------------------------------
# INPUT VALIDATION
# --------------------------------------------------

def is_valid_message(message):
    message = message.strip()

    # Empty message
    if not message:
        return False

    # Numbers only
    if message.isdigit():
        return False

    # Symbols only
    if not re.search(r"[A-Za-z]", message):
        return False

    # Single simple word
    words = message.split()

    if len(words) == 1 and re.fullmatch(r"[A-Za-z]+", message):
        return False

    # Too short
    if len(message) < 8:
        return False

    return True


# --------------------------------------------------
# CLEAN GEMINI RESPONSE
# --------------------------------------------------

def clean_json_response(text):
    """
    Converts Gemini's response into a Python dictionary.
    Handles responses containing ```json ... ``` as well.
    """

    text = text.strip()

    # Remove Markdown code fences
    if text.startswith("```"):
        text = re.sub(r"^```(?:json)?\s*", "", text)
        text = re.sub(r"\s*```$", "", text)

    # Find JSON object if extra text exists
    start = text.find("{")
    end = text.rfind("}")

    if start != -1 and end != -1:
        text = text[start:end + 1]

    return json.loads(text)


# --------------------------------------------------
# ANALYZE MESSAGE WITH GEMINI
# --------------------------------------------------

def analyze_with_gemini(message):

    prompt = f"""
You are an Explainable AI system for detecting suspicious SMS and email messages.

Analyze the following message carefully.

MESSAGE:
{message}

Your task is to determine whether the message is likely a scam or likely safe.

Look for warning signs such as:
- Urgency or pressure
- Requests for OTPs, passwords, PINs or bank details
- Suspicious links
- Requests for money or payments
- Fake prizes or rewards
- Fake job offers
- Fake delivery or parcel messages
- Impersonation
- Investment promises
- Account suspension threats
- Social media account threats
- Suspicious financial requests
- Other manipulative or suspicious language

Return ONLY valid JSON.

Use exactly this structure:

{{
    "Status": "Likely Scam or Likely Safe",
    "Risk_Level": "High, Medium, or Low",
    "Scam_Category": "category",
    "Summary": "clear explanation of why the message appears suspicious or safe",
    "Red_Flags": [
        "flag 1",
        "flag 2"
    ],
    "Advice": [
        "advice 1",
        "advice 2"
    ]
}}

Allowed Scam_Category values:

- Bank/Account Scam
- OTP/Verification Scam
- Prize/Lottery Scam
- Job Scam
- Delivery/Parcel Scam
- Payment/Financial Scam
- Phishing Scam
- Impersonation Scam
- Investment Scam
- Social Media Scam
- Other Scam
- Likely Legitimate

Important rules:

1. If the message contains suspicious requests, links, money requests,
   credentials, OTP requests or threats, explain them clearly.

2. Do not claim something is definitely a scam unless the evidence is very strong.
   Use "Likely Scam" or "Likely Safe".

3. Give practical safety advice.

4. Do not add Markdown.

5. Do not add explanations outside the JSON.

6. Return valid JSON only.
"""

    # --------------------------------------------------
    # TRY GEMINI REQUEST
    # --------------------------------------------------

    last_error = None

    for attempt in range(3):

        try:

            response = client.models.generate_content(
                model=MODEL_NAME,
                contents=prompt
            )

            # Make sure Gemini returned something
            if not response:
                raise Exception("Gemini returned an empty response.")

            response_text = response.text

            if not response_text:
                raise Exception("Gemini returned an empty text response.")

            print("\n========================================")
            print("GEMINI RESPONSE:")
            print(response_text)
            print("========================================\n")

            # Convert response to dictionary
            result = clean_json_response(response_text)

            # --------------------------------------------------
            # CHECK REQUIRED FIELDS
            # --------------------------------------------------

            required_fields = [
                "Status",
                "Risk_Level",
                "Scam_Category",
                "Summary",
                "Red_Flags",
                "Advice"
            ]

            for field in required_fields:
                if field not in result:
                    raise ValueError(
                        f"Gemini response is missing field: {field}"
                    )

            # Make sure lists are actually lists
            if not isinstance(result["Red_Flags"], list):
                result["Red_Flags"] = [str(result["Red_Flags"])]

            if not isinstance(result["Advice"], list):
                result["Advice"] = [str(result["Advice"])]

            return result

        except Exception as e:

            last_error = e

            print("\n========================================")
            print("GEMINI ERROR:")
            print(repr(e))
            print("========================================\n")

            error_text = str(e)

            # --------------------------------------------------
            # RATE LIMIT / QUOTA
            # --------------------------------------------------

            if (
                "429" in error_text
                or "RESOURCE_EXHAUSTED" in error_text
                or "quota" in error_text.lower()
            ):

                print("Gemini API quota/rate limit detected.")

                if attempt < 2:
                    print("Waiting before retry...")
                    time.sleep(8)
                    continue

                raise Exception(
                    "Gemini API quota has been exceeded. "
                    "Please wait and try again."
                )

            # --------------------------------------------------
            # SERVER UNAVAILABLE
            # --------------------------------------------------

            if (
                "503" in error_text
                or "UNAVAILABLE" in error_text
                or "high demand" in error_text.lower()
            ):

                print("Gemini server is temporarily unavailable.")

                if attempt < 2:
                    print("Retrying...")
                    time.sleep(5)
                    continue

                raise Exception(
                    "Gemini service is temporarily unavailable. "
                    "Please try again later."
                )

            # --------------------------------------------------
            # CONNECTION ERROR
            # --------------------------------------------------

            if (
                "RemoteProtocolError" in error_text
                or "Server disconnected" in error_text
                or "connection" in error_text.lower()
            ):

                print("Connection problem while contacting Gemini.")

                if attempt < 2:
                    print("Retrying...")
                    time.sleep(5)
                    continue

                raise Exception(
                    "Could not connect to Gemini. "
                    "Please check your internet connection and try again."
                )

            # --------------------------------------------------
            # JSON ERROR
            # --------------------------------------------------

            if (
                "JSONDecodeError" in error_text
                or "Expecting value" in error_text
            ):

                raise Exception(
                    "Gemini returned an invalid analysis format."
                )

            # --------------------------------------------------
            # OTHER ERROR
            # --------------------------------------------------

            raise Exception(
                "Gemini analysis failed. "
                "Please check the terminal for the detailed error."
            )

    raise Exception(str(last_error))


# --------------------------------------------------
# HOME PAGE
# --------------------------------------------------

@app.route("/")
def index():

    return render_template("index.html")


# --------------------------------------------------
# ANALYZE ROUTE
# --------------------------------------------------

@app.route("/analyze", methods=["POST"])
def analyze():

    message = request.form.get("message", "").strip()

    # --------------------------------------------------
    # VALIDATE INPUT
    # --------------------------------------------------

    if not is_valid_message(message):

        return render_template(
            "index.html",
            error="⚠️ Please enter a valid SMS or email message for analysis.",
            message=message
        )

    # --------------------------------------------------
    # ANALYZE MESSAGE
    # --------------------------------------------------

    try:

        result = analyze_with_gemini(message)

        print("\n========================================")
        print("FINAL ANALYSIS RESULT:")
        print(result)
        print("========================================\n")

        return render_template(
            "result.html",
            result=result,
            message=message
        )

    except Exception as e:

        print("\n========================================")
        print("FINAL APPLICATION ERROR:")
        print(repr(e))
        print("========================================\n")

        return render_template(
            "index.html",
            error="⚠️ Unable to analyze the message. Please try again.",
            message=message
        )


# --------------------------------------------------
# RUN FLASK APPLICATION
# --------------------------------------------------

if __name__ == "__main__":

    print("\n========================================")
    print("🛡️ Scam Message Explainer AI")
    print("========================================")
    print("Gemini Model:", MODEL_NAME)
    print("Server: http://127.0.0.1:5000/")
    print("========================================\n")

    app.run(
        debug=True,
        host="127.0.0.1",
        port=5000
    )