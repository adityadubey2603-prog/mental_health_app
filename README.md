# Mental Health Dashboard (Streamlit)

## Files
- `app/app.py` - Streamlit application
- `Mental_Health_and_Social_Media_Balance_Dataset.csv` - dataset (copied)

## How to run locally
1. Create and activate a Python virtual environment.
   - Windows PowerShell:
     ```powershell
     python -m venv .venv
     .venv\Scripts\Activate.ps1
     ```
   - macOS / Linux:
     ```bash
     python3 -m venv .venv
     source .venv/bin/activate
     ```
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Run the app:
   ```bash
   streamlit run app/app.py
   ```
4. Open the URL printed in the terminal (usually http://localhost:8501).

## What it does
- Interactive plots: univariate, bivariate, correlation heatmap, platform comparison.
- Auto-detects and renames common column names for convenience.
- Use the sidebar to select plots and options.
