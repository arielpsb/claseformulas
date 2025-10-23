from django.shortcuts import render
from .models import Persona
from .forms import PersonaForm
def home(request):
    context = {}
    form = PersonaForm()
    if request.method == "POST":
        form = PersonaForm(request.POST)
        if form.is_valid():
            form.save
    
    context['form'] = form
    return render(request,"main.html",context)

