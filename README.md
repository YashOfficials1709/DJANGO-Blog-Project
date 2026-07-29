# Django Blog Project

A fully functional Django blog application built as a learning project.

## Features

- User authentication with registration and login
- Blog post creation, editing, deletion, and publishing
- Post detail pages with clean Bootstrap-style templates
- Tag-based post filtering and search functionality
- Email sharing for blog posts
- Admin backend for managing users and content

## Project Structure

- `mysite/` — Django project settings and configuration
- `mysite/account/` — User registration, login, and account views
- `mysite/blog/` — Blog models, views, forms, and templates
- `mysite/mysite/` — Core settings, URLs, and deployment files

## Getting Started

1. Clone the repository:
   ```bash
   git clone https://github.com/YashOfficials1709/DJANGO-Blog-Project.git
   cd DJANGO-Blog-Project
   ```

2. Create and activate a virtual environment:
   ```bash
   python -m venv env
   env\Scripts\activate
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

4. Apply migrations:
   ```bash
   python manage.py migrate
   ```

5. Start the development server:
   ```bash
   python manage.py runserver
   ```

6. Open the site in your browser:
   ```
   http://127.0.0.1:8000/
   ```

## Notes

- Add your own email backend configuration in `mysite/mysite/settings.py` for sharing posts.
- Create a superuser with:
  ```bash
  python manage.py createsuperuser
  ```

## License

This project is provided as-is for learning and demonstration purposes.

