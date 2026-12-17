from django.shortcuts import render, redirect, get_object_or_404
from django.http import HttpResponseRedirect
from django.contrib.auth.decorators import login_required
from django.contrib.auth import login, logout, authenticate
from . models import Todo
from .forms import TodoForm, LoginForm

# Create your views here.
def login_view(request):
    form = LoginForm()
    if request.method == 'POST':
        form = LoginForm(request.POST)
        if form.is_valid():
            username = form.changed_data.get('username')
            password = form.changed_data.get('password')

            user = authenticate(username=username, password=password)
            if user is not None:
                if user.is_active:
                    login(request, user)
                    return redirect('todo_list')
                else:
                    raise Exception("User is not Active")
            else:
                raise Exception("Incorrect username or Password")

    template_name = 'todo/login.html'
    context = {'form':form}
    return render(request, template_name, context)

def logout_view(request):
    logout(request)
    return redirect('login')

 
@login_required
def list_todos_or_add_new(request):
    todos = Todo.objects.filter( user= request.user)
    form = TodoForm()
    if request.method == 'POST':
        form = TodoForm(request.POST)
        if form.is_valid():
            todo = form.save(commit=False)
            todo.user = request.user 
            todo.save()
            return HttpResponseRedirect(request.META.get('HTTP_REFERER'))
    template_name = 'todo/list.html'
    context = {'todos': todos, 'form': form }
    return render(request,template_name,context)

@login_required
def complete_todo(request, todo_id):
    todo = get_object_or_404(Todo, id=todo_id)
    todo.completed = True
    todo.save()
    return redirect('todo_list')

@login_required
def delete_completed_todos(request):
    # complete_todos = Todo.objects.filter(completed=True)
    # for todo in complete_todo:
    #     todo.delete()
    [todo.delete() for todo in Todo.objects.filter(completed=True)]
    return redirect('todo_list')

@login_required
def delete_all_todos(request):
    [todo.delete() for todo in Todo.objects.all()]
    return redirect('todo_list')
