from django.shortcuts import render, redirect
from django.db import connection
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required
from django.contrib.auth.password_validation import validate_password
from django.core.exceptions import ValidationError

import logging

from .models import Note


logger = logging.getLogger(__name__)

def index(request):
    notes = Note.objects.filter()
    return render(request, 'index.html', {'notes': notes})


def register(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']

        # [FLAW 4]: Identification and Authentication Failures
#        try:
#            validate_password(password)
#        except ValidationError as e:
#            return render(request, 'register.html', {'errors': e.messages})

        User.objects.create_user(username=username, password=password)
        return redirect('index')
    else:
        return render(request, 'register.html')


def login_view(request):
    if request.method == "POST":
        user = authenticate(
            request,
            username = request.POST['username'],
            password = request.POST['password']
        )

        if user:
            # [FLAW 5]:Security Logging and Monitoring Failures
#            request.session['failed_attempts'] = 0
            login(request, user)
            return redirect('index')
#        else:
#            logger.warning(f'Failed login attempt for username {request.POST['username']}')
#            attempts = request.session.get('failed_attempts', 0) + 1
#            request.session['failed_attempts'] = attempts
#            if attempts >= 3:
#                logger.critical(f'Too many failed attempts for {request.POST['username']}.')
    return render(request, 'login.html')


def logout_view(request):
    logout(request)
    return redirect('index')


@login_required(login_url='/login/')
def add_note(request):
    if request.method == 'POST':
        with connection.cursor() as cursor:
            user=request.user
            title=request.POST['title']
            content=request.POST['content']        

            sql_executable = f"""INSERT INTO notes_note (user_id, title, content)
                                VALUES ('{user.id}', '{title}', '{content}')"""
            cursor.execute(sql_executable)

        # [FLAW 3]: Injection
#        Note.objects.create(
#            user=request.user,
#            title=request.POST['title'],
#            content=request.POST['content']
#        )

    return redirect('index')


def delete_note(request):
    if request.method == 'POST':
        note_id = request.POST.get('note_id')

        # [FLAW 1]: Broken Access Control
        # note = Note.objects.get(id=note_id)
        # if note.user != request.user:
        #   return redirect('index')
        # else:
        #   note.delete()

        Note.objects.filter(id=note_id).delete()
    return redirect('index')
