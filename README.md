# TaskBoard: Project Management Tool

A simple Trello/Asana-style tool for teams to plan projects, assign tasks and discuss them.

Built as part of my internship tasks.

## Features

- Create group projects and add team members by username
- Project board with To Do, In Progress and Done columns
- Task cards with title and description
- Assign tasks to project members
- Move tasks between columns
- Comments inside each task
- User registration, login and logout

## Tech Stack

| Layer | Technology |
|---|---|
| Frontend | HTML, CSS, JavaScript |
| Backend | Django (Python) |
| Database | SQLite |
| Authentication | Django built-in auth (register, login, logout) |

## Database Design

- **Project**: name, description, owner, members
- **Task**: project, title, description, assignee, status
- **TaskComment**: task, user, text, date
- **User**: Django's built-in user table

## Project Structure

```
task-manager/
|-- manage.py
|-- requirements.txt
|-- taskboard/   (project settings and main URLs)
|-- tasks/       (models, views, URLs)
`-- templates/   (HTML pages)
```

## How to Run

```
pip install -r requirements.txt
python manage.py makemigrations tasks
python manage.py migrate
python manage.py runserver
```

The app starts on port 8000. In GitHub Codespaces, click **Open in Browser** when the pop-up appears.

## Screenshots

**My Projects dashboard**

![My Projects dashboard](Screenshots/1-dashboard.png)

**Project board with task cards**

![Project board with task cards](Screenshots/2-board.png)

**Task with assignee and comments**

![Task with assignee and comments](Screenshots/3-task-comments.png)

**Registration page**

![Registration page](Screenshots/4-register.png)

## What I Learned

- Building a full-stack web app with Django (models, views, templates, URLs).
- Designing a relational database and connecting it to the app.
- Implementing user authentication and protecting pages that need login.
- Running and testing a project in GitHub Codespaces and publishing it on GitHub.
