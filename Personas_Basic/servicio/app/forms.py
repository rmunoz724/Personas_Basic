from django import forms

class FormPersona(forms.Form):
    rut = forms.CharField(max_length=13, required=True)
    nombre = forms.CharField(max_length=15, required=True)
    direccion = forms.CharField(max_length=100, required=True)
    telefono =  forms.CharField(max_length= 15, required=True)
    correo_electronico = forms.CharField(max_length=70, required=True)
    fecha_nacimiento = forms.DateField()