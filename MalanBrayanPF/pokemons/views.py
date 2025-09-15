# pokemons/views.py
from django.urls import reverse_lazy
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from .models import Pokemon
from .forms import PokemonForm

class PokemonListView(ListView):
    model = Pokemon
    template_name = "pokemons/pokemon_list.html"
    context_object_name = "pokemons"
    paginate_by = 20
    ordering = "id"  # ajusta a "-id" si prefieres descendente

class PokemonCrudListView(ListView):  # ← NUEVO
    model = Pokemon
    template_name = "pokemons/pokemon_crud.html"
    context_object_name = "pokemons"
    paginate_by = 20
    ordering = "id"

class PokemonDetailView(DetailView):
    model = Pokemon
    template_name = "pokemons/pokemon_detail.html"
    context_object_name = "pokemon"

class PokemonCreateView(CreateView):
    model = Pokemon
    form_class = PokemonForm
    template_name = "pokemons/pokemon_form.html"
    success_url = reverse_lazy("pokemons:list")

class PokemonUpdateView(UpdateView):
    model = Pokemon
    form_class = PokemonForm
    template_name = "pokemons/pokemon_form.html"
    success_url = reverse_lazy("pokemons:list")

class PokemonDeleteView(DeleteView):
    model = Pokemon
    template_name = "pokemons/pokemon_confirm_delete.html"
    success_url = reverse_lazy("pokemons:list")
