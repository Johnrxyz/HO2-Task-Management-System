# Simple Event Registration System

A Django web application that allows users to register for an event through a secure, validated form. Submitted data is validated server-side and saved to a SQLite database.

---

## Project Description

Users fill out a registration form with their full name, Gmail address, age, and password. The form enforces the following rules:

- Full name must be at least 5 characters.
- Email must end with `@gmail.com`.
- Age must be 18 or older.
- Password must be at least 8 characters.

Valid submissions are saved to the database and the user sees a success message. Invalid submissions re-render the form with field-level error messages.

---

## Local Setup and Run Instructions

### Prerequisites

- Python 3.10 or later
- pip

### Steps

1. Clone or download this repository and navigate into it:

   ```
   cd "HO2 - Simple Event Registration System"
   ```

2. Create and activate a virtual environment:

   ```
   python -m venv venv
   venv\Scripts\activate        # Windows
   source venv/bin/activate     # macOS / Linux
   ```

3. Install dependencies:

   ```
   pip install -r requirements.txt
   ```

4. Move into the Django project directory:

   ```
   cd event_system
   ```

5. Apply migrations:

   ```
   python manage.py migrate
   ```

6. Start the development server:

   ```
   python manage.py runserver
   ```

7. Open your browser and visit `http://127.0.0.1:8000/` to see the registration form.

---

## PythonAnywhere Deployment Instructions

### 1. Upload or clone the project

Log in to PythonAnywhere, open a **Bash console**, and clone your repository:

```
git clone https://github.com/<your-username>/<your-repo>.git
```

Or upload the project files via the **Files** tab.

### 2. Create a virtual environment

```
mkvirtualenv --python=python3.10 event_env
pip install -r requirements.txt
```

### 3. Configure the Web App

1. Go to the **Web** tab and click **Add a new web app**.
2. Choose **Manual configuration** and select **Python 3.10**.
3. Set the **Source code** path to:
   ```
   /home/<your-username>/<your-repo>/event_system
   ```
4. Set the **Working directory** to the same path.
5. Set the **Virtualenv** path to:
   ```
   /home/<your-username>/.virtualenvs/event_env
   ```

### 4. Configure the WSGI file

Click the link to edit your WSGI configuration file and replace its entire content with:

```python
import os
import sys

path = '/home/<your-username>/<your-repo>/event_system'
if path not in sys.path:
    sys.path.insert(0, path)

os.environ['DJANGO_SETTINGS_MODULE'] = 'event_system.settings'

from django.core.wsgi import get_wsgi_application
application = get_wsgi_application()
```

Replace `<your-username>` and `<your-repo>` with your actual values.

### 5. Apply migrations on PythonAnywhere

In a Bash console, with your virtualenv active:

```
cd /home/<your-username>/<your-repo>/event_system
python manage.py migrate
```

### 6. Collect static files (optional for development)

```
python manage.py collectstatic --noinput
```

### 7. Reload the web app

Click the green **Reload** button on the **Web** tab. Your app will be live at:

```
https://<your-username>.pythonanywhere.com/
```
