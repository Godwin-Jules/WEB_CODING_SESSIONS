from django.db import models

# Create your models here.
"""
étudiant:
    * nom
    * prénoms
    * date de naissance
    * lieu de naissance
    * adresse
    * numero de table
    * mention
    * parcours
    * grade
    * département
    * notes

ORM: Object Relational Mapping
"""


class Etudiant(models.Model):
    nom = models.CharField(max_length=255)
    prenoms = models.CharField(max_length=255)
    date_of_birth = models.DateField()
    place_of_birth = models.CharField(max_length=255)
    adresse = models.CharField(max_length=500)
    parcours = models.CharField(max_length=255)
    grade = models.CharField(max_length=50)
    departement = models.CharField(max_length=255)

    def __str__(self) -> str:
        return f"{self.nom} {self.prenoms}"
