from flask import Flask, request, jsonify, session, render_template, redirect, url_for
from rules import evaluate_transaction
from auth import auth_bp

app = Flask(__name__, template_folder="../templates")
app.secret_key = "secret123"
app.register_blueprint(auth_bp)


@app.route("/")
def home():
    return "FraudShield AI Backend Running"


@app.route("/predict", methods=["POST"])
def predict():
    if "user" not in session:
        return jsonify({"error": "Unauthorized"}), 401

    try:
        data = request.json

        transaction_dict = {
            "Amount": float(data["Amount"]),
            "V14": float(data["V14"]),
            "V12": float(data["V12"]),
            "V10": float(data["V10"]),
            "V17": float(data["V17"])
        }

        result = evaluate_transaction(transaction_dict)

        return jsonify(result)

    except Exception as e:
        return jsonify({"error": str(e)}), 400


@app.route("/dashboard", methods=["GET", "POST"])
def dashboard():
    if "user" not in session:
        return redirect(url_for("auth.login"))

    trust_score = None
    risk_message = None

    if request.method == "POST":
        try:
            transaction_dict = {
                "Amount": float(request.form["Amount"]),
                "V14": float(request.form["V14"]),
                "V12": float(request.form["V12"]),
                "V10": float(request.form["V10"]),
                "V17": float(request.form["V17"])
            }

            result = evaluate_transaction(transaction_dict)

            trust_score = result["final_score"]

            if result["is_fraud"]:
                risk_message = "🔴 High Risk Transaction Detected"
            else:
                risk_message = "🟢 Low Risk Transaction"

        except Exception as e:
            return str(e)

    return render_template(
        "dashboard.html",
        trust_score=trust_score,
        risk_message=risk_message
    )


if __name__ == "__main__":
    app.run(debug=True)