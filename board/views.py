from django.shortcuts import render, get_object_or_404, redirect

from .models import Board

def index(request):
    return render(request, "board/index.html")

def list(request):
    return render(request, "board/list.html")
