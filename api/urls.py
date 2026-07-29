from django.contrib import admin
from django.urls import path, include
from .views import DemoView, StudentDetailView, StudentView

urlpatterns = [
    path("admin/", admin.site.urls),
    path("demo/", DemoView.as_view()),
    path("students/", StudentView.as_view(), name="students"),
    path("students/<int:pk>/", StudentDetailView.as_view(), name="student-detail"),
]
