import joblib
from preprocess import preprocess
from flask import Flask, request, jsonify

app = Flask(__name__)

model = joblib.load('model.joblib')
vectorizer = joblib.load('vectorizer.joblib')

print("Ngram Range:", vectorizer.ngram_range)
print("Not Good Exists:", "not good" in vectorizer.vocabulary_)
print("Not Exists:", "not" in vectorizer.vocabulary_)

@app.route('/predict', methods=['POST'])
def predict():
    print("PREDICT API CALLED!")

    data = request.get_json()
    review = data['review']

    # Step 1: Preprocess review
    processed_review = preprocess(review)

    # Step 2: TF-IDF
    review_vector = vectorizer.transform([processed_review])
    
    # Step 3: Predict
    prediction = model.predict(review_vector)

    # Step 4: Convert prediction into sentiment
    sentiment = "positive" if str(prediction[0]) == "1" else "negative"

    print("Original Review:", review)
    print("Processed Review:", processed_review)
    print("Prediction:", prediction)
    print("Model Classes:", model.classes_)
    print("Final Sentiment:", sentiment)

    return jsonify({
    "prediction": sentiment
    })

@app.route("/health", methods=["GET"])
def health():
    return jsonify({"status": "ok"})

if __name__ == "__main__":
    import os
    app.run(
        host="0.0.0.0",
        port=int(os.environ.get("PORT", 5000))
    )