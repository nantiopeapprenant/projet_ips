import pandas as pd

# Chaque niveau : le fichier à lire et la colonne de l'IPS
niveaux = {
    "collèges": {"fichier": "data/ips-colleges-rhone.csv", "colonne": "ips"},
    "lycées": {"fichier": "data/ips-lycees-rhone.csv", "colonne": "ips_etab"},
}

lignes = []
for niveau, infos in niveaux.items():
    table = pd.read_csv(infos["fichier"])
    ips = table[infos["colonne"]]
    ligne = {
        "niveau": niveau,
        "etablissements": len(table),
        "ips_moyen": round(ips.mean(), 1),
        "ips_median": round(ips.median(), 1),
        "ips_min": ips.min(),
        "ips_max": ips.max(),
    }
    lignes.append(ligne)

synthese = pd.DataFrame(lignes)
synthese.to_csv("synthese.csv", index=False)
print("Niveaux :", len(synthese))
print(synthese)
