 # Number Guessing Game (Django)

A simple web-based number guessing game built with **Django**.  
The app generates a random number between 1 and 100, and the player tries to guess it.  
Feedback is given after each attempt: **Too high**, **Too low**, or **Correct!**.  

---

##  Features
- Random number generation between 1–100
- Feedback on each guess (too high / too low / correct)
- Session-based tracking of attempts
- Automatic reset after a correct guess
- Simple, clean UI with HTML + CSS

---

## ⚙️ Setup Instructions

1. Clone the repository:
   ```bash
   git clone https://github.com/your-username/number_guessing_game.git
   cd number_guessing_game
 
 Create a virtual environment:

 python -m venv venv
venv\Scripts\activate   # On Windows
source venv/bin/activate # On Mac/Linux

Install dependencies: 
pip install -r requirements.txt

Apply migrations: 
python manage.py migrate


Run the server: 
python manage.py runserver


Open your browser at  http://127.0.0.1:8000/ 

Khairul Haque Python Development Intern @ CodeClause (Batch December 2025)