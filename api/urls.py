from django.contrib import admin
from django.urls import path, include
from .views import *

urlpatterns = [
    path("admin/", admin.site.urls),
    path("demo/", DemoView.as_view()),
    path("index/", index),
    path("book/<int:pk>/", BookDetailView.as_view(), name="book-detail"),
    path("book/", BookListView.as_view()),
    path("students/", StudentView.as_view(), name="students"),
    path("students/<int:pk>/", StudentDetailView.as_view(), name="student-detail"),
    path("upload/", UploadFile.as_view()),
]
