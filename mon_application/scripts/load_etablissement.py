


from mon_application.models import Etablissement, Categorie
from django.contrib.gis.utils import LayerMapping
from pathlib import Path


layer_mapping = {
    "nom":"DESIGNATIO",
    "categorie":{"nom":"DESCRIPTIF"},
    "geom":"POINT",
    "commune":{"nom":"CCRCA"},
}

sante_shp = Path(__file__).parent /'data'/'data'/'Sante_thies'/'sante_thies.shp'

def run():

    #Creer les categories
    categories = ['Hôpital privé' , 'Hôpital public' , 'Centre de santé' , 'Centre médico social' , 'Poste de santé']

    for category in categories:
        Categorie.objects.get_or_create(nom=category)
    #charger les donnees des etablissements 
    print('Chargement des établissements de santé...')
    LayerMapping(Etablissement, sante_shp, layer_mapping, transform=True).save(strict=False)