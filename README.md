# Reading Log

A small command-line tool to keep track of books and reading sessions in a SQLite database.

## Setup
1. Create and activate a virtual environment:
   ```powershell
   python -m venv .venv
   .venv\Scripts\Activate.ps1
   ```
2. Install the dependencies:
   ```powershell
   pip install -r requirements.txt
   ```
3. Create `settings.json` from the example file:
   ```powershell
   Copy-Item settings.example.json settings.json
   ```

## Database
The SQLite database (`reading_log.db`) is stored in the project folder next to `main.py`. It is created automatically on the first run.

## Running the application
```powershell
python main.py
```