# CS3620 Portfolio

A personal portfolio website built with Python and Django for CS3620. The application uses Django views, templates, and database models to display portfolio projects and hobbies.

## About

Hi, I'm Komlan, a Computer Science student interested in technology, programming, and IT.

## Pages

| Page | URL | Description |
|---|---|---|
| Home | `/PortfolioDatabase/` | Welcome message and introduction |
| Hobbies | `/PortfolioDatabase/hobbies/` | Displays hobbies and descriptions from the database |
| Portfolio | `/PortfolioDatabase/portfolio/` | Displays portfolio projects |
| Contact | `/PortfolioDatabase/contact/` | Contact form for submitting a name, email, and message |
| Login | `/login/` | Allows users to log in |

## Features

- View portfolio projects and hobbies.
- Submit contact messages through a form.
- Log in and log out.
- Add, edit, and delete portfolio projects when logged in.
- Restrict portfolio management actions to authenticated users.

## Database Models

- **Hobby:** Stores hobby names, descriptions, and images.
- **Portfolio:** Stores project names, descriptions, and images.
- **Contact:** Stores contact form submissions, including name, email, and message.

The models are registered in Django admin for database management.

## Technologies Used

- Python
- Django
- SQLite
- HTML
- CSS
- Bootstrap 5

## How to Run

1. Install Django: `python -m pip install django`
2. Open a terminal in the folder containing `manage.py`.
3. Apply database migrations: `python manage.py migrate`
4. Start the development server: `python manage.py runserver`
5. Visit [http://127.0.0.1:8000/PortfolioDatabase/](http://127.0.0.1:8000/PortfolioDatabase/)

## GitHub Repository

[CS3620_Portfolio](https://github.com/Komlan-lang/CS3620_Portfolio)

## Author

Komlan