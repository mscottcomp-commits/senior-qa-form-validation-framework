![Python Playwright Form Validation Tests](https://github.com/mscottcomp-commits/senior-qa-form-validation-framework/actions/workflows/python-playwright.yml/badge.svg)
# Senior QA Form Validation Automation Framework

This project is a Python, Playwright, and pytest automation framework that validates a custom QA contact form. It demonstrates form validation testing, negative testing, positive testing, responsive testing, HTML reporting, screenshot support, Page Object Model structure, and GitHub Actions CI/CD execution.

## Project Purpose

The goal of this project is to demonstrate how a Senior QA Analyst can translate manual QA form validation experience into automation coverage.

This framework validates common business rules found in real-world forms, including:

- Required field validation
- Invalid email validation
- Invalid phone validation
- Dropdown required validation
- Message field required validation
- Successful valid form submission
- Mobile responsive validation
- Validation error clearing after corrected input

## Tech Stack

- Python
- Playwright
- pytest
- pytest-html
- Git
- GitHub
- GitHub Actions

## Project Structure

```text
senior-qa-form-validation-framework/
│
├── app/
│   └── form.html
│
├── pages/
│   └── form_page.py
│
├── tests/
│   └── test_form_validation.py
│
├── reports/
│
├── screenshots/
│
├── .github/
│   └── workflows/
│       └── python-playwright.yml
│
├── conftest.py
├── pytest.ini
├── requirements.txt
├── .gitignore
└── README.md
Test Coverage
Test Scenario	QA Value
Empty form submission	Confirms required fields block incomplete submissions
Invalid email validation	Confirms bad email formats are rejected
Invalid phone validation	Confirms short phone numbers are rejected
Valid form submission	Confirms the happy path works
Mobile viewport validation	Confirms the form is visible and usable on a phone-sized screen
Dropdown required validation	Confirms the user must select a reason for contact
Message field required validation	Confirms blank messages are rejected
Error clearing after correction	Confirms the form recovers after the user fixes invalid data
How to Run Locally

Clone the repository:

git clone https://github.com/mscottcomp-commits/senior-qa-form-validation-framework.git
cd senior-qa-form-validation-framework

Create and activate a virtual environment:

python -m venv venv

For Windows PowerShell:

.\venv\Scripts\Activate.ps1

Install dependencies:

python -m pip install -r requirements.txt

Install Playwright Chromium:

python -m playwright install chromium

Run the test suite:

python -m pytest

Expected result:

8 passed
HTML Test Report

This project uses pytest-html to generate an HTML report.

After running the tests, the report is created here:

reports/report.html
Screenshot Support

The framework includes screenshot-on-failure support through conftest.py.

When a test fails, screenshots can be saved to:

screenshots/

This supports QA evidence collection for debugging, defect reporting, and regression validation.

GitHub Actions CI/CD

This project includes a GitHub Actions workflow that runs the automated test suite on every push or pull request.

Workflow file:

.github/workflows/python-playwright.yml

The workflow:

Checks out the repository
Installs Python
Installs project dependencies
Installs Playwright Chromium
Runs the pytest suite
Uploads the HTML report as an artifact
Uploads screenshots as artifacts when available
QA Skills Demonstrated

This project demonstrates:

Form validation testing
Positive and negative test coverage
Business rule validation
Regression test automation
Responsive testing
Page Object Model framework design
HTML test reporting
Screenshot evidence support
GitHub Actions CI/CD execution
Git/GitHub project workflow
Portfolio Summary

Built a Python/pytest Playwright form validation automation framework using Page Object Model design to validate required fields, invalid email and phone handling, dropdown rules, successful form submission, mobile responsiveness, HTML reports, screenshot support, and GitHub Actions CI/CD execution.