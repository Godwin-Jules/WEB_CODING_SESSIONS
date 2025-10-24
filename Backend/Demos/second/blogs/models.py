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


class Departement(models.Model):
    nom = models.CharField(max_length=150)
    description = models.CharField(max_length=1000)
    region = models.CharField(max_length=4)


"""
PRINCIPALEMENT TROIS RELATIONS:
* RELATION UN A UN (1 <-> 1)
    User (1) <-> (1) Profil
* RELATION UN A PLUSIEURS (1 <-> n) (n <-> 1)
    Commentaire (1) <-> (n) Matiere
* RELATION PLUSIEURS A PLUSIEURS (n <-> n)
    Matiere (n) <-> (n) Profil
"""


class User(models.Model):
    username = models.CharField(max_length=16)
    password = models.CharField(max_length=16)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self) -> str:
        return self.username


class Matiere(models.Model):
    nom = models.CharField(max_length=255)
    description = models.CharField(max_length=500)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self) -> str:
        return self.nom


class Profil(models.Model):
    nom = models.CharField(max_length=255)
    prenoms = models.CharField(max_length=255)
    date_of_birth = models.DateField()
    place_of_birth = models.CharField(max_length=255)
    adresse = models.CharField(max_length=500)
    user_profil = models.OneToOneField(User, on_delete=models.CASCADE)
    matieres = models.ManyToManyField(Matiere, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self) -> str:
        return f"{self.nom} {self.prenoms}"


class Commentaire(models.Model):
    content = models.TextField()
    matiere = models.ForeignKey(Matiere, on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.content