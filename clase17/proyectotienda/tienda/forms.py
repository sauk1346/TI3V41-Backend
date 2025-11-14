from django import forms

class FormularioContacto(forms.Form):
    asunto = forms.CharField(max_length=50, required=True)
    email = forms.EmailField()
    mensaje = forms.CharField(widget=forms.Textarea)
    cc_ami = forms.BooleanField(required=False)
    