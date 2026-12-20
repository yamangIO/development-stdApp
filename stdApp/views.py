from django.contrib import messages
from django.shortcuts import get_object_or_404, redirect, render

from .forms import StudentForm
from .models import Student


def index(request):
    if request.method == 'POST':
        form = StudentForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Student registered successfully.')
            return redirect('index')
    else:
        form = StudentForm()

    return render(request, 'index.html', {
        'form': form,
        'students': Student.objects.all(),
    })


def edit_student(request, pk):
    student = get_object_or_404(Student, pk=pk)

    if request.method == 'POST':
        form = StudentForm(request.POST, instance=student)
        if form.is_valid():
            form.save()
            messages.success(request, 'Student details updated successfully.')
            return redirect('index')
    else:
        form = StudentForm(instance=student)

    return render(request, 'index.html', {
        'form': form,
        'students': Student.objects.all(),
        'editing_student': student,
    })


def delete_student(request, pk):
    student = get_object_or_404(Student, pk=pk)
    if request.method == 'POST':
        student.delete()
        messages.success(request, 'Student deleted successfully.')
        return redirect('index')

    return render(request, 'index.html', {
        'form': StudentForm(),
        'students': Student.objects.all(),
        'deleting_student': student,
    })
