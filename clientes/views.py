from django.shortcuts import render, redirect, get_object_or_404
from .models import Cliente
from .forms import ClienteForm

def lista(request):
    clientes=Cliente.objects.all().order_by('-creado')
    return render(request,'clientes/lista.html',{'clientes':clientes})

def crear(request):
    form=ClienteForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect('lista')
    return render(request,'clientes/form.html',{'form':form,'accion':'Crear'})

def cargar(request, pk):
    cliente=get_object_or_404(Cliente, pk=pk)
    form=ClienteForm(instance=cliente)
    return render(request,'clientes/form.html',{'form':form,'accion':'Cargar','cliente':cliente})

def actualizar(request, pk):
    cliente=get_object_or_404(Cliente, pk=pk)
    form=ClienteForm(request.POST or None, instance=cliente)
    if form.is_valid():
        form.save()
        return redirect('lista')
    return render(request,'clientes/form.html',{'form':form,'accion':'Actualizar'})

def eliminar(request, pk):
    cliente=get_object_or_404(Cliente, pk=pk)
    if request.method=='POST':
        cliente.delete()
        return redirect('lista')
    return render(request,'clientes/eliminar.html',{'cliente':cliente})
