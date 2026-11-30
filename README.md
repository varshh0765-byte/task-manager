# TaskBoard: Project Management Tool (Django)

A simple Trello/Asana-style collaboration tool.

Features: registration/login, group projects with members, project boards (To Do / In Progress / Done), task cards, task assignment, comments inside tasks. Database stores users, projects, tasks and comments.

## Run
```
pip install -r requirements.txt
python manage.py makemigrations tasks
python manage.py migrate
python manage.py runserver
```
Tech: HTML, CSS, JavaScript, Django (Python), SQLite.
