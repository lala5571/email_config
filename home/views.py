
from django.shortcuts import render, redirect
from django.core.mail import send_mail
from django.core.exceptions import ValidationError
from django.core.validators import validate_email
from django.conf import settings

from .models import Student

TEACHERS = {
    "teacher1": "12345",
    "teacher2": "67890"
}


def teacher_login(request):
    error = ""

    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        if TEACHERS.get(username) == password:
            request.session["teacher"] = username
            return redirect("compose_email")

        error = "Invalid username or password!"

    return render(request, "login.html", {"error": error})


def compose_email(request):
    if "teacher" not in request.session:
        return redirect("login")

    if request.method == "POST":
        subject = request.POST.get("subject", "").strip()
        body = request.POST.get("body", "").strip()

        results = []

        students = Student.objects.all()

        for student in students:
            try:
                validate_email(student.email)

                sent = send_mail(
                    subject,
                    body,
                    settings.DEFAULT_FROM_EMAIL,
                    [student.email],
                    fail_silently=False
                )

                if sent == 1:
                    status = "Sent"
                else:
                    status = "Failed"

            except ValidationError:
                status = "Invalid"

            except Exception:
                status = "Failed"

            results.append({
                "name": student.name,
                "email": student.email,
                "status": status
            })

        request.session["email_results"] = results

        return redirect("email_report")

    return render(request, "compose.html")


def email_report(request):
    if "teacher" not in request.session:
        return redirect("login")

    results = request.session.get("email_results", [])

    sent_count = sum(r["status"] == "Sent" for r in results)
    invalid_count = sum(r["status"] == "Invalid" for r in results)
    failed_count = sum(r["status"] == "Failed" for r in results)

    return render(request, "report.html", {
        "results": results,
        "sent_count": sent_count,
        "invalid_count": invalid_count,
        "failed_count": failed_count
    })
