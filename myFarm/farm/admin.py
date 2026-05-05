from django.contrib import admin

from .models import Animal, Crop

@admin.register(Animal)
class AnimalAdmin(admin.ModelAdmin):
    list_display = ('name', 'kind', 'age', 'sound')
    search_fields = ('name', 'kind')
    
@admin.register(Crop)
class CropAdmin(admin.ModelAdmin):
    list_display = ('name', 'type', 'planted', 'ready')
    search_fields = ('name', 'type')
