
from flask import Flask, render_template, request
import re

app = Flask(__name__)

COMMON_PASSWORDS = [
    "password",
    "12345678",
    "123456789",
    "qwerty123",
    "admin123",
    "welcome123",
    "iloveyou",
    "password123"
]


def check_password(password):

    score = 0
    suggestions = []

    if password.lower() in COMMON_PASSWORDS:
        return "Weak", [
            "This is a commonly used password.",
            "Choose a unique password.",
            "Avoid predictable words and number patterns."
        ]

    if len(password) >= 12:
        score += 2
    elif len(password) >= 8:
        score += 1
        suggestions.append("Consider using at least 12 characters.")
    else:
        suggestions.append("Use at least 8 characters.")

    if re.search(r"[A-Z]", password):
        score += 1
    else:
        suggestions.append("Add uppercase letters.")

    if re.search(r"[a-z]", password):
        score += 1
    else:
        suggestions.append("Add lowercase letters.")

    if re.search(r"[0-9]", password):
        score += 1
    else:
        suggestions.append("Include numbers.")

    if re.search(r"[^A-Za-z0-9]", password):
        score += 1
    else:
        suggestions.append("Include special characters.")

    if score <= 2:
        strength = "Weak"
    elif score <= 4:
        strength = "Medium"
    else:
        strength = "Strong"

    if strength != "Strong":
        suggestions.append(
            "Avoid using personal information or predictable patterns."
        )

    return strength, suggestions


@app.route("/", methods=["GET", "POST"])
def home():

    strength = ""
    suggestions = []

    if request.method == "POST":

        password = request.form.get("password", "")

        if password:
            strength, suggestions = check_password(password)
        else:
            suggestions.append("Please enter a password.")

    return render_template(
        "index.html",
        strength=strength,
        suggestions=suggestions
    )


if __name__ == "__main__":
    app.run(debug=True)
