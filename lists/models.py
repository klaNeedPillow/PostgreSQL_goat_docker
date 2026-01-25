from django.db import models

class List(models.Model):
    pass

class Item(models.Model):
    text = models.TextField(default='')
    priority = models.CharField(
        max_length=6, 
        choices=[('Low', 'Low'), ('Medium', 'Medium'), ('High', 'High')],
        default='Medium'
    )
    list = models.ForeignKey(List, default=None, on_delete=models.CASCADE)