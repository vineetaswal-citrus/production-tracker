from django.urls import path
from . import views

urlpatterns = [
    path('projects/', views.project_list, name='project_list'),
    path('projects/add/', views.project_add, name='project_add'),
    path('projects/edit/<int:id>/', views.project_edit, name='project_edit'),
    path('projects/delete/<int:id>/', views.project_delete, name='project_delete'),

    path('shots/', views.shot_list, name='shot_list'),
    path('shots/add/', views.shot_add, name='shot_add'),

    path('reviews/', views.review_list, name='review_list'),
    path('reviews/add/<int:shot_id>/', views.review_add, name='review_add'),

    path('export/shots/', views.export_shots_excel, name='export_shots_excel'),

    path('comments/<int:shot_id>/', views.comments_page, name='comments_page'),
    path('notifications/', views.notifications_page, name='notifications_page'),
]