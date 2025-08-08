from django.urls import path
from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("tip-tap/", views.tiptap_editor, name="tip-tap"),
    path("ckeditor", views.ck_editor, name="ckeditor"),
    path("milkdown", views.milkdown, name="milkdown"),
    path("custom-tiptap/", views.custom_tiptap, name="custom-tiptap"),
]
