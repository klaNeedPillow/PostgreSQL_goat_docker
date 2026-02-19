from django.db import models

class List(models.Model):
    pass

class Item(models.Model):
    text = models.TextField(default='')
    # เพิ่ม blank=True เพื่อให้ Django form ยอมรับค่าว่างใน priority ได้
    priority = models.TextField(default='', blank=True) 
    list = models.ForeignKey(List, default=None, on_delete=models.CASCADE)

    class Meta:
        ordering = ('id',) # ช่วยให้ลำดับเทสไม่เพี้ยน