from django.shortcuts import redirect, render
from .models import Perfume
from .forms import PerfumeForm

# Create your views here.

def homepage(request):
    return render(request,'homepage.html')


def perfume_list(request):
    perfumes = Perfume.objects.all()
    return render(request, 'perfume_list.html', {'perfumes': perfumes})

def perfume_detail(request, perfume_id):
    perfume = Perfume.objects.get(id=perfume_id)
    return render(request, 'perfume_detail.html', {'perfume': perfume})

def perfume_create(request):
    if request.method == 'POST':
        form = PerfumeForm(request.POST)
        if form.is_valid():
            perfume = form.save()
            return redirect('/perfumes')
    form = PerfumeForm()
    return render(request, 'perfume_form.html', {'form': form})


def perfume_update(request, id):
    perfume = Perfume.objects.get(id=id)
    if request.method == 'POST':
        form = PerfumeForm(request.POST, instance=perfume)
        if form.is_valid():
            perfume = form.save()
            return redirect('/perfumes')
    form = PerfumeForm(instance=perfume)
    return render(request, 'perfume_form.html', {'form': form})

def perfume_delete(request, id):
    perfume = Perfume.objects.get(id=id)
    perfume.delete()
    return redirect('/perfumes')