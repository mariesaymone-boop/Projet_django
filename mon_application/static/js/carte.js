const legend = L.control({ position: 'bottomright' });

legend.onAdd = function (map) {

    const div = L.DomUtil.create('div', 'info legend');

    const couleurs = {
        "Hôpital": "#e92525",
        "Centre de santé": "#247bcc",
        "Poste de santé": "#1cdd46",
        "Centre médico social": "#9E9E9E"
    };

    div.innerHTML = "<h4>Établissements sanitaires</h4>";

    for (const categorie in couleurs) {

        div.innerHTML += `
            <div style={background:"white"}>
                <span style="
                    display:inline-block;
                    width:12px;
                    height:12px;
                    border-radius:50%;
                    background:${couleurs[categorie]};
                    margin-right:8px;
                "></span>
                ${categorie}
            </div>
        `;
    }

    return div;
};


////////////////////////////////////////////////////
// Helper functions
const getColorByType = (type) => {
    const colors = {
        'Hôpital privé': '#e92525',
        'Hôpital public': '#e92525',
        'Centre de santé': '#247bcc',
        'Poste de santé': '#1cdd46',
        'Centre médico social': '#9E9E9E'
    };
    return colors[type] || '#2b4d63';
};

const styleFunction = (feature) => {
    return {
        fillColor: getColorByType(feature.properties.categorie_nom),
        weight: 2,
        opacity: 1,
        color: 'black',
        dashArray: '3',
        fillOpacity: 0.9
    };
};


const styleCommune = {
    fillColor: '#f4d58d',
    fillOpacity: 0.3,
    color: '#555',
    weight: 2
};

window.addEventListener('map:init', function (e) {
    const map = e.detail.map;
    const lc = map.layerscontrol;

    // 1. Couche des communes (polygones)
    fetch('/mon_application/donnees_communes/')
        .then(response => {
            if (!response.ok) throw new Error("Erreur HTTP communes");
            return response.json();
        })
        .then(data => {
            const communes = L.geoJSON(data, {
                style: styleCommune,
                onEachFeature: function (feature, layer) {
                    layer.bindPopup(`<b>Commune : ${feature.properties.nom}</b>`);
                    layer.on({
                        mouseover: (ev) => ev.target.setStyle({ fillOpacity: 0.6 }),
                        mouseout: (ev) => communes.resetStyle(ev.target)
                    });
                }
            });
            communes.addTo(map);
            communes.bringToBack();
            lc.addOverlay(communes, 'Communes');
        })
        .catch(err => console.error(err));

    // 2. Couche des établissements (points)
    fetch('/mon_application/donnees_etablissements/')
        .then(response => {
            if (!response.ok) throw new Error("Erreur HTTP établissements");
            return response.json();
        })
        .then(data => {
            const etablissements = L.geoJSON(data, {
                pointToLayer(feature, latlng) {
                    return L.circleMarker(latlng, styleFunction(feature));
                },
                onEachFeature: function (feature, layer) {
                    layer.bindPopup(`<b>${feature.properties.nom}</b>`);
                }
            });
            etablissements.addTo(map);
            lc.addOverlay(etablissements, 'Établissements');
            map.fitBounds(etablissements.getBounds());
            legend.addTo(map);
        })
        .catch(err => console.error(err));
});