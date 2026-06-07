# CyberSec Password Strength Analyzer

A modern, production-ready Password Strength Analyzer web application built for cybersecurity evaluation. This application provides real-time, comprehensive password strength analysis, helpful suggestions, and protects against common vulnerabilities like dictionary words and password reuse.

## Project Objective

The goal of this project is to build an interactive educational and utility tool demonstrating core concepts of password security. It serves to educate users on creating strong, resilient passwords while offering a secure backend to demonstrate safe data handling practices, making it an ideal showcase for a Cyber Security internship portfolio.

## Features

- **Real-Time Analysis:** Instant visual feedback with a dynamic strength meter as you type.
- **Comprehensive Evaluation:** Checks for length, uppercase, lowercase, numbers, and special characters.
- **Advanced Dictionary Check:** Integrated with Dropbox's `zxcvbn` library to detect common passwords, names, and predictable patterns.
- **Constructive Suggestions:** Provides actionable feedback on how to improve password security.
- **Password Generator:** A built-in feature to generate cryptographically secure passwords.
- **Password History & Reuse Prevention:** Demonstrates database integration using SQLite and `bcrypt`. It securely hashes submitted passwords and prevents users from saving previously used passwords.
- **Modern UI:** A clean, responsive, cybersecurity-themed interface with glassmorphism effects and dark mode aesthetics.

## Technologies Used

### Backend
- **Python 3:** Core programming language.
- **Flask:** Lightweight web framework for handling API endpoints and routing.
- **SQLite3:** Relational database for storing password history.
- **Bcrypt:** Cryptographic library for securely hashing passwords with salts.
- **Zxcvbn:** Advanced password strength estimator.

### Frontend
- **HTML5 & CSS3:** Semantic structure and modern styling (Vanilla CSS, no heavy frameworks).
- **JavaScript (ES6):** Handles real-time DOM manipulation, asynchronous API requests (AJAX/Fetch), and debouncing.
- **Google Fonts:** `Inter` and `Fira Code`.

## Basic Cryptography Concepts Demonstrated

1. **Hashing vs. Encryption:** This project demonstrates *hashing* using `bcrypt`. Unlike encryption (which is two-way and can be decrypted), hashing is a one-way mathematical function. We cannot reverse the hash to find the plain text password.
2. **Salting:** `bcrypt` automatically generates a random "salt" for each password before hashing. This protects against rainbow table attacks (precomputed hash dictionaries), ensuring that two identical passwords will have completely different hashes in the database.

## How Password Strength is Calculated

The application uses a hybrid approach to evaluate password strength (Score: 0-100):
1. **Algorithmic Estimation:** The `zxcvbn` library analyzes the password against extensive dictionaries (English words, common passwords, names) and detects patterns (like `123456`, `qwerty`, repeated characters, dates). It returns a base score (0-4).
2. **Strict Criteria Matching:** The application performs Regex checks for specific required character types (Uppercase, Lowercase, Digits, Symbols) and minimum length (8+).
3. **Scoring:** The base score is mapped to a 0-100 scale, with additional points awarded for meeting the strict criteria. It is then categorized into *Weak*, *Medium*, *Strong*, or *Very Strong*.

## Setup and Execution Steps

### Prerequisites
- Python 3.8+ installed on your system.

### Installation

1. **Clone or Download the Repository**
   Navigate to the project folder in your terminal.
   ```bash
   cd "Password Strength Analyzer"
   ```

2. **(Optional but Recommended) Create a Virtual Environment**
   ```bash
   python -m venv venv
   # On Windows:
   venv\Scripts\activate
   # On macOS/Linux:
   source venv/bin/activate
   ```

3. **Install Dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Run the Application**
   ```bash
   flask run
   ```
   *Alternatively, run `python app.py`.*

5. **Access the App**
   Open your web browser and navigate to: `http://127.0.0.1:5000`

## Screenshots

*(Place your screenshots in the `screenshots` folder and link them here)*

- **Dashboard View:** `![Dashboard](screenshots/dashboard.png)`
- **Strength Evaluation:** `![Evaluation](screenshots/evaluation.png)`
- **History Warning:** `![Warning](screenshots/history-warning.png)`

---
*Developed for Cyber Security Internship Portfolio.*
