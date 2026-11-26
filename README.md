# Blood Donation Website

A Flask web app where people can register as blood donors and search donors by blood group and city.
!README.md[Donor list](screenshots/donors.png)
!README.md[Registration form](screenshots/register.png)

## Features
- Donor registration form with validation (name, age 18 to 65, blood group, city)
- Duplicate check (same name and city)
- Donor list with search by blood group and city
- SQLite database

## Tech
Python, Flask, SQLite, HTML

## How to run
1. Create and activate a virtual environment: `python -m venv venv`, then `venv\Scripts\activate`
2. Install the libraries: `pip install -r requirements.txt`
3. Start the app: `python app.py`
4. Open http://127.0.0.1:5000/register
