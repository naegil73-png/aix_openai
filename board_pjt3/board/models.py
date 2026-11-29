from django.db import models

class Board(models.Model):
    bno = models.AutoField(primary_key=True)
    nickname = models.CharField(max_length=30)
    btitle = models.CharField(max_length=100)
    bcontent = models.TextField()
    bgroup = models.IntegerField(default=0)
    bstep = models.IntegerField(default=0)
    bindent = models.IntegerField(default=0)
    bhit = models.IntegerField(default=0)
    bdate = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.bno},{self.nickname},{self.btitle},{self.bcontent}"