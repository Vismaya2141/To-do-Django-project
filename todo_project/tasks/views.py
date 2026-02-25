from django.shortcuts import render, redirect, get_object_or_404
from django.views.generic import ListView, CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy
from .models import Task


class TaskListView(ListView):
    """List all tasks."""
    model = Task
    template_name = 'tasks/task_list.html'
    context_object_name = 'tasks'
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['pending_tasks'] = Task.objects.filter(completed=False)
        context['completed_tasks'] = Task.objects.filter(completed=True)
        return context


class TaskCreateView(CreateView):
    """Create a new task."""
    model = Task
    template_name = 'tasks/task_form.html'
    fields = ['title', 'description', 'due_date']
    success_url = reverse_lazy('tasks:task-list')


class TaskUpdateView(UpdateView):
    """Update an existing task."""
    model = Task
    template_name = 'tasks/task_form.html'
    fields = ['title', 'description', 'completed', 'due_date']
    
    def get_success_url(self):
        return reverse_lazy('tasks:task-list')


class TaskDeleteView(DeleteView):
    """Delete a task."""
    model = Task
    template_name = 'tasks/task_confirm_delete.html'
    success_url = reverse_lazy('tasks:task-list')


def toggle_task(request, pk):
    """Toggle task completion status."""
    task = get_object_or_404(Task, pk=pk)
    task.completed = not task.completed
    task.save()
    return redirect('tasks:task-list')
