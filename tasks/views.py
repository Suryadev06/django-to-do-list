from django.shortcuts import render, redirect, get_object_or_404
from .models import Task
from .forms import TaskForm


def task_list(request):
    """View to display all tasks on the home page."""
    tasks = Task.objects.all()
    return render(request, 'tasks/task_list.html', {'tasks': tasks})


def add_task(request):
    """View to add a new task with title and description."""
    if request.method == 'POST':
        form = TaskForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('task_list')
    else:
        form = TaskForm()
    return render(request, 'tasks/task_form.html', {
        'form': form,
        'page_title': 'Add Task',
        'is_edit': False
    })


def edit_task(request, pk):
    """View to update/edit an existing task."""
    task = get_object_or_404(Task, pk=pk)
    if request.method == 'POST':
        form = TaskForm(request.POST, instance=task)
        if form.is_valid():
            form.save()
            return redirect('task_list')
    else:
        form = TaskForm(instance=task)
    return render(request, 'tasks/task_form.html', {
        'form': form,
        'page_title': 'Edit Task',
        'is_edit': True,
        'task': task
    })


def toggle_task(request, pk):
    """View to toggle task status between completed and pending."""
    task = get_object_or_404(Task, pk=pk)
    task.completed = not task.completed
    task.save()
    return redirect('task_list')


def delete_task(request, pk):
    """View to delete a task."""
    task = get_object_or_404(Task, pk=pk)
    if request.method == 'POST' or request.method == 'GET':
        task.delete()
    return redirect('task_list')
