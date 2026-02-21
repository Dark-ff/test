from model import predict_transaction


def calculate_rule_score(transaction: dict):
    score = 100

    if transaction["Amount"] > 10000:
        score -= 20

    if transaction["Amount"] > 50000:
        score -= 30

    if transaction["V14"] < -2:
        score -= 15

    if transaction["V12"] < -2:
        score -= 15

    return max(score, 0)


def calculate_ml_score(transaction: dict):
    transaction_list = [
        transaction["Amount"],
        transaction["V14"],
        transaction["V12"],
        transaction["V10"],
        transaction["V17"]
    ]

    prediction = predict_transaction(transaction_list)

    # Convert anomaly output to score
    if prediction == -1:
        return 30   # anomaly
    else:
        return 90   # normal


def evaluate_transaction(transaction: dict):

    rule_score = calculate_rule_score(transaction)
    ml_score = calculate_ml_score(transaction)

    final_score = int((0.4 * rule_score) + (0.6 * ml_score))
    is_fraud = final_score < 50

    return {
        "rule_score": rule_score,
        "ml_score": ml_score,
        "final_score": final_score,
        "is_fraud": is_fraud,
        "confidence": 100 - final_score
    }