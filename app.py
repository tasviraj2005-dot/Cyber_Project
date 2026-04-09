from flask import Flask, render_template, request
import pandas as pd

app = Flask(__name__)

# -------------------------
# Fake profile scoring logic
# -------------------------
def score_profile(row):
    score = 0
    reasons = []

    followers = row['followers']
    following = row['following']
    posts = row['posts']

    ratio = followers / following if following > 0 else 0

    # follower ratio
    if ratio < 0.1:
        score += 2
        reasons.append("Very low follower ratio")

 # posts logic (NEW)
    if posts == 0:
        score += 2
        reasons.append("No posts")
    elif posts < 3:
        score += 1
        reasons.append("Very few posts")

    # no profile picture
    if row['has_profile_pic'] == 0:
        score += 2
        reasons.append("No profile picture")

    # short bio
    if row['bio_length'] < 10:
        score += 1
        reasons.append("Short bio")

    # suspicious username
    digits = sum(c.isdigit() for c in row['username'])
    if digits > 4:
        score += 1
        reasons.append("Too many digits in username")

    # private account
    if row['is_private'] == 1:
        score += 1
        reasons.append("Private account")

    # new account
    if row['account_age_days'] < 30:
        score += 2
        reasons.append("New account")

    # no link in bio
    if row['has_external_link'] == 0:
        score += 1
        reasons.append("No link in bio")

    # low engagement
    if posts > 0 and followers/posts < 3:
        score += 1
        reasons.append("Low engagement")

    # label
    if score >= 7:
        label = "FAKE"
    elif score >= 4:
        label = "SUSPICIOUS"
    else:
        label = "REAL"

    return score, label, ", ".join(reasons)


@app.route('/')
def home():
    return render_template("index.html")


@app.route('/predict', methods=['POST'])
def predict():

    data = {
        'username': request.form['username'],
        'followers': int(request.form['followers']),
        'following': int(request.form['following']),
        'posts': int(request.form['posts']),
        'bio_length': int(request.form['bio_length']),
        'has_profile_pic': int(request.form['has_profile_pic']),
        'is_private': int(request.form['is_private']),
        'account_age_days': int(request.form['account_age_days']),
        'has_external_link': int(request.form['has_external_link'])
    }

    df = pd.DataFrame([data])
    score, label, reasons = score_profile(df.iloc[0])

    return render_template(
        "result.html",
        score=score,
        label=label,
        reasons=reasons
    )


if __name__ == "__main__":
    app.run(debug=True)