from django.conf import settings
from django.db import migrations, models
import django.db.models.deletion

class Migration(migrations.Migration):
    initial = True
    dependencies = [migrations.swappable_dependency(settings.AUTH_USER_MODEL)]
    operations = [migrations.CreateModel(name='Task', fields=[
        ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
        ('title', models.CharField(max_length=100, verbose_name='Título')),
        ('description', models.TextField(blank=True, verbose_name='Descripción')),
        ('created', models.DateTimeField(auto_now_add=True, verbose_name='Creada')),
        ('datecompleted', models.DateTimeField(blank=True, null=True, verbose_name='Completada el')),
        ('important', models.BooleanField(default=False, verbose_name='Importante')),
        ('user', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='tasks', to=settings.AUTH_USER_MODEL, verbose_name='Usuario')),
    ], options={'verbose_name': 'Tarea', 'verbose_name_plural': 'Tareas', 'ordering': ['datecompleted', '-important', '-created']}),]
