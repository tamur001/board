from django.db import models
from django.utils import timezone

class Board(models.Model):
    title = models.CharField("게시판", max_length=50)
    writer = models.CharField("글쓴이", max_length=30)
    content = models.TextField("내용")
    regdate = models.DateTimeField("발행일", auto_now_add=True)
    reg_date = models.DateField("발행날", default=timezone.now)
    editdate = models.DateTimeField("수정일", auto_now=True)
    readcount = models.IntegerField("조회수", default=0)
    

    class Meta:
        verbose_name = "게시판"
        verbose_name_plural = "게시판"

    def __str__(self):
        return "%s, %s(%d)" % (self.title, self.writer, self.readcount)
    
    def increamentReadCount(self):
        self.readcount += 1
        self.save()

