from django.urls import path
from . import views

urlpatterns = [
    path("", views.employee_list_create),        # GET + POST
    path("<int:id>/", views.employee_detail),    # GET + PUT + DELETE
]
