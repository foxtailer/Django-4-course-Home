# Django 4 Course Home

Simple setup guide for running the Django project locally with PostgreSQL.

---
## Project setup

### 1. Download project, create virtual environment, install requirements

```bash
git clone https://github.com/PythonHubStudio/Django-4-course-Home.git
cd Django-4-course-Home
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```
---

### 2. Install PostgreSQL and create database

```bash
sudo apt install postgresql postgresql-contrib
sudo systemctl start postgresql
sudo systemctl enable postgresql

sudo -i -u postgres psql
CREATE USER home WITH PASSWORD 'home';
CREATE DATABASE home WITH OWNER home;
```
---

### 3. Run the project

```bash
python manage.py migrate
python manage.py loaddata fixtures/goods/categories.json
python manage.py loaddata fixtures/goods/products.json
python manage.py createsuperuser
python manage.py runserver
http://127.0.0.1:8000/ in browser
```


To access the Django admin panel:

```txt
http://127.0.0.1:8000/admin/
```

Use the superuser credentials created with:

```bash
python manage.py createsuperuser
```
---
