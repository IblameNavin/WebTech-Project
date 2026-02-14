# Navin Ayer Personal Portfolio

A full-stack personal portfolio website built with Flask, SQLAlchemy, and Bootstrap 5.

## Features

*   **Home**: Introduction and showcase of skills.
*   **About**: Bio and detailed skills list.
*   **Projects**: Gallery of projects with filtering and details.
*   **Contact**: Functional contact form (saves messages to database).
*   **Admin Dashboard**: Secure login for site owner to manage projects.
    *   Create, Edit, Delete projects.
    *   View messages (Database stored).

## Tech Stack

*   **Backend**: Python, Flask, Flask-SQLAlchemy, Flask-Login, Flask-Migrate, Flask-WTF.
*   **Frontend**: HTML5, CSS3, Bootstrap 5, Jinja2.
*   **Database**: SQLite (Development).

## Installation

1.  **Clone the repository:**
    ```bash
    git clone <repository-url>
    cd portfolio
    ```

2.  **Create and activate a virtual environment:**
    ```bash
    python -m venv venv
    # Windows
    venv\Scripts\activate
    # macOS/Linux
    source venv/bin/activate
    ```

3.  **Install dependencies:**
    ```bash
    pip install -r requirements.txt
    ```

4.  **Set up environment variables:**
    Create a `.env` file in the root directory:
    ```
    FLASK_APP=run.py
    FLASK_ENV=development
    SECRET_KEY=your-secret-key
    DATABASE_URL=sqlite:///portfolio.db
    ```

5.  **Initialize the database:**
    ```bash
    flask db init
    flask db migrate -m "Initial migration"
    flask db upgrade
    ```

6.  **Seed initial data (optional):**
    ```bash
    python seed.py
    ```

7.  **Run the application:**
    ```bash
    flask run
    ```

8.  Access the application at `http://127.0.0.1:5000`.

## Admin Access

*   **Login URL**: `/login`
*   **Default Credentials** (if seeded):
    *   Username: `admin`
    *   Password: `password123`

## Project Structure

*   `app/`: Application source code.
    *   `templates/`: HTML templates.
    *   `static/`: CSS, JS, Images.
    *   `models.py`: Database models.
    *   `routes.py`: URL routing and view functions.
    *   `forms.py`: Wtf forms.
*   `migrations/`: Database migration scripts.
*   `config.py`: Configuration settings.
*   `run.py`: Application entry point.
