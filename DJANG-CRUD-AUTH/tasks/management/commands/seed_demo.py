from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from django.utils import timezone
from datetime import timedelta
from tasks.models import Task

class Command(BaseCommand):
    help = 'Crea las cuentas y tareas de demostración si todavía no existen.'
    def handle(self, *args, **options):
        demo, created = User.objects.get_or_create(username='demo')
        if created:
            demo.set_password('Demo2026!')
            demo.email = 'demo@local.test'
            demo.save()
        samples = [
            ('Revisar el material de Django', 'Repasar modelos, vistas, formularios y rutas del proyecto.', True, None),
            ('Preparar la presentación', 'Organizar las diapositivas y practicar la explicación.', False, None),
            ('Entregar el informe del proyecto', 'Revisar formato, conclusiones y referencias antes de enviar.', True, None),
            ('Crear la estructura inicial', 'Configurar el entorno virtual y crear la aplicación tasks.', False, timezone.now() - timedelta(days=2)),
            ('Diseñar la base de datos', 'Definir el modelo Task y su relación con el usuario.', True, timezone.now() - timedelta(days=1)),
        ]
        for title, description, important, completed in samples:
            if not Task.objects.filter(user=demo, title=title).exists():
                Task.objects.create(user=demo, title=title, description=description, important=important, datecompleted=completed)
        admin_user, admin_created = User.objects.get_or_create(username='admin')
        if admin_created:
            admin_user.set_password('Admin2026!')
            admin_user.email = 'admin@local.test'
            admin_user.is_staff = True
            admin_user.is_superuser = True
            admin_user.save()
        elif not admin_user.is_superuser:
            admin_user.is_staff = True
            admin_user.is_superuser = True
            admin_user.save()
        self.stdout.write(self.style.SUCCESS('Datos de demostración listos.'))
