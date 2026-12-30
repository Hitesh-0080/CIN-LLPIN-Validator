# CIN & LLPIN Validator

## Live Demo

[Open CIN & LLPIN Validator](https://cin-llpin-validator.onrender.com)

A web-based application built with Python and FastAPI to validate Corporate Identification Numbers (CIN) and Limited Liability Partnership Identification Numbers (LLPIN).

## Features

- Validate individual CIN and LLPIN identifiers.
- Perform bulk validation of multiple identifiers.
- Identify valid and invalid formats.
- Display detailed CIN information.
- View validation statistics through dashboard cards.
- Download validation results as a CSV file.
- Simple and responsive web interface.

## Technologies Used

- Python
- FastAPI
- JavaScript
- HTML
- CSS
- CSV

## Project Structure

```text
CIN-Checker/
│
├── app.py
├── main.py
├── validator.py
├── cin_parser.py
├── llpin_validator.py
├── test_validator.py
├── test_parser.py
├── test_llpin.py
├── requirements.txt
├── README.md
├── .gitignore
│
└── static/
    ├── index.html
    ├── style.css
    └── script.js
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 2. Navigate to the project directory

```bash
cd CIN-Checker
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the virtual environment

Windows:

```bash
venv\Scripts\activate
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Start the application

```bash
python -m uvicorn app:app --reload
```

### 7. Open the application

Visit:

```text
http://127.0.0.1:8000/
```

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Opens the web application |
| POST | `/validate` | Validates one identifier |
| POST | `/validate/bulk` | Validates multiple identifiers |
| POST | `/validate/bulk/csv` | Downloads validation results as CSV |
| GET | `/docs` | Opens interactive API documentation |

## Sample Test Identifiers

```text
U72900KA2020PTC134567
AAB-1234
INVALID123
U72900XX2020PTC134567
```

These are test inputs for demonstrating format validation, not verified company or LLP records.

## Important Disclaimer

This application performs format-based validation only. It does not verify the actual existence, registration status, or legal authenticity of companies or LLPs against official Ministry of Corporate Affairs (MCA) records.

## Author

Developed as part of the FileSure AI Builder Intern assignment.