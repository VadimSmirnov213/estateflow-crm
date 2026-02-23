from django.urls import path
from apps.properties import views

app_name = "properties"

urlpatterns = [
    path("", views.PropertyListView.as_view(), name="list"),
    path("create/", views.PropertyCreateView.as_view(), name="create"),
    path("<int:pk>/", views.PropertyDetailView.as_view(), name="detail"),
    path("<int:pk>/edit/", views.PropertyUpdateView.as_view(), name="edit"),
    path("<int:pk>/delete/", views.PropertyDeleteView.as_view(), name="delete"),
]
