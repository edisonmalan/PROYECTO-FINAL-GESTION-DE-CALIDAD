# pokemons/admin.py
from django.contrib import admin
from .models import Pokemon, Ability, Sprites

@admin.register(Sprites)
class SpritesAdmin(admin.ModelAdmin):
    list_display = ("id", "front_default", "back_default")

class AbilityInline(admin.TabularInline):
    model = Ability
    extra = 0

@admin.register(Pokemon)
class PokemonAdmin(admin.ModelAdmin):
    list_display = ("name", "id", "height", "weight", "sprites")
    search_fields = ("name",)
    inlines = [AbilityInline]

@admin.register(Ability)
class AbilityAdmin(admin.ModelAdmin):
    list_display = ("name", "pokemon")
    search_fields = ("name", "pokemon__name")
