from django.urls import path
from . import views

app_name = 'contacts'

urlpatterns = [
    path('', views.contact_list, name='list'),
    path('add/', views.add_contact, name='add'),
    path('delete/<int:contact_id>/', views.delete_contact, name='delete'),
    path('import/', views.import_contacts, name='import'),
]
