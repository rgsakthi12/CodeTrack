from .models import AssessmentFeedback
from django.shortcuts import render
from django.shortcuts import render, redirect

def login_page(request):
    if request.method == "POST":
        return redirect('assessment')

    return render(request, "login.html")
def assessment_page(request):
    if request.method == "POST":

        answers = {
            "q1": "Python",
            "q2": "def",
            "q3": "SQLite",
            "q4": "#",
            "q5": "Boolean",
            "q6": "*",
            "q7": "append()",
            "q8": "Hyper Text Markup Language",
            "q9": "python manage.py runserver",
            "q10": "if"
        }

        score = 0

        for question, correct_answer in answers.items():
            if request.POST.get(question) == correct_answer:
                score += 1

        return render(request, "assessment.html", {
            "submitted": True,
            "score": score
        })

    return render(request, "assessment.html")

def game_page(request):
    return render(request, "game.html")

def home_page(request):
    return render(request, "home.html")
