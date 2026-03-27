# Flashbomb - Installation Guide

This guide will help you set up and run the Flashbomb application on your local machine.

## Prerequisites

Before installing Flashbomb, ensure you have the following:

- **Python 3.8 or higher** - [Download Python](https://www.python.org/downloads/)
- **pip** - Python package manager (comes with Python)
- **Git** (optional) - For version control

## Installation Steps

### 1. Clone or Download the Project

If you have Git installed:
```bash
git clone <repository-url>
cd flashbomb
```

Or download the ZIP file and extract it.

### 2. Create a Virtual Environment (Recommended)

```bash
# Windows (cmd.exe)
python -m venv venv
venv\Scripts\activate

# Windows (PowerShell)
python -m venv venv
.\venv\Scripts\Activate

# Linux/MacOS
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables

Copy the `.env.example` file to `.env` and configure the following:

```bash
# Database Configuration
DATABASE_URL=sqlite:///flashbomb.db

# Flask Configuration
SECRET_KEY=your-secret-key-here
FLASK_ENV=development

# API Keys (if required)
OPENAI_API_KEY=your-openai-api-key
ANTHROPIC_API_KEY=your-anthropic-api-key
```

> **Note:** For production deployment, update `FLASK_ENV=production` and use a strong, unique secret key.

### 5. Initialize the Database

The database will be automatically created when you run the application. If you need to manually initialize it:

```bash
python -c "from app import app, db; app.app_context().push(); db.create_all()"
```

## Running the Application

### Option 1: Using the Startup Script (Windows)

Simply double-click `start_server.bat` or run:

```bash
start_server.bat
```

### Option 2: Using PowerShell Script

```bash
start_server.ps1
```

### Option 3: Manual Run

```bash
python app.py
```

Or if using the virtual environment:

```bash
# Windows
venv\Scripts\python app.py

# Linux/MacOS
venv/bin/python app.py
```

The application will start on `http://localhost:5000` by default.

## Troubleshooting

### Common Issues

#### 1. Module Not Found Errors

Ensure all dependencies are installed:
```bash
pip install -r requirements.txt
```

#### 2. Port Already in Use

If port 5000 is occupied, change the port in `app.py`:
```python
if __name__ == "__main__":
    app.run(debug=True, port=5001)  # Change to different port
```

#### 3. Database Errors

Delete the existing database file and restart:
```bash
del flashbomb.db
python app.py
```

#### 4. API Key Errors

Ensure your `.env` file contains valid API keys. Some features require:
- OpenAI API key (for AI-powered features)
- Anthropic API key (for AI-powered features)

## Project Structure

```
flashbomb/
├── app.py                  # Main application entry point
├── requirements.txt        # Python dependencies
├── start_server.bat        # Windows startup script
├── start_server.ps1        # PowerShell startup script
├── .env                    # Environment variables
├── app/
│   ├── __init__.py         # App initialization
│   ├── routes.py           # Application routes
│   ├── auth.py             # Authentication logic
│   ├── utils.py            # Utility functions
│   └── services/
│       ├── ai.py           # AI services
│       └── scraping.py     # Web scraping services
├── templates/              # HTML templates
└── uploads/                # User uploaded files
```

## Development

To run in debug mode with auto-reload:

```bash
export FLASK_ENV=development
python app.py
```

## Deployment

For production deployment:

1. Set `FLASK_ENV=production` in `.env`
2. Use a production-grade WSGI server (Gunicorn, uWSGI)
3. Configure a reverse proxy (Nginx, Apache)
4. Set up SSL/HTTPS

Example with Gunicorn:
```bash
pip install gunicorn
gunicorn -w 4 -b 0.0.0.0:5000 app:app
```

## Getting Help

If you encounter issues not covered here, please:
- Check the error messages in the console
- Review the application logs
- Open an issue on the project repository

---

For more information, see the documentation in `README.md` or visit the project wiki.
