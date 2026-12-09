import base64
import binascii


def leer_basic(request):
    """Extrae las dos credenciales del encabezado HTTP Basic."""
    esquema, _, valor = request.headers.get('Authorization', '').partition(' ')
    if esquema.lower() != 'basic' or not valor:
        return None
    try:
        texto = base64.b64decode(valor, validate=True).decode('utf-8')
        usuario, separador, clave = texto.partition(':')
        if separador and usuario and clave:
            return usuario, clave
    except (ValueError, UnicodeError, binascii.Error):
        pass
    return None
