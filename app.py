from flask import Flask, render_template, request
import pickle

app = Flask(__name__)

# =========================
# LOAD ML MODEL
# =========================
model = pickle.load(open("spam_model.pkl", "rb"))

# =========================
# LOAD SPAM PHONE NUMBERS
# =========================
with open("spam_numbers.txt", "r") as f:
    spam_numbers = f.read().splitlines()

# =========================
# FRAUD CALL KEYWORDS
# =========================
spam_keywords = [
    "otp",
    "lottery",
    "bank blocked",
    "kyc expired",
    "urgent payment",
    "verify account",
    "click link",
    "winner",
    "prize",
    "free gift",
    "claim reward",
    "congratulations",
    "account suspended",
    "loan approved",
    "cash reward",
    "investment scheme",
    "double your money",
    "bitcoin investment",
    "refund pending",
    "security alert",
    "verify immediately",
    "pay now",
    "reset password",
    "gift voucher",
    "urgent action",
    "wire transfer"
]

# =========================
# HOME PAGE
# =========================
@app.route("/")
def home():
    return render_template("index.html")

# =========================
# SMS DETECTION (ML)
# =========================
@app.route("/predict", methods=["POST"])
def predict():

    message = request.form.get("sms", "")

    if message.strip() == "":
        return render_template(
            "index.html",
            sms_result="⚠ Please enter an SMS message."
        )

    prediction = model.predict([message])[0]

    if prediction.lower() == "spam":
        result = "⚠ Scam SMS Detected"
    else:
        result = "✅ Safe SMS"

    return render_template(
        "index.html",
        sms_result=result
    )

# =========================
# CALL DETECTION
# =========================
@app.route("/call", methods=["POST"])
def call_detection():

    phone = request.form.get("phone", "")
    message = request.form.get("call_message", "")

    if phone in spam_numbers:
        result = "⚠ Reported Spam Number"

    elif any(word in message.lower() for word in spam_keywords):
        result = "⚠ Fraud Call Detected"

    else:
        result = "✅ Safe Call"

    return render_template(
        "index.html",
        call_result=result
    )

# =========================
# RUN APP
# =========================
if __name__ == "__main__":
    app.run(debug=True)