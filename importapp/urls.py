from django.urls import path
from . import views


urlpatterns = [
    path('import-user-csv/', views.import_users_csv,name='import-users-csv'),
]