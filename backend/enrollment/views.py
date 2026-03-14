from django.shortcuts import render
from .models import Student

def enroll_student(request):
    if request.method == "POST":
        name = request.POST.get("name")
        email = request.POST.get("email")
        course = request.POST.get("course")

        Student.objects.create(
            name=name,
            email=email,
            course=course
        )

        return render(request, "enroll.html", {"message": "Student Enrolled Successfully"})

    return render(request, "enroll.html")