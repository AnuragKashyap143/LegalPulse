
Make sure you have Python 3.10+ installed.

```bash
pip install -r requirements.txt
```


```bash
cd legalpulse
python manage.py makemigrations
python manage.py migrate
```


```bash
python manage.py createsuperuser
```


```bash
python manage.py runserver
```

Visit: http://127.0.0.1:8000

---

## Project Structure

```
legalpulse/
├── manage.py
├── requirements.txt
├── legalpulse/
│   ├── __init__.py
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
└── polls/
    ├── __init__.py
    ├── apps.py
    ├── models.py
    ├── views.py
    ├── forms.py
    ├── urls.py
    └── templates/
        └── polls/
            ├── base.html
            ├── home.html
            ├── login.html
            ├── register.html
            ├── about.html
            └── contact.html
```

## Features

- **Home Page**: Live poll on prenuptial agreements, shows all responses
- **Login**: Email or username login with show/hide password
- **Register**: Full form with password strength indicator + match validation
- **Navbar**: Home, About, Contact Us, Login/Register (or Logout when logged in)
- **Vote Guard**: Must be logged in to submit; can view all responses without login
- **One Vote Per User**: Prevents duplicate voting
- **Vote Stats**: Yes/No progress bar with counts
