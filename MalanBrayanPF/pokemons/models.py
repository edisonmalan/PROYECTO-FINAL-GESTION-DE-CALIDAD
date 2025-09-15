from django.db import models

# Create your models here.
class Sprites(models.Model):
    front_default =  models.URLField(null=True)
    back_default = models.URLField(null=True)
    front_shiny = models.URLField(null=True)
    back_shiny = models.URLField(null=True)
    front_defaut_female = models.URLField(null=True)
    back_default_female = models.URLField(null=True)
    front_shiny_female = models.URLField(null=True)
    back_shiny_female = models.URLField(null=True)

    def __str__(self):
        
        return self.front_default or f"Sprites #{self.pk}"

class Pokemon(models.Model):
    id = models.IntegerField(null=True)
    name = models.CharField(max_length=50, primary_key=True, unique=True)
    url = models.URLField()
    height = models.IntegerField(null=True)
    weight = models.IntegerField(null=True)
    sprites = models.OneToOneField (Sprites, on_delete=models.CASCADE, null=True)

    def __str__(self):
        return self.name or f"Pokemon #{self.pk}"

class Ability(models.Model):
    name = models.CharField(max_length=50)
    url = models.URLField()
    pokemon = models.ForeignKey (Pokemon, on_delete=models.CASCADE, null=True)

    def __str__(self):
        return self.name or f"Ability #{self.pk}"


#class PokemonApiResponse(models.Model):
#    count = models.IntegerField(null=True)
#    next = models.URLField(null=True)
#    previous = models.URLField(null=True)
#    results: models.ManyToOneRel