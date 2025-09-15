# pokemons/urls.py
from django.urls import path
from .views import (
    PokemonListView, PokemonDetailView,
    PokemonCreateView, PokemonUpdateView, PokemonDeleteView,
    PokemonCrudListView,   # ← NUEVO
)

app_name = "pokemons"

urlpatterns = [
    path("", PokemonListView.as_view(), name="list"),
    path("crud/", PokemonCrudListView.as_view(), name="crud"),  # ← NUEVO
    path("crear/", PokemonCreateView.as_view(), name="create"),
    path("<str:pk>/editar/", PokemonUpdateView.as_view(), name="update"),
    path("<str:pk>/eliminar/", PokemonDeleteView.as_view(), name="delete"),
    path("<str:pk>/", PokemonDetailView.as_view(), name="detail"),
]
