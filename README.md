# CS3620 Portfolio

A personal portfolio website built with Django for CS3620. The pages pull their content from a database and display it through Django views.

## About

Hi, I'm Komlan, a Computer Science student interested in technology, programming, and IT.

## Pages

| Page | URL | What it shows |
|---|---|---|
| Home | `/PortfolioDatabase/` | Welcome message and a short summary about me |
| Hobbies | `/PortfolioDatabase/hobbies/` | Hobby names and descriptions from the database |
| Portfolio | `/PortfolioDatabase/portfolio/` | Project names and descriptions from the database |
| Contact | `/PortfolioDatabase/contact/` | Student email |

## Database Models

- **Hobby**: name and description
- **Portfolio**: name and description

Both models are registered in the Django admin, where the data is added and edited.

## How to Run

1. Install Django: `pip install django`
2. Open a terminal in the folder that contains `manage.py`
3. Start the server: `python manage.py runserver`
4. Visit http://127.0.0.1:8000/PortfolioDatabase/

## Tech Used

- Python
- Django
- SQLite

## Author

Komlan
