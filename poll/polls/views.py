from django.shortcuts import render
from .models import Question, Choice, Vote

# Create your views here.
def index(request):
    questions = Question.objects.order_by('-date_added')

    context = {
        'questions' : questions,
    }

    return render(request, 'polls/index.html', context)
    