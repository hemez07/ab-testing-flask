# A/B Testing Demo Web Application (Flask)

## Overview

This is a simple web application demonstrating a basic A/B testing framework with session stickiness and interaction tracking.  
Users login and are randomly assigned to one of two home page versions (A or B). Their button clicks on these pages are tracked and logged.

---

## Features

- Static intro page with navigation to login  
- Simple login form with optional username  
- Random user distribution (50/50) between Version A and Version B on first login  
- Session management to ensure consistent experience (stickiness)  
- Two distinct home pages (A and B) with unique buttons and styles  
- Click tracking capturing username, assigned version, clicked element, IP address, and timestamp  
- Logged clicks saved to a CSV file (`clicks.csv`) for analysis  

---

## Prerequisites

- Python 3.8 or higher  
- pip (Python package manager)  

---

## Setup Instructions

1. Clone or download the repository to your local machine.

2. Create and activate a virtual environment (recommended):

   ```bash
   python -m venv .venv
   # On Windows:
   .venv\Scripts\activate
   # On macOS/Linux:
   source .venv/bin/activate
3. Install required packages:

pip install -r requirements.txt
4. Run the Flask app:

python app.py
5. Open your browser and navigate tohttp://127.0.0.1:5000

Usage :

Click Go to Login on the intro page.

Enter a username (optional) and submit.

You will be randomly assigned to either Version A or B home page.

Click the button on the page to track interactions.

To test with a different user or version, open a new incognito/private browser window.

Logs of all clicks are saved in clicks.csv in the project root.

Notes :
The clicks.csv file is created automatically on first button click.

Session stickiness uses Flask’s session cookies to ensure consistent version delivery.

For production use, change the app.secret_key in app.py to a secure random value.
