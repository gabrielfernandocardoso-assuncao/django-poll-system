from django.urls import path, include
from . import views

urlpatterns = [    
    path('', views.index, name='index'),
    path('question/<int:question_id>', views.question_detail, name='question_detail'),
    path('question/<int:question_id>/vote/', views.vote, name='vote'),
    path('question/<int:question_id>/results/', views.results, name='results')
]
