# Python Website Health Checker

A beginner-friendly Python project that checks the availability of multiple websites and displays their status, HTTP status codes, and response times in milliseconds.

## Features

- Checks multiple websites from a text file.
- Displays website status as UP or DOWN.
- Shows HTTP status codes.
- Measures response time in milliseconds.
- Handles connection errors and timeouts.
- Continues checking even if one website is unreachable.
- Returns appropriate exit codes for automation.

## Technologies Used

- Python 3
- Requests Library
- Git
- GitHub

## Project Structure

```text
python-website-health-checker/
│
├── check.py
├── sites.txt
├── requirements.txt
├── .gitignore
├── Screenshots/
│   └── website-health-check.png
└── README.md
```

## Installation

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd python-website-health-checker
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

## Configuration

Add website URLs to `sites.txt`, one URL per line.

Example:

```text
https://www.google.com
https://www.microsoft.com
https://www.wikipedia.org
https://www.github.com
https://fake-website-123456.com
```

You can add or remove URLs without changing the Python code.

## How to Run

Execute the following command in your terminal:

```bash
python check.py
```

The script will check every website and display its status, HTTP status code, and response time.

## Output Screenshot

![Website Health Checker Output](Screenshots/website-health-check.png)

## Exit Codes

The script returns:

- `0` – All websites are UP.
- `1` – One or more websites are DOWN.

To check the exit code in Windows PowerShell:

```powershell
echo $LASTEXITCODE
```

## Error Handling

The script uses:

- `timeout=5` to prevent requests from hanging.
- `requests.exceptions.RequestException` to handle connection errors, timeouts, and other request failures.
- HTTP status codes to determine whether a website is UP or DOWN.

A website is considered DOWN when its HTTP status code is 400 or higher.

## Learning Outcomes

Through this project, I learned:

- Python HTTP requests and exception handling.
- Reading URLs from an external text file.
- Measuring website response time.
- Using exit codes in Python scripts.
- Basic Git and GitHub workflow.

## Author

**Sonika Sharma**

Python Website Health Checker – Beginner DevOps Learning Project.
