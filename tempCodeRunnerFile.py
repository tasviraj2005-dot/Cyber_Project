from flask import Flask, render_template, request
from model import train_model, predict

app = Flask(__name__)

model, scaler = train_model()

@app.route("/", methods=["GET", "POST"])
def index():
    prediction = None
    confidence = None

    if request.method == "POST":
        data = {
            "profile_pic": int(request.form["profile_pic"]),
            "nums_length_username": int(request.form["nums_length_username"]),
            "fullname_words": int(request.form["fullname_words"]),
            "nums_length_fullname": int(request.form["nums_length_fullname"]),
            "name_equals_username": int(request.form["name_equals_username"]),
            "description_length": int(request.form["description_length"]),
            "external_url": int(request.form["external_url"]),
            "private": int(request.form["private"]),
            "num_posts": int(request.form["num_posts"]),
            "num_followers": int(request.form["num_followers"]),
            "num_follows": int(request.form["num_follows"]),
        }

        prediction, confidence = predict(model, scaler, data)

    return render_template("index.html", prediction=prediction, confidence=confidence)

if __name__ == "__main__":
    app.run(debug=True)