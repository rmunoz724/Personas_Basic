from django.shortcuts import render, redirect
from django.views.decorators.http import require_http_methods, require_POST
from .forms import FormPersona
from .servicio import consultar, ErrorAPI


@require_http_methods(['GET'])
def listar(request):
    try:
        return render(request, 'listar.html', {'personas': consultar()})
    except ErrorAPI as e:
        return render(request, 'listar.html', {'error': str(e)})


@require_http_methods(['GET', 'POST'])
def crear(request):
    form = FormPersona(request.POST if request.method == 'POST' else None)
    error = ''
    if request.method == 'POST' and form.is_valid():
        try:
            datos = dict(form.cleaned_data)
            datos['fecha_nacimiento'] = datos['fecha_nacimiento'].isoformat()
            consultar('POST', datos=datos)
            return redirect('listar')
        except ErrorAPI as e:
            error = str(e)
    return render(request, 'formulario.html', {'form': form, 'titulo': 'Ingresar persona', 'error': error})


@require_http_methods(['GET', 'POST'])
def editar(request, rut):
    try:
        original = consultar(rut=rut)
    except ErrorAPI as e:
        return render(request, 'listar.html', {'error': str(e)})
    form = FormPersona(request.POST if request.method == 'POST' else None, initial=original)
    form.fields['rut'].disabled = True
    error = ''
    if request.method == 'POST' and form.is_valid():
        try:
            datos = dict(form.cleaned_data)
            datos['fecha_nacimiento'] = datos['fecha_nacimiento'].isoformat()
            consultar('PUT', rut, datos)
            return redirect('listar')
        except ErrorAPI as e:
            error = str(e)
    return render(request, 'formulario.html', {'form': form, 'titulo': 'Actualizar persona', 'error': error})


@require_POST
def eliminar(request, rut):
    try:
        consultar('DELETE', rut)
        return redirect('listar')
    except ErrorAPI as e:
        return render(request, 'listar.html', {'error': str(e)})
