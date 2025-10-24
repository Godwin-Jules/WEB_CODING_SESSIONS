from django.contrib import admin
from .models import Commentaire, Etudiant, Matiere, Profil, User


class EtudiantAdmin(admin.ModelAdmin):
    list_display = ['nom', 'prenoms', 'parcours', 'grade', 'departement']
    list_filter = ['nom', 'parcours', 'departement']


class UserAdmin(admin.ModelAdmin):
    list_display = ['username', 'is_active', 'created_at', 'updated_at']
    list_filter = ['username', 'created_at']


class MatiereAdmin(admin.ModelAdmin):
    list_display = ['nom', 'created_at', 'updated_at']
    list_filter = ['nom']


class CommentaireAdmin(admin.ModelAdmin):
    list_display = ['matiere', 'content', 'created_at']


class ProfilAdmin(admin.ModelAdmin):
    list_display = ['nom', 'prenoms', 'created_at', 'updated_at']


admin.site.register(Etudiant, EtudiantAdmin)
admin.site.register(User, UserAdmin)
admin.site.register(Matiere, MatiereAdmin)
admin.site.register(Commentaire, CommentaireAdmin)
admin.site.register(Profil, ProfilAdmin)
