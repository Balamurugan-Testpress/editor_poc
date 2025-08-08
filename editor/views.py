from http.client import HTTPResponse
from django.shortcuts import render

# Create your views here.


def home(request):
    return render(request, "home.html")


def tiptap_editor(request):
    return render(request, "tiptap_editor.html")


def ck_editor(request):
    return render(request, "ck_editor.html")


def milkdown(request):
    return render(request, "milkdown_editor.html")


def custom_tiptap(request):
    return render(request, "custom-tip-tap.html")
