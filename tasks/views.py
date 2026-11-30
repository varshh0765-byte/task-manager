from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.contrib.auth import login
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.views.decorators.http import require_POST
from .models import Project, Task, TaskComment

def my_project(request, pk):
    return get_object_or_404(Project, pk=pk, members=request.user)

@login_required
def dashboard(request):
    if request.method == "POST":
        name = request.POST.get("name", "").strip()
        if name:
            p = Project.objects.create(name=name, description=request.POST.get("description", ""), owner=request.user)
            p.members.add(request.user)
            return redirect("project", pk=p.pk)
    return render(request, "tasks/dashboard.html", {"projects": request.user.projects.all()})

@login_required
def project(request, pk):
    p = my_project(request, pk)
    if request.method == "POST":
        action = request.POST.get("action")
        if action == "add_task" and request.POST.get("title", "").strip():
            assignee = p.members.filter(pk=request.POST.get("assignee") or 0).first()
            Task.objects.create(project=p, title=request.POST["title"].strip(),
                                description=request.POST.get("description", ""), assignee=assignee)
            messages.success(request, "Task created.")
        elif action == "add_member":
            u = User.objects.filter(username=request.POST.get("username", "").strip()).first()
            if u:
                p.members.add(u)
                messages.success(request, f"{u.username} added to the project.")
            else:
                messages.error(request, "No user with that username.")
        return redirect("project", pk=pk)
    columns = [(code, label, p.tasks.filter(status=code).select_related("assignee")) for code, label in Task.STATUS]
    return render(request, "tasks/project.html", {"p": p, "columns": columns})

@login_required
@require_POST
def move(request, pk):
    t = get_object_or_404(Task, pk=pk, project__members=request.user)
    if request.POST.get("status") in dict(Task.STATUS):
        t.status = request.POST["status"]
        t.save()
    return redirect("project", pk=t.project_id)

@login_required
def task_detail(request, pk):
    t = get_object_or_404(Task, pk=pk, project__members=request.user)
    if request.method == "POST":
        if request.POST.get("action") == "comment" and request.POST.get("text", "").strip():
            TaskComment.objects.create(task=t, user=request.user, text=request.POST["text"].strip())
        elif request.POST.get("action") == "assign":
            t.assignee = t.project.members.filter(pk=request.POST.get("assignee") or 0).first()
            t.save()
            messages.success(request, "Assignee updated.")
        return redirect("task", pk=pk)
    return render(request, "tasks/task.html", {"t": t, "members": t.project.members.all()})

def register(request):
    form = UserCreationForm(request.POST or None)
    if form.is_valid():
        login(request, form.save())
        return redirect("home")
    return render(request, "registration/register.html", {"form": form})
