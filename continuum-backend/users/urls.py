from django.urls import path
from . import views

app_name = 'users'

urlpatterns = [
    path('addAlumni/', views.add_alumni_page, name='add-alumni'),
]


