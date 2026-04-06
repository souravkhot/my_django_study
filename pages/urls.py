from django.urls import path
from .views import home_page_view, delete_task_view, complete_task_view, SignUpView, TaskDetailView

urlpatterns = [
    path('', home_page_view, name='home'),
    path('task/<int:pk>/', TaskDetailView.as_view(), name='task_detail'),
    path('delete/<int:task_id>/', delete_task_view, name='delete_task'),
    
    # CHECK THIS LINE CAREFULLY:
    path('complete/<int:task_id>/', complete_task_view, name='complete_task'), 
    
    path('signup/', SignUpView.as_view(), name='signup'),
]