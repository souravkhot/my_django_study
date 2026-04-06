from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.urls import reverse_lazy
from django.views import generic
from .models import Task
from .forms import TaskForm

def home_page_view(request):
    if request.method == 'POST':
        if request.user.is_authenticated:
            form = TaskForm(request.POST)
            if form.is_valid():
                task = form.save(commit=False)
                task.user = request.user
                task.save()
                return redirect('/')
    else:
        form = TaskForm()

    if request.user.is_authenticated:
        all_tasks = Task.objects.filter(user=request.user).order_by('-created_at')
    else:
        all_tasks = []
    
    return render(request, 'home.html', {'task_list': all_tasks, 'form': form})

@login_required
def delete_task_view(request, task_id):
    task = get_object_or_404(Task, id=task_id, user=request.user)
    task.delete()
    return redirect('/')

@login_required
def complete_task_view(request, task_id):
    task = get_object_or_404(Task, id=task_id, user=request.user)
    task.completed = not task.completed
    task.save()
    return redirect('/')

class SignUpView(generic.CreateView):
    form_class = UserCreationForm
    success_url = reverse_lazy('login')
    template_name = 'registration/signup.html'

class TaskDetailView(generic.DetailView):
    model = Task
    template_name = 'task_detail.html'
    context_object_name = 'task'