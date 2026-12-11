from django.contrib import messages
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import AuthenticationForm
from django.shortcuts import render, redirect, get_object_or_404
from django.utils import timezone
from .forms import TaskForm, SignupForm
from .models import Task


def home(request):
    if request.user.is_authenticated:
        return redirect('tasks')
    return render(request, 'tasks/home.html')


def signup(request):
    if request.user.is_authenticated:
        return redirect('tasks')
    form = SignupForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        user = form.save()
        login(request, user)
        messages.success(request, 'Tu cuenta está lista. ¡Vamos a organizar tus tareas!')
        return redirect('tasks')
    return render(request, 'tasks/signup.html', {'form': form})


def signin(request):
    if request.user.is_authenticated:
        return redirect('tasks')
    form = AuthenticationForm(request, data=request.POST or None)
    if request.method == 'POST' and form.is_valid():
        login(request, form.get_user())
        return redirect(request.GET.get('next') or 'tasks')
    return render(request, 'tasks/signin.html', {'form': form})


@login_required
def signout(request):
    if request.method == 'POST':
        logout(request)
    return redirect('home')


@login_required
def tasks(request):
    items = Task.objects.filter(user=request.user, datecompleted__isnull=True)
    query = request.GET.get('q', '').strip()
    if query:
        items = items.filter(title__icontains=query) | items.filter(description__icontains=query)
    return render(request, 'tasks/task_list.html', {
        'tasks': items, 'query': query, 'completed': False,
        'pending_count': Task.objects.filter(user=request.user, datecompleted__isnull=True).count(),
        'completed_count': Task.objects.filter(user=request.user, datecompleted__isnull=False).count(),
    })


@login_required
def tasks_completed(request):
    items = Task.objects.filter(user=request.user, datecompleted__isnull=False)
    return render(request, 'tasks/task_list.html', {
        'tasks': items, 'completed': True,
        'pending_count': Task.objects.filter(user=request.user, datecompleted__isnull=True).count(),
        'completed_count': items.count(),
    })


@login_required
def create_task(request):
    form = TaskForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        task = form.save(commit=False)
        task.user = request.user
        task.save()
        messages.success(request, 'Tarea creada correctamente.')
        return redirect('tasks')
    return render(request, 'tasks/task_form.html', {'form': form, 'heading': 'Nueva tarea', 'button': 'Crear tarea'})


@login_required
def task_detail(request, task_id):
    task = get_object_or_404(Task, pk=task_id, user=request.user)
    form = TaskForm(request.POST or None, instance=task)
    if request.method == 'POST' and form.is_valid():
        form.save()
        messages.success(request, 'Cambios guardados.')
        return redirect('tasks_completed' if task.datecompleted else 'tasks')
    return render(request, 'tasks/task_form.html', {'form': form, 'heading': 'Editar tarea', 'button': 'Guardar cambios', 'task': task})


@login_required
def complete_task(request, task_id):
    task = get_object_or_404(Task, pk=task_id, user=request.user)
    if request.method == 'POST' and task.datecompleted is None:
        task.datecompleted = timezone.now()
        task.save(update_fields=['datecompleted'])
        messages.success(request, '¡Tarea completada!')
    return redirect('tasks')


@login_required
def reopen_task(request, task_id):
    task = get_object_or_404(Task, pk=task_id, user=request.user)
    if request.method == 'POST':
        task.datecompleted = None
        task.save(update_fields=['datecompleted'])
        messages.info(request, 'La tarea volvió a pendientes.')
    return redirect('tasks_completed')


@login_required
def delete_task(request, task_id):
    task = get_object_or_404(Task, pk=task_id, user=request.user)
    if request.method == 'POST':
        task.delete()
        messages.success(request, 'Tarea eliminada.')
    return redirect('tasks')
