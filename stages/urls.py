from django.urls import include, path
from . import views


app_name = "stages"

urlpatterns = [
    path("", views.offre_liste, name="offre_liste"),

    path("offres/<int:pk>/", views.offre_detail, name="offre_detail"),

    path("offres/publier/<int:entreprise_id>/", views.publier_offre,
         name="publier_offre"),

    path("entreprises/", views.liste_entreprises, name="entreprise_liste"),

    path("entreprises/<int:pk>/", views.entreprise_detail,
         name="entreprise_detail"),

    path("candidater/<int:offre_id>/candidater", views.candidater_offre,
         name="candidater_offre"),

    path("candidature/<int:candidature_id>", views.modifier_statut_candidature,
         name="modifier_statut_candidature"),
    #path("accounts/", include("django.contrib.auth.urls")),   
]
