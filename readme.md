# Instagram Fake Profile Detector

A web-based application built using Python and Flask that detects whether an Instagram account is **REAL**, **SUSPICIOUS**, or **FAKE** based on multiple profile characteristics. The system uses rule-based scoring and analyzes common patterns observed in fake or spam accounts.

---

## Overview

Fake Instagram profiles are commonly used for spam, scams, phishing, and misinformation. This project aims to identify suspicious accounts using profile metadata such as followers, posts, bio information, and account age.

The application provides a simple web interface where users can manually enter profile details. The system then evaluates the input using a scoring algorithm and classifies the account.

---

## Features

- Web-based interface using Flask
- Clean Bootstrap UI
- Manual profile data entry
- Rule-based scoring system
- Fake / Suspicious / Real classification
- Explanation of detection reasons
- Lightweight and fast
- No external API required
- Easy to modify detection rules

---

## Detection Factors

The system evaluates profiles based on the following attributes:

- Followers count
- Following count
- Followers / Following ratio
- Number of posts
- Bio length
- Profile picture presence
- Private vs Public account
- Account age (days)
- Suspicious username (digits)
- Link in bio
- Engagement (followers vs posts)

---

## Scoring Logic

Each suspicious behavior increases a score.

Classification:

- Score >= 7 → FAKE
- Score >= 4 → SUSPICIOUS
- Score < 4 → REAL

The result page also shows the reasons that contributed to the classification.

---

## Project Structure
instagram_fake_detector
│
├── app.py
│
└── templates
├── index.html
└── result.html


---

## Technologies Used

- Python
- Flask
- Pandas
- HTML
- CSS
- Bootstrap 5

---

## Installation

Install dependencies:


---

## How to Run

Navigate to project folder:

Run the application:

Open browser and go to:
http://127.0.0.1:5000

---

## Input Fields

The application requires the following inputs:

- Username
- Followers count
- Following count
- Posts count
- Bio length
- Profile picture (Yes/No)
- Account type (Public/Private)
- Account age in days
- Link in bio (Yes/No)

---

## Example

Input:

- Username: user12345
- Followers: 15
- Following: 800
- Posts: 0
- Bio Length: 3
- Profile Picture: No
- Private: Yes
- Account Age: 7
- Link in Bio: No

Output:

FAKE

Reasons:

- Very low follower ratio
- No posts
- No profile picture
- Short bio
- New account

---

## Use Cases

- Social media research
- Cybersecurity awareness
- Fake account detection demo
- Academic project
- Instagram bot detection prototype

---

## Limitations

- Rule-based logic (not ML-based)
- Manual input required
- No real-time Instagram scraping
- Does not analyze images or content

---

## Future Improvements

- Machine learning model integration
- Real Instagram scraping
- CSV bulk upload feature
- Engagement rate calculation
- Dashboard analytics
- Cloud deployment

---

## Author

Instagram Fake Profile Detector  
Python Flask Web Application Project