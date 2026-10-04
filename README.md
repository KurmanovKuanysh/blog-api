# Blog API

REST API for a blog built with Django.

## ERD

![ERD](docs/erd.png)

## Project structure

```
blog-api/
├── manage.py
├── requirements/
│   ├── base.txt
│   ├── dev.txt
│   └── prod.txt
├── logs/
├── docs/
│   └── erd.png
├── apps/
│   ├── auths/      # custom user model
│   └── blog/       # posts, comments, categories, tags
└── settings/
    ├── .env        # not committed
    ├── conf.py
    ├── base.py
    ├── urls.py
    ├── wsgi.py
    ├── asgi.py
    └── env/
        ├── local.py
        └── prod.py
```

## Setup

```bash
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements/dev.txt

cp settings/.env.example settings/.env   # then fill in the values

python manage.py makemigrations
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

`BLOG_ENV_ID` in `settings/.env` selects the settings module:
`local` → `settings.env.local`, `prod` → `settings.env.prod`.

## Lint

```bash
ruff check .
```
