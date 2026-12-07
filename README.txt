ELDERLY COMPANION - STARTER PROJECT

1. Extract this ZIP file.
2. Open Anaconda Prompt.
3. Change directory to the extracted Elderly_Companion_App folder.
   Example:
   cd path\to\Elderly_Companion_App

4. Install dependencies:
   pip install -r requirements.txt

5. Start the web app:
   streamlit run app.py

The app opens in your browser.

Files:
- app.py: Streamlit website
- database.py: SQLite database functions
- requirements.txt: Python packages
- static/: place CSS or other static assets here
- images/: place project images here

A database file named elderly_data.db is created automatically the first time the app runs.

IMPORTANT:
This is an educational prototype. The emergency button does not send SMS,
call emergency services, or notify a caretaker yet. Do not rely on it for
real emergencies. Health values are user-entered and are not medical diagnoses.
