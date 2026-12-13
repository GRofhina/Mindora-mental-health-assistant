# Mindora – Mental Health Assistant
Intern Id:CIS1009

Mindora is a beginner-friendly mental wellness web application built with Python and Streamlit. It provides supportive, non-clinical wellness features.

## Features
- Supportive keyword-based chatbot
- Daily mood tracker with local JSON storage
- Guided breathing exercise
- Daily affirmations
- Self-care and stress-management tips
- Responsible-use and crisis-support information

## Tech Stack
- Python 3.9+
- Streamlit
- JSON for local mood-entry storage

## Run locally
1. Install Python.
2. Download or clone this repository.
3. Open a terminal in the project folder.
4. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

5. Start the application:

   ```bash
   streamlit run app.py
   ```

6. Open the local URL shown in your terminal (usually http://localhost:8501).

## Project structure
```text
Mindora/
├── app.py
├── requirements.txt
├── README.md
└── .gitignore
```

## Important limitations and safety
Mindora is an educational wellness-support prototype. Its chatbot uses keyword matching and does not use a trained AI model. It does not diagnose, treat, or replace a mental health professional. It is not an emergency service.

Mood entries are stored in `mood_entries.json` on the machine running the app. The file is not encrypted. Avoid entering sensitive or identifying information. For immediate danger, contact local emergency services or visit an emergency department. In India, Tele-MANAS is available at 14416.

## Future improvements
- Optional secure database and authentication
- Clinician-reviewed wellness content
- More languages and accessibility features
- Privacy controls and data export
- Integration with a vetted conversational AI service, with appropriate safety and privacy safeguards

## License
This project is provided for educational use.
