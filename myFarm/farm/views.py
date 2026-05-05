from django.shortcuts import render, get_object_or_404

from .models import Animal, Crop

def home(request):
    animals = Animal.objects.all()
    crops = Crop.objects.all()
    return render(request, 'farm/home.html', {
        'animals': animals, 
        'crops': crops
    })
    
def animal_detail(request, pk):
    animal = get_object_or_404(Animal, pk=pk)
    return render(request, 'farm/animal_detail.html', {
        'animal': animal
    })
