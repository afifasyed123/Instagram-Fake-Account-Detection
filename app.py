from flask import Flask, request, jsonify
import joblib

app = Flask(__name__)

# Load trained model
model = joblib.load("fake_account_model.pkl")


def digit_ratio(text):
    if not text:
        return 0
    digits = sum(c.isdigit() for c in text)
    return digits / len(text)

@app.route("/")
def home():
    return "Fake Account Detection API is Running!"
@app.route("/predict", methods=["POST"])
def predict():

    data = request.get_json()

    instagram_url = data["url"]

    # Extract username from URL
    username = instagram_url.rstrip("/").split("/")[-1]

    # -----------------------------
    # SAMPLE FEATURES
    # Replace these later with real scraping
    # -----------------------------

    profile_pic = 1
    username_ratio = sum(c.isdigit() for c in username) / max(len(username), 1)
    fullname_words = 2
    fullname_ratio = 0
    name_equals_username = 0
    description_length = 45
    external_url = 0
    private = 0
    posts = 120
    followers = 3500
    following = 420

    features = [[
        profile_pic,
        username_ratio,
        fullname_words,
        fullname_ratio,
        name_equals_username,
        description_length,
        external_url,
        private,
        posts,
        followers,
        following
    ]]

    prediction = model.predict(features)[0]

    result = "Fake Account" if prediction == 1 else "Real Account"

    return jsonify({
        "username": username,
        "prediction": result
    })

if __name__ == "__main__":
    app.run(debug=True)