from functools import wraps
from django.contrib.auth import authenticate
from django.http import JsonResponse
from .http_basic import leer_basic


def basic_requerido(vista):
    @wraps(vista)
    def wrapper(request, *args, **kwargs):
        credenciales = leer_basic(request)
        usuario = None
        if credenciales:
            usuario = authenticate(request, username=credenciales[0], password=credenciales[1])
        if usuario is None:
            return JsonResponse({'error': 'Credenciales Basic invalidas o ausentes'}, status=401,
                                headers={'WWW-Authenticate': 'Basic realm="Personas", charset="UTF-8"'})
        # No se inicia una sesion: cada peticion se autentica por separado.
        request.user = usuario
        return vista(request, *args, **kwargs)
    return wrapper
