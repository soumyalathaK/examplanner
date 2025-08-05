
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, authenticate, logout
from django.contrib.auth.decorators import login_required
from .forms import ExamForm, RegisterForm
from .models import Exam
from django.contrib import messages

def register_view(request):
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('dashboard')
    else:
        form = RegisterForm()
    return render(request, 'register.html', {'form': form})

def login_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        if user:
            login(request, user)
            return redirect('dashboard')
        else:
            messages.error(request, "Invalid credentials.")
    return render(request, 'login.html')

def logout_view(request):
    logout(request)
    return redirect('login')

@login_required
def dashboard_view(request):
    exams = Exam.objects.filter(user=request.user).order_by('exam_date')
    reminder = None
    if exams.exists():
        closest = exams.first()
        days = closest.days_left()
        if days > 0:
            reminder = f"Next Exam: {closest.subject} in {days} days"
        elif days == 0:
            reminder = f"Next Exam: {closest.subject} is TODAY!"
        else:
            reminder = f"Next Exam: {closest.subject} date passed."
    return render(request, 'dashboard.html', {'exams': exams, 'reminder': reminder})

@login_required
def add_exam_view(request):
    if request.method == 'POST':
        form = ExamForm(request.POST)
        if form.is_valid():
            exam = form.save(commit=False)
            exam.user = request.user
            exam.save()
            messages.success(request, "Exam added.")
            return redirect('dashboard')
    else:
        form = ExamForm()
    return render(request, 'add_exam.html', {'form': form})

@login_required
def edit_exam_view(request, exam_id):
    exam = get_object_or_404(Exam, id=exam_id, user=request.user)
    if request.method == 'POST':
        form = ExamForm(request.POST, instance=exam)
        if form.is_valid():
            form.save()
            messages.success(request, "Exam updated successfully.")
            return redirect('dashboard')
    else:
        form = ExamForm(instance=exam)
    return render(request, 'edit_exam.html', {'form': form, 'exam': exam})

@login_required
def delete_exam_view(request, exam_id):
    exam = get_object_or_404(Exam, id=exam_id, user=request.user)
    if request.method == 'POST':
        exam.delete()
        messages.success(request, "Exam deleted.")
        return redirect('dashboard')
    return render(request, 'confirm_delete.html', {'exam': exam})