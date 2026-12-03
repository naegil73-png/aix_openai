from django.db import models

class Board(models.Model):
    bno = models.AutoField(primary_key=True)
    title = models.CharField(max_length=100)
    content = models.TextField()
    file = models.FileField(upload_to='board_files')
    analysis = models.TextField()
    created_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.bno},{self.title},{self.btitle}"