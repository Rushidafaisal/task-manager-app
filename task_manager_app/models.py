from django.db import models

# Create your models here.
class Task(models.Model):
    title=models.CharField(max_length=100)
    description=models.TextField(max_length=200)
    STATUS_CHOICES=[('pending','pending'),
                    ('in_progress','in_progress'),
                    ('completed','completed')]
    status=models.CharField(max_length=100,choices=STATUS_CHOICES)
    created_at=models.DateField()

    def __str__(self):
        return self.title
