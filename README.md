📝 Notes Manager
A command-line notes manager built with Python. Create, view, and delete notes stored as JSON files.
Features

Add notes with title and text
View all saved notes
Delete notes by ID
Notes persist between sessions
Max notes limit via environment config

Tech Stack

Python 3.11
pathlib — file management
python-dotenv — environment config
json — data storage

Project Structure
notes_app/
├── main.py              # main application
├── requirements.txt     # dependencies
├── .env.example         # environment variables template
├── .gitignore
└── notes/               # auto-created
    └── note_1.json      # each note is a separate file
Setup
1. Clone the repository
bashgit clone https://github.com/your-username/notes-app.git
cd notes-app
2. Create virtual environment
bashpython -m venv venv
venv\Scripts\activate    # Windows
source venv/bin/activate # Mac/Linux
3. Install dependencies
bashpip install -r requirements.txt
4. Create .env file
AUTHOR=YourName
MAX_NOTES=50
NOTES_FOLDER=notes
Usage
bashpython main.py
Menu:
=== Notes Manager ===
1. Add note
2. Show all notes
3. Delete note
4. Exit
Requirements
python-dotenv==1.0.0