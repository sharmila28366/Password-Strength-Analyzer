
# Password Strength Analyzer

A simple web-based Password Strength Analyzer developed using Python and Flask. It checks password strength based on length and character combinations and provides suggestions to improve password security.

## Features

- Checks password length
- Checks uppercase letters
- Checks lowercase letters
- Checks numbers
- Checks special characters
- Identifies some common passwords
- Classifies password strength as Weak, Medium, or Strong
- Provides suggestions to improve password strength
- Show/Hide password option
- Visual password strength indicator

## Technologies Used

- Python
- Flask
- HTML
- CSS
- JavaScript

## Project Structure

```text
Password-Strength-Analyzer/
│
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
│
├── templates/
│   └── index.html
│
└── static/
    └── style.css
```

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/sharmila28366/Password-Strength-Analyzer.git
```

### 2. Open the Project Folder

```bash
cd Password-Strength-Analyzer
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

### 4. Activate the Virtual Environment

For Windows:

```bash
venv\Scripts\activate
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Run the Application

```bash
python app.py
```

### 7. Open in Browser

Visit:

```text
http://127.0.0.1:5000
```

## How It Works

1. Enter a sample password.
2. Click the Analyze button.
3. The application checks password length and character combinations.
4. It displays the strength level.
5. It provides suggestions to improve password strength.

## Security Note

This project is developed for educational purposes. It uses a small sample list of common passwords and basic password-strength checks. It does not guarantee that a password is secure. Passwords are not intentionally stored by this application. Use sample passwords for testing.

## Author

Sharmila Murugan

## GitHub Repository

https://github.com/sharmila28366/Password-Strength-Analyzer
