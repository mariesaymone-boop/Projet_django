import json
from django.shortcuts import render, redirect
from django.http import JsonResponse
from .models import Etablissement, Commune
from .forms import EtablissementModelForm


def home(request):
    return render(request, 'home.html')


def etablissement_list(request):
    etablissements = Etablissement.objects.all()
    return render(request, 'etablissement_list.html', {'etablissements': etablissements})


def detail_etablissement(request, id):
    etablissement = Etablissement.objects.get(id=id)
    context = {'etablissement': etablissement}
    return render(request, 'details_etablissement.html', context)


def creer_etablissement(request):
    if request.method == 'POST':
        form = EtablissementModelForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('etablissement_list')
    else:
        form = EtablissementModelForm()
    return render(request, 'creer_etablissement.html', {'form': form})


def carte(request):
    return render(request, 'carte.html')


def donnees_etablissements(request):
    etablissements = Etablissement.objects.select_related('categorie').all()
    features = []
    for etablissement in etablissements:
        features.append({
            "type": "Feature",
            "geometry": {
                "type": "Point",
                "coordinates": [etablissement.geom.x, etablissement.geom.y],
            },
            "properties": {
                "nom": etablissement.nom,
                "categorie_nom": etablissement.categorie.nom,
            },
        })
    return JsonResponse(
        {"type": "FeatureCollection", "features": features},
        json_dumps_params={"ensure_ascii": False},
    )

def donnees_communes(request):
    features = []
    for commune in Commune.objects.exclude(poly__isnull=True):
        features.append({
            "type": "Feature",
            "geometry": json.loads(commune.poly.geojson),
            "properties": {
                "nom": commune.nom,
            },
        })
    return JsonResponse(
        {"type": "FeatureCollection", "features": features},
        json_dumps_params={"ensure_ascii": False},
    )