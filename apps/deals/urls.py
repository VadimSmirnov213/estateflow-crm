from django.urls import path
from apps.deals import views

app_name = "deals"

urlpatterns = [
    path("", views.DealListView.as_view(), name="list"),
    path("create/", views.DealCreateView.as_view(), name="create"),
    path("<int:pk>/", views.DealDetailView.as_view(), name="detail"),
    path("<int:pk>/edit/", views.DealUpdateView.as_view(), name="edit"),
    path("<int:pk>/delete/", views.DealDeleteView.as_view(), name="delete"),
]
