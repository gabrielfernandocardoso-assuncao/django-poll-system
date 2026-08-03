from django.shortcuts import render
from .models import Question, Choice, Vote
from django.contrib.auth.decorators import login_required
from django.urls import reverse
from django.http import HttpResponseRedirect
from django.db.models import Count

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

@login_required
def vote(request, question_id):
    if request.method == 'POST':
        question = Question.objects.get(id = question_id)
        choice_id = request.POST.get('choice_id')
        select_choice = Choice.objects.get(id = choice_id)

        already_voted = Vote.objects.filter(user=request.user, question=question).exists()
        if request.method == 'POST':
            if already_voted:
                return HttpResponseRedirect(reverse('question_detail', args=[question.id]))
            else:
                new_vote = Vote(user = request.user, question=question, choice = select_choice)
                new_vote.save()

                return HttpResponseRedirect(reverse('results', args=[question.id]))

    context = {'voted' : already_voted}
    return render(request, 'polls/detail.html', context)

def results(request, question_id):
    question = Question.objects.get(id = question_id)
    choices = Choice.objects.filter(question=question).annotate(total_votes=Count('vote'))

    context = {
        'question' : question,
        'choices' : choices
    }

    return render(request, 'polls/results.html', context)

