from django.db import models
from django.contrib.auth.models import User

# Creating class Question
class Question(models.Model):
    # text
    text = models.CharField(max_length=200)
    # date_added
    date_added = models.DateTimeField(auto_now_add=True)
    # owner
    owner = models.ForeignKey(User, on_delete=models.CASCADE)

    def __str__(self):
        return self.text
    
# Creating class Choice
class Choice(models.Model):
    # text
    text = models.CharField(max_length=200)
    # question
    question = models.ForeignKey(Question, on_delete=models.CASCADE)

    def __str__(self):
            return self.text
    
# Creating class Vote
class Vote(models.Model):
    # User
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    # Question
    question = models.ForeignKey(Question, on_delete=models.CASCADE)
    # Choice
    choice = models.ForeignKey(Choice, on_delete=models.CASCADE)

    def __str__(self):
            return f"Voto de {self.user} na questão {self.question}"