# Organic Farmers Feedback System

A simple Flask-based web application for collecting and managing feedback about organic farm products.

## Features

- Customer/farmer feedback submission form
- Product rating from 1 to 5
- SQLite database for storing feedback
- Administrator login
- Admin dashboard to view submitted feedback
- Secure, authenticated feedback deletion
- Environment-based configuration for admin credentials and Flask secret key

## Tech Stack

- **Backend:** Python, Flask
- **Database:** SQLite
- **Frontend:** HTML, Bootstrap 4

## Project Structure

```text
Organic-Farmers-Feedback/
├── app.py
├── requirements.txt
├── .env.example
├── .gitignore
├── README.md
└── templates/
    ├── index.html
    ├── feedback.html
    ├── admin.html
    └── view.html
```

> `feedback.db` is intentionally not included in the repository. The application creates it automatically when the app starts.

## Run Locally

### 1. Clone the repository

```bash
git clone <your-repository-url>
cd Organic-Farmers-Feedback
```

### 2. Create a virtual environment

**Windows:**

```bash
python -m venv venv
venv\Scripts\activate
```

**macOS/Linux:**

```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure administrator credentials

Set these environment variables before running the application.

**Windows PowerShell:**

```powershell
$env:SECRET_KEY="replace-with-a-random-secret-key"
$env:ADMIN_USERNAME="admin"
$env:ADMIN_PASSWORD="your-strong-password"
```

**macOS/Linux:**

```bash
export SECRET_KEY="replace-with-a-random-secret-key"
export ADMIN_USERNAME="admin"
export ADMIN_PASSWORD="your-strong-password"
```

### 5. Start the application

```bash
python app.py
```

Open `http://127.0.0.1:5000/` in your browser.

## Security Notes

- Do not commit real passwords, secret keys, `.env` files, or database files.
- Debug mode is disabled by default.
- Administrator credentials are read from environment variables.
- Feedback deletion requires an authenticated administrator session.

## Future Improvements

- Add CSRF protection
- Add form validation and stronger input constraints
- Add feedback search and filtering
- Add charts for rating analytics
- Deploy with a production WSGI server

## Author

Developed as an academic mini-project to demonstrate Flask, SQLite, and web application development.
