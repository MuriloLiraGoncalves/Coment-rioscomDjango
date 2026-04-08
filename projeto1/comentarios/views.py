from django.shortcuts import render
from django.shortcuts import render, redirect 
from .models import Comentario

def salvar_comentario(request):

    if request.method == 'POST':
        autor = request.POST.get('autor')
        texto = request.POST.get('texto') 
        comentario = Comentario(autor=autor, texto=texto) 
        comentario.save()
        return redirect('salvar_comentario')
    
    comentarios = Comentario.objects.all().order_by('-data_criacao')
    return render(request, 'comentarios/formulario.html', {'comentarios': comentarios})
