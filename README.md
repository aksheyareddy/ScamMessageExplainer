# 🛡️ Scam Message Explainer AI

## Project Overview

Scam Message Explainer AI is an AI-powered web application that analyzes SMS and email messages and explains whether they appear to be suspicious or legitimate.

Instead of only displaying **"Scam"** or **"Safe"**, the system provides:

- Scam status
- Risk level
- Scam category
- Explanation
- Red flags
- Safety advice

The project uses **Explainable AI** to help users understand **why a message may be suspicious** instead of simply receiving a prediction.

---

## 🎯 Project Objective

The main objective of this project is to develop an AI-powered system that can analyze suspicious SMS and email messages and provide an understandable explanation of potential scam indicators.

The system is designed to help users recognize common scam patterns such as:

- Fake urgency
- OTP requests
- Payment requests
- Suspicious links
- Fake prizes
- Fake job offers
- Account-blocking threats
- Impersonation attempts

---

## ✨ Main Features

- Analyze SMS messages
- Analyze email messages
- Detect common scam warning signs
- Detect fake urgency
- Detect OTP requests
- Detect PIN requests
- Detect password requests
- Detect payment requests
- Detect suspicious links
- Detect fake prize messages
- Detect fake job offers
- Detect impersonation attempts
- Identify potentially legitimate messages
- Provide risk level
- Classify scam category
- Explain detected red flags
- Provide safety advice
- Explainable AI-based analysis
- Simple responsive web interface

---

## 🏷️ Scam Categories

The AI can classify messages into one of the following categories:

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

---

## 🛠️ Technology Used

- **Python**
- **Flask**
- **HTML**
- **CSS**
- **Google Gemini AI**
- **Google GenAI Python SDK**
- **python-dotenv**

---

## 💻 Programming Languages

This project uses only three coding languages:

1. Python
2. HTML
3. CSS

**JavaScript is not used in this project.**

---

# 🏗️ System Architecture

```text
                    USER
                      │
                      ▼
              ┌───────────────┐
              │   HTML Form   │
              │ Enter Message │
              └───────┬───────┘
                      │
                      ▼
              ┌───────────────┐
              │ Flask Backend │
              │    Python     │
              └───────┬───────┘
                      │
                      ▼
              ┌───────────────┐
              │ Google Gemini │
              │      AI       │
              └───────┬───────┘
                      │
                      ▼
              ┌───────────────┐
              │ JSON Response │
              └───────┬───────┘
                      │
                      ▼
              ┌───────────────┐
              │ Flask Process │
              └───────┬───────┘
                      │
                      ▼
              ┌─────────────────────────┐
              │       Web Result        │
              │                         │
              │ Status                  │
              │ Risk Level              │
              │ Scam Category           │
              │ Explanation             │
              │ Red Flags               │
              │ Safety Advice           │
              └─────────────────────────┘
```

---

# ⚙️ How It Works

1. The user enters an SMS or email message.
2. The HTML form sends the message to the Flask backend.
3. Flask receives the message.
4. The message is sent to Google Gemini AI.
5. Gemini analyzes the message for suspicious patterns.
6. Gemini determines whether the message appears likely to be a scam or legitimate.
7. Gemini assigns a risk level.
8. Gemini identifies the scam category.
9. Gemini generates an explanation.
10. Gemini identifies red flags.
11. Gemini provides safety advice.
12. Gemini returns the result as structured JSON.
13. Flask validates and processes the JSON response.
14. The result is displayed on the webpage.

---

# 🚀 Quick Demo

## Step 1 — Start the Application

Open the `ScamMessageExplainer` project in VS Code.

Open the terminal and run:

```powershell
python app.py
```

The terminal should show:

```text
SCAM MESSAGE EXPLAINER AI
Flask server starting...

Open this address in your browser:
http://127.0.0.1:5000
```

Open:

```text
http://127.0.0.1:5000
```

---

## Step 2 — Test a Scam Message

Copy the following message:

```text
Congratulations! You have won ₹50,000 in our special prize offer. To claim your prize, send us your OTP and pay ₹500 processing charges immediately. Call 9876543210 now.
```

Paste it into the message box.

Click:

**🔍 Analyze with AI**

### Expected Result

```text
STATUS
Likely Scam

RISK LEVEL
High

SCAM CATEGORY
Prize/Lottery Scam
```

The system should also display an explanation, red flags, and safety advice.

### Example Red Flags

```text
- Fake prize or lottery winnings
- Request for payment
- Request for OTP
- Fake urgency
- Unknown phone number
```

### Example Safety Advice

```text
- Do not share your OTP
- Do not send money
- Do not call the unknown number
- Ignore or delete the message
```

---

## Step 3 — Test a Legitimate Message

Now enter:

```text
Your appointment with City Hospital is confirmed for tomorrow at 10:00 AM. Please arrive 15 minutes early.
```

Click:

**🔍 Analyze with AI**

### Expected Result

```text
STATUS
Likely Safe

RISK LEVEL
Low

SCAM CATEGORY
Likely Legitimate
```

The system should explain that the message appears to be a normal appointment reminder without obvious scam indicators.

---

## Step 4 — What to Show During the College Demo

During the demonstration, show this flow:

```text
Enter Message
      ↓
Click Analyze with AI
      ↓
Gemini AI Analysis
      ↓
Status
      ↓
Risk Level
      ↓
Scam Category
      ↓
Explanation
      ↓
Red Flags
      ↓
Safety Advice
```

The important point to demonstrate is that the system does **not only label a message as "Scam"**.

It also explains the reasons behind the analysis.

---

# 📱 Example 1 — Bank Scam

### Input

```text
URGENT! Your bank account will be blocked today.
Click the link below to verify your account immediately
and enter your OTP.
```

### Example Output

```text
Status:
Likely Scam

Risk Level:
High

Scam Category:
Bank/Account Scam
```

### Possible Red Flags

- Fake urgency
- Account blocking threat
- OTP request
- Suspicious verification request
- Possible impersonation

---

# 🎁 Example 2 — Prize Scam

### Input

```text
Congratulations! You have won ₹50,000 in our special prize offer.
To claim your prize, send us your OTP and pay ₹500 processing
charges immediately.
```

### Example Output

```text
Status:
Likely Scam

Risk Level:
High

Scam Category:
Prize/Lottery Scam
```

### Possible Red Flags

- Fake prize
- Request for money
- OTP request
- Urgent payment demand

---

# 💼 Example 3 — Job Scam

### Input

```text
Congratulations! You have been selected for a work-from-home job
with a salary of ₹35,000 per month. Pay ₹2,000 registration fee
today to confirm your position.
```

### Example Output

```text
Status:
Likely Scam

Risk Level:
High

Scam Category:
Job Scam
```

### Possible Red Flags

- Unexpected job selection
- Upfront registration fee
- High salary promise
- Urgent payment request

---

# 🏥 Example 4 — Legitimate Message

### Input

```text
Your appointment with City Hospital is confirmed for tomorrow
at 10:00 AM. Please arrive 15 minutes early.
```

### Example Output

```text
Status:
Likely Safe

Risk Level:
Low

Scam Category:
Likely Legitimate
```

### Explanation

The message appears to be a normal appointment reminder and does not contain obvious requests for payment, passwords, OTPs, or suspicious links.

---

# 🤖 Explainable AI

The main purpose of this project is not only to classify a message.

The system also explains the reasons behind its analysis.

For example:

```text
Status:
Likely Scam

Risk Level:
High

Scam Category:
Bank/Account Scam

Red Flags:
- Fake urgency
- Account blocking threat
- OTP request
- Suspicious verification request

Safety Advice:
- Do not click suspicious links
- Do not share your OTP
- Contact the organization through official channels
```

This makes the system easier for users to understand.

---

# 📂 Project Structure

```text
ScamMessageExplainer/
│
├── app.py
├── .env
├── .gitignore
├── README.md
├── requirements.txt
│
├── templates/
│   └── index.html
│
└── static/
    └── style.css
```

---

# 📄 File Description

## `app.py`

The main Python Flask application.

It:

- Creates the Flask web server
- Receives user messages
- Sends messages to Gemini AI
- Processes the AI response
- Validates the returned information
- Displays the analysis

---

## `.env`

Stores the Gemini API key securely.

Example:

```env
GEMINI_API_KEY=YOUR_GEMINI_API_KEY
```

The real API key should never be published or shared.

---

## `.gitignore`

Prevents sensitive and unnecessary files from being included in version control.

```text
.env
__pycache__/
*.pyc
```

---

## `requirements.txt`

Contains the Python packages required by the project:

```text
Flask
python-dotenv
google-genai
```

---

## `templates/index.html`

Contains the webpage structure.

It displays:

- Message input
- Analyze button
- Status
- Risk level
- Scam category
- Explanation
- Red flags
- Safety advice
- How It Works section

---

## `static/style.css`

Contains the complete visual design and responsive styling of the website.

---

## `README.md`

Contains project documentation, setup instructions, architecture, features, examples, and demo information.

---

# 📥 Input

The application can analyze:

- SMS messages
- Email messages
- Bank-related messages
- Job offers
- Prize messages
- Delivery messages
- Account verification messages
- Payment requests
- Other suspicious messages
- Normal messages

---

# 📤 Output

The application provides six main types of information.

## 1. Status

```text
Likely Scam
```

or

```text
Likely Safe
```

---

## 2. Risk Level

```text
High
Medium
Low
```

---

## 3. Scam Category

Examples:

```text
Bank/Account Scam
Prize/Lottery Scam
Job Scam
OTP/Verification Scam
Likely Legitimate
```

---

## 4. Explanation

A short explanation of why the message received its classification.

---

## 5. Red Flags

Suspicious characteristics detected in the message.

---

## 6. Safety Advice

Practical recommendations for staying safe.

---

# 📦 Installation

## Step 1 — Install Python

Install Python on the computer.

Check the installation:

```powershell
python --version
```

---

## Step 2 — Open the Project

Open the `ScamMessageExplainer` folder in VS Code.

---

## Step 3 — Install Dependencies

Open the VS Code terminal and run:

```powershell
python -m pip install -r requirements.txt
```

---

## Step 4 — Configure the Gemini API Key

Create a `.env` file in the project root:

```env
GEMINI_API_KEY=YOUR_GEMINI_API_KEY
```

Replace `YOUR_GEMINI_API_KEY` with your own Gemini API key.

**Never publish the API key.**

---

## Step 5 — Run the Application

Run:

```powershell
python app.py
```

Then open:

```text
http://127.0.0.1:5000
```

---

# 🔧 Requirements

The project requires:

```text
Flask
python-dotenv
google-genai
```

These packages are listed in:

```text
requirements.txt
```

---

# 🛡️ Security Considerations

The Gemini API key is stored in `.env` instead of directly inside the Python source code.

The `.env` file should not be uploaded to a public repository.

Users should never share sensitive information such as:

- OTPs
- Passwords
- PINs
- Banking credentials
- Sensitive personal information

with unknown people or suspicious websites.

---

# ⚠️ Error Handling

The application handles:

- Empty messages
- Messages that are too long
- Temporary Gemini server errors
- Gemini usage-limit errors
- Unexpected AI responses
- Invalid JSON responses
- Missing AI fields

The application also includes retry handling for temporary Gemini server errors.

---

# ⚠️ Limitations

This is an AI-based educational project.

The system cannot guarantee that a message is completely safe or fraudulent.

AI classification may sometimes be incorrect because:

- Scam messages can use new wording.
- Legitimate messages can sometimes look suspicious.
- New scam patterns may not be recognized.
- AI-generated classifications are not guaranteed to be correct.

Important communications should always be verified through official channels.

---

# 🔮 Future Enhancements

Possible future improvements include:

- Message history
- Downloadable analysis reports
- Multilingual message analysis
- URL safety checking
- Email analysis
- Scam statistics dashboard
- Scam trend analysis
- More detailed scam categories
- Voice-based message analysis
- Mobile application
- Database integration
- Improved AI reporting

---

# 🎓 Academic Value

This project demonstrates the practical use of:

- Artificial Intelligence
- Generative AI
- Natural Language Understanding
- Explainable AI
- Cybersecurity concepts
- Python programming
- Flask web development
- JSON data processing
- API integration

It demonstrates how Generative AI can be integrated into a practical cybersecurity application.

---

# 🎯 Project Goal

The goal of Scam Message Explainer AI is to help users understand potentially suspicious messages by providing:

```text
Analyze
   ↓
Classify
   ↓
Explain
   ↓
Identify Red Flags
   ↓
Provide Safety Advice
```

---

# ⚠️ Disclaimer

This project is developed for **educational and demonstration purposes**.

The AI-generated analysis should not be considered a guaranteed security decision.

Users should independently verify important communications through official websites, phone numbers, applications, or other trusted channels.

Never share OTPs, passwords, PINs, or banking credentials based only on an unexpected message.

---

# ✅ Conclusion

Scam Message Explainer AI combines **Python, Flask, HTML, CSS, and Google Gemini AI** to create an explainable cybersecurity application.

The system analyzes messages, identifies potential scam indicators, classifies the message, explains the reasons behind the analysis, and provides practical safety advice.

```text
🛡️ Analyze → Explain → Understand → Stay Safe