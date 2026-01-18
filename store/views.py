from django.shortcuts import render, redirect
from .models import Student

# Create your views here.

def student_list(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        email = request.POST.get('email')
        age = request.POST.get('age')
        course = request.POST.get('course')
        enrollment_date = request.POST.get('enrollment_date')
        gpa = request.POST.get('gpa')
        
        # Create new student
        student = Student.objects.create(
            name=name,
            email=email,
            age=int(age) if age else 0,
            course=course,
            enrollment_date=enrollment_date,
            gpa=float(gpa) if gpa else None
        )
        return redirect('student')
    
    students = Student.objects.all()
    return render(request, 'student.html', {'students': students})
