# Personas — HTTP Basic Authentication

Ejercicio autónomo basado en CrudCompleto.zip. Se conserva la clase Persona y su migración inicial, así como FormPersona (campos y longitudes). Se reemplazan las vistas HTML originales por una API JSON y un cliente web separado. Se usa SQLite en lugar de MySQL para evitar instalar un motor; la base se crea vacía. El cliente no tiene base de datos ni consulta modelos del servidor. No se usa Django REST Framework, requests ni paquetes de OAuth: solo Django y Python estándar. Requiere Python 3.10 o posterior con Django 5.2.

## 1. Preparación (desde la carpeta Personas_Basic)

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

En CMD usar `.venv\Scripts\activate.bat`; en Linux/macOS usar `source .venv/bin/activate`.

## 2. Terminal 1: servicio REST

```powershell
cd servicio
python manage.py migrate
python manage.py crear_usuario alumno
python manage.py runserver 127.0.0.1:8000
```

Introduce y confirma una contraseña que supere los validadores de Django. Mantén esta terminal abierta.

## 3. Terminal 2: cliente web

Desde la carpeta Personas_Basic, activa el mismo entorno virtual y ejecuta:

```powershell
.venv\Scripts\Activate.ps1
$env:API_USER = 'alumno'
$env:API_PASSWORD = 'TU_CONTRASENA'
cd cliente
python manage.py runserver 127.0.0.1:8001
```

En Linux/macOS, en lugar de las variables PowerShell usa:

```bash
export API_USER='alumno'
export API_PASSWORD='TU_CONTRASENA'
```

Abre http://127.0.0.1:8001/ en tu navegador. No abras el cliente en la red local: es una interfaz de laboratorio sin login propio. Para ejecutar no es necesario migrar el cliente. Usa datos ficticios, nunca datos personales reales.

## 4. Rutas de la API

| Método | Ruta | Operación |
|---|---|---|
| GET | /api/personas/ | Listar |
| POST | /api/personas/ | Crear |
| GET | /api/personas/11.111.111-1/ | Consultar una persona |
| PUT | /api/personas/11.111.111-1/ | Actualizar todos los campos excepto la clave |
| DELETE | /api/personas/11.111.111-1/ | Eliminar |

POST y PUT reciben JSON; por ejemplo:

```json
{"rut":"11.111.111-1","nombre":"Ana","direccion":"Calle de prueba","telefono":"123456789","correo_electronico":"ana@example.test","fecha_nacimiento":"2000-01-01"}
```

La validación conserva el formulario original (no valida dígito verificador de RUT ni formato de correo). El servidor impide duplicar el RUT y cambiarlo al actualizar. Los errores se devuelven en JSON: 400 datos inválidos, 401 credencial inválida o ausente, 403 permisos insuficientes (OAuth), 404 no existe, 409 duplicado, 415 tipo de contenido incorrecto.

## 5. Autenticación

El cliente construye Authorization: Basic BASE64(usuario:contraseña) en cada petición. El servicio decodifica y llama a django.contrib.auth.authenticate, que comprueba el usuario de la tabla auth_user. No se crea una sesión. Base64 no cifra. Prueba manual (curl.exe pedirá la contraseña):

```powershell
curl.exe -u alumno http://127.0.0.1:8000/api/personas/
```

## 6. Pruebas automatizadas

Desde servicio con el entorno activo: `python manage.py test`. Incluye CRUD, credenciales inválidas, ausencia de credenciales y validación de campos. 

## 7. Alcance y seguridad

Ejemplo local didáctico. En producción se requiere HTTPS, una clave Django segura, gestión de secretos, control de permisos por usuario/aplicación, limitación de intentos, auditoría, y autenticación/autorización de usuarios del cliente web. No exponer el cliente a terceros: actúa con las credenciales configuradas en la terminal. El cliente conserva CSRF en sus formularios; las rutas API están exentas porque reciben credenciales explícitas de servidor a servidor y no usan cookies de sesión. No usar Basic directamente como autenticación de una aplicación web en el navegador sin una evaluación adicional de CSRF. Para OAuth real utilizar una implementación mantenida y auditada, no este ejemplo educativo. No se incluyen secretos reales ni base de datos prellenada.
