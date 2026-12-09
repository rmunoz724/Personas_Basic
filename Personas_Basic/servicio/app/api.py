import json
from django.db import IntegrityError, transaction
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from .models import Persona
from .forms import FormPersona
from .autenticacion import basic_requerido

CAMPOS = ('rut', 'nombre', 'direccion', 'telefono', 'correo_electronico', 'fecha_nacimiento')


def error(mensaje, status):
    return JsonResponse({'error': mensaje}, status=status)


def no_permitido(metodos):
    respuesta = error('Metodo no permitido', 405)
    respuesta['Allow'] = metodos
    return respuesta


def leer_formulario(request):
    if request.content_type != 'application/json':
        return None, error('Se requiere application/json', 415)
    try:
        datos = json.loads(request.body)
    except (ValueError, UnicodeError):
        return None, error('JSON invalido', 400)
    if not isinstance(datos, dict) or any(not isinstance(v, str) for v in datos.values()):
        return None, error('Se requiere un objeto JSON con valores de texto', 400)
    form = FormPersona(datos)
    if not form.is_valid():
        return None, JsonResponse({'error': 'Datos invalidos', 'campos': form.errors.get_json_data()}, status=400)
    if '/' in form.cleaned_data['rut']:
        return None, error('El RUT no puede contener /', 400)
    return form.cleaned_data, None


# Solo credenciales HTTP, nunca cookies de sesion. Cliente servidor a servidor.
@csrf_exempt
@basic_requerido
def personas(request):
    if request.method == 'GET':
        datos = list(Persona.objects.order_by('rut').values(*CAMPOS))
        return JsonResponse(datos, safe=False)
    if request.method == 'POST':
        datos, fallo = leer_formulario(request)
        if fallo is not None:
            return fallo
        try:
            with transaction.atomic():
                Persona.objects.create(**datos)
        except IntegrityError:
            return error('El RUT ya existe', 409)
        return JsonResponse(datos, status=201)
    return no_permitido('GET, POST')


@csrf_exempt
@basic_requerido
def persona(request, rut):
    if request.method not in ('GET', 'PUT', 'DELETE'):
        return no_permitido('GET, PUT, DELETE')
    registro = Persona.objects.filter(pk=rut).first()
    if registro is None:
        return error('Persona no encontrada', 404)
    if request.method == 'GET':
        return JsonResponse({campo: getattr(registro, campo) for campo in CAMPOS})
    if request.method == 'PUT':
        datos, fallo = leer_formulario(request)
        if fallo is not None:
            return fallo
        if datos['rut'] != rut:
            return error('No se puede modificar el RUT', 400)
        for campo in CAMPOS[1:]:
            setattr(registro, campo, datos[campo])
        registro.save(force_update=True)
        return JsonResponse(datos)
    # DELETE: no se utiliza una peticion GET para eliminar registros.
    registro.delete()
    return JsonResponse({'mensaje': 'Persona eliminada'})
