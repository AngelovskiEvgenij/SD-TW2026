from django.urls import path
from . import views

urlpatterns = [
    path("students/", views.student_list, name="student-list"),
    path("students/<int:student_id>/", views.student_detail, name="student_detail"),
    path("health/", views.health, name="health"),
]
    # TODO 4 (E2.d): adăugați ruta pentru detaliile studentului, cu student_id întreg.
    # TODO 5 (E2.d): adăugați ruta pentru verificarea stării serviciului.
