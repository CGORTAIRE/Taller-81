from django.db import models
from django.contrib.auth.models import User

class Task(models.Model):
    title = models.CharField('Título', max_length=100)
    description = models.TextField('Descripción', blank=True)
    created = models.DateTimeField('Creada', auto_now_add=True)
    datecompleted = models.DateTimeField('Completada el', null=True, blank=True)
    important = models.BooleanField('Importante', default=False)
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='tasks', verbose_name='Usuario')

    class Meta:
        ordering = ['datecompleted', '-important', '-created']
        verbose_name = 'Tarea'
        verbose_name_plural = 'Tareas'

    def __str__(self):
        return f'{self.title} — {self.user.username}'
