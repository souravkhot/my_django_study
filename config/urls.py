from django.contrib import admin
from django.urls import path
from pages.views import home_page_view  # Check this import!

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', home_page_view),  # The '' means the "Home" or "Root" page
]
from pages.views import home_page_view, delete_task_view # Add the new view here

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', home_page_view),
    # This <int:task_id> tells Django to expect a number in the URL
    path('delete/<int:task_id>/', delete_task_view, name='delete_task'),
]
from pages.views import home_page_view, delete_task_view, complete_task_view # Add here

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', home_page_view),
    path('delete/<int:task_id>/', delete_task_view, name='delete_task'),
    # Add this new path
    path('complete/<int:task_id>/', complete_task_view, name='complete_task'),
]
from django.contrib import admin
from django.urls import path, include # Add 'include' here

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('pages.urls')), # We will move our pages here
    path('accounts/', include('django.contrib.auth.urls')), # The Auth Pack!
]
from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('pages.urls')), # This looks for pages/urls.py
    path('accounts/', include('django.contrib.auth.urls')),
]