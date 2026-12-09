import base64
import json
from django.test import TestCase
from .models import Persona
from django.contrib.auth import get_user_model

DATOS = {'rut':'11.111.111-1', 'nombre':'Ana', 'direccion':'Calle de prueba',
         'telefono':'123456789', 'correo_electronico':'ana@example.test', 'fecha_nacimiento':'2000-01-01'}
URL = '/api/personas/'


def basic(usuario, clave):
    return 'Basic ' + base64.b64encode(f'{usuario}:{clave}'.encode()).decode()


class CrudTests(TestCase):
    def setUp(self):
        get_user_model().objects.create_user(username='alumno', password='prueba-segura')
        self.auth = basic('alumno', 'prueba-segura')

    def test_sin_credenciales(self):
        self.assertEqual(self.client.get(URL).status_code, 401)

    def test_credenciales_invalidas(self):
        self.assertEqual(self.client.get(URL, HTTP_AUTHORIZATION=basic('alumno', 'incorrecta')).status_code, 401)

    def test_crud(self):
        auth = {'HTTP_AUTHORIZATION': self.auth}
        self.assertEqual(self.client.get(URL, **auth).json(), [])
        self.assertEqual(self.client.post(URL, DATOS, content_type='application/json', **auth).status_code, 201)
        self.assertEqual(self.client.post(URL, DATOS, content_type='application/json', **auth).status_code, 409)
        detalle = URL + DATOS['rut'] + '/'
        self.assertEqual(self.client.get(detalle, **auth).json(), DATOS)
        nuevos = dict(DATOS, nombre='Beatriz')
        self.assertEqual(self.client.put(detalle, nuevos, content_type='application/json', **auth).status_code, 200)
        self.assertEqual(Persona.objects.get(pk=DATOS['rut']).nombre, 'Beatriz')
        self.assertEqual(self.client.delete(detalle, **auth).status_code, 200)
        self.assertEqual(self.client.get(detalle, **auth).status_code, 404)

    def test_validacion(self):
        datos = dict(DATOS, nombre='X'*16)
        self.assertEqual(self.client.post(URL, datos, content_type='application/json',
                         HTTP_AUTHORIZATION=self.auth).status_code, 400)
