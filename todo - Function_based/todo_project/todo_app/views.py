from django.shortcuts import get_object_or_404, redirect, render
from django.http import HttpResponse
from .models import Task

# Create your views here.

def task_list(request):
    
    data = Task.objects.all()
    return render(request, 'home.html', {'data': data})

def create(request):
    if request.method == "POST":
        title = request.POST.get("title")
        description = request.POST.get("description")
        Task.objects.create(title = title, description = description)
        return redirect("task_list")
    return render(request, 'add_task.html')

def update_task(request, task_id):
    task = Task.objects.get(id = task_id)
    if request.method == "POST":
        task.title = request.POST.get("title")
        task.description = request.POST.get("description")
        task.save()
        return redirect("task_list")
    return render(request, "update.html", {"task": task})

def delete(request, task_id):
    task = Task.objects.get(id = task_id)
    task.delete()
    return redirect("task_list")