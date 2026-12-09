import base64
import json
from urllib.request import Request, build_opener, HTTPRedirectHandler
from urllib.error import HTTPError, URLError
from urllib.parse import quote, urlencode, quote_plus
from django.conf import settings


class ErrorAPI(Exception):
    pass


class SinRedirecciones(HTTPRedirectHandler):
    # Evita reenviar accidentalmente credenciales a otro servidor.
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None


def enviar(ruta, metodo='GET', autorizacion=None, datos=None, tipo=None):
    encabezados = {'Accept': 'application/json'}
    if autorizacion:
        encabezados['Authorization'] = autorizacion
    if tipo:
        encabezados['Content-Type'] = tipo
    peticion = Request(settings.API_URL + ruta, data=datos, headers=encabezados, method=metodo)
    try:
        with build_opener(SinRedirecciones()).open(peticion, timeout=5) as respuesta:
            return json.loads(respuesta.read())
    except HTTPError as e:
        try:
            detalle = json.loads(e.read())
            mensaje = detalle.get('error', 'Error HTTP')
        except (ValueError, AttributeError):
            mensaje = 'Respuesta no valida del servicio'
        raise ErrorAPI(f'HTTP {e.code}: {mensaje}') from e
    except (URLError, TimeoutError, ValueError) as e:
        raise ErrorAPI('No se pudo comunicar con el servicio REST') from e


def basic(usuario, clave):
    if not usuario or not clave:
        raise ErrorAPI('Configura las credenciales del cliente en la terminal')
    valor = base64.b64encode(f'{usuario}:{clave}'.encode('utf-8')).decode('ascii')
    return 'Basic ' + valor



def autorizacion():
    # Basic: usuario y contrasena en cada peticion al servicio.
    return basic(settings.API_USER, settings.API_PASSWORD)



def consultar(metodo='GET', rut=None, datos=None):
    ruta = '/api/personas/'
    if rut is not None:
        ruta += quote(rut, safe='') + '/'
    cuerpo = json.dumps(datos).encode('utf-8') if datos is not None else None
    return enviar(ruta, metodo, autorizacion(), cuerpo,
                  'application/json' if cuerpo is not None else None)
