# Django REST framework Spike

A spike on using authentication functionality, provided with Django

## Checked functionality

1. Providing REST API for items manipulations
2. Serving content with json suffix pattern
3. Registration/login with authtoken
4. REST API protection with authtoken

## Configuration

1. create and activate Conda environment from conda.yml

```bash
conda env create -f conda.yml
conda activate django-rest-spike-env
```

2. init db

```bash
python manage.py makemigrations
python manage.py migrate
```

3. run server

```bash
python manage.py runserver
```

The application is available with default url `http://8000/`. See available urls in the code.