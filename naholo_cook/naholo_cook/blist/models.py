from django.db import models

class Board(models.Model):
    bno = models.AutoField(primary_key=True)
    title = models.CharField(max_length=30)
    ingredient = models.CharField(max_length=200)
    need_ingr = models.CharField(max_length=200)
    image = models.ImageField(upload_to='recipes/', blank=True, null=True)

    content = models.TextField(blank=True, default='')
    cooking_time = models.CharField(max_length=30)

    def __str__(self):
        return f'{self.bno},{self.title},{self.cooking_time}'
