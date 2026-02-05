from django.urls import path
from . import views

urlpatterns = [
    # Employee CRUD URLs
    path("", views.employee_list, name="employee_list"),
    path("add/", views.employee_create, name="employee_add"),

    # AI feature URL
    path("suggest-role/", views.suggest_role, name="suggest_role"),

    path("<str:emp_id>/edit/", views.employee_update, name="employee_edit"),
    path("<str:emp_id>/delete/", views.employee_delete, name="employee_delete"),
    path("<str:emp_id>/", views.employee_detail, name="employee_detail"),
]