from django.shortcuts import render, get_object_or_404, redirect

from .models import Board

def index(request):
    return render(request, "board/index.html")

def list(request):
    board_list = Board.objects.all().order_by("-id")
    context = {"board_list":board_list}
    return render(request, "board/board_list.html", context)

def read(request, id):
    board = get_object_or_404(Board, pk=id)
    board.increamentReadCount()
    return render(request, "board/read.html", {"board":board})

def regist(request):
    if request.method == "POST":
        title = request.POST["title"]
        writer = request.POST.get("writer", "Anonymous")
        content = request.POST["content"]
        Board(title=title, writer=writer, content=content).save()
        return redirect("board:list")
    else:
        return render(request, "Board/regist.html")
    
def edit(request, id):
    board = get_object_or_404(Board, pk=id)
    if request.method == "POST":
        board.title = request.POST["title"]
        board.writer = request.POST.get("writer")
        board.content = request.POST["content"]
        board.save()
        return redirect("board:read", id=board.id)
    else:
        return render(request, "board/edit.html", {"board":board})
    
def remove(request, id):
    board = get_object_or_404(Board, pk=id)
    if request.method == "POST":
        board.delete()
        return redirect("board:list")
    else:
        return render(request, "board/remove.html", {"board":board})