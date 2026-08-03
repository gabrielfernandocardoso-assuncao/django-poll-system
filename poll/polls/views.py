from django.shortcuts import render
from .models import Question, Choice, Vote

# Create your views here.
def index(request):
    questions = Question.objects.order_by('-date_added')

    context = {
        'questions' : questions,
    }

    return render(request, 'polls/index.html', context)

def question_detail(request, question_id):
    question = Question.objects.get(id = question_id)
    choices = question.choice_set.all()

    context = {
        'question' : question,
        'choices' : choices
    }

    return render(request, 'polls/detail.html', context)
    