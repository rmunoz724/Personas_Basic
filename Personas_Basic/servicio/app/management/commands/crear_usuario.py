from getpass import getpass
from django.contrib.auth import get_user_model
from django.contrib.auth.password_validation import validate_password
from django.core.exceptions import ValidationError
from django.core.management.base import BaseCommand, CommandError

class Command(BaseCommand):
    help = 'Crea un usuario normal para Basic Authentication'
    def add_arguments(self, parser):
        parser.add_argument('usuario')
    def handle(self, *args, **options):
        User = get_user_model()
        nombre = options['usuario']
        if User.objects.filter(username=nombre).exists():
            raise CommandError('El usuario ya existe')
        clave = getpass('Contrasena: ')
        if clave != getpass('Repetir contrasena: '):
            raise CommandError('Las contrasenas no coinciden')
        try:
            validate_password(clave)
        except ValidationError as e:
            raise CommandError('; '.join(e.messages))
        User.objects.create_user(username=nombre, password=clave)
        self.stdout.write(self.style.SUCCESS('Usuario creado'))
