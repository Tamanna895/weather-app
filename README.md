# Weather Website

A simple weather website using FastAPI backend and HTML/CSS/JS frontend.

## Setup

1. Create a virtual environment:
   ```powershell
   python -m venv .venv
   .\.venv\Scripts\Activate.ps1
   ```
2. Install dependencies:
   ```powershell
   pip install fastapi uvicorn python-dotenv requests
   ```
3. Set your OpenWeather API key in `.env`.
4. Run the app:
   ```powershell
   uvicorn app.main:app --reload
   ```

## Project structure

- `app/main.py`: FastAPI application
- `app/models.py`: request/response schemas
- `static/index.html`: frontend UI
- `static/styles.css`: frontend styles
- `static/script.js`: frontend logic
- `.env`: API key configuration
