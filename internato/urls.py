from django.urls import path
from . import views

urlpatterns = [
    # Quando alguém for à página principal (''), o Django vai chamar a view 'dashboard'
    path('', views.dashboard, name='dashboard'),
]