import csv

offres = {}
with open("donnees/offres.csv", encoding="utf-8") as f:
    lecteur = csv.DictReader(f)
    for ligne in lecteur:
        offres[ligne["id_offre"]] = ligne

abonnes = []
with open("donnees/abonnes.csv", encoding="utf-8") as f:
    lecteur = csv.DictReader(f)
    for ligne in lecteur:
        abonnes.append(ligne)

print("Nombre d'offres :", len(offres))
print("Nombre d'abonnes :", len(abonnes))
print(abonnes[0])
actifs = 0
resilies = 0
for a in abonnes:
    if a["statut"] == "actif":
        actifs = actifs + 1
    else:
        resilies = resilies + 1

taux_resiliation = resilies / len(abonnes) * 100
print("Actifs :", actifs)
print("Resilies :", resilies)
print("Taux de resiliation :", taux_resiliation)
revenu_mensuel = 0
for a in abonnes:
    if a["statut"] == "actif":
        offre = offres[a["id_offre"]]
        prix = int(offre["prix_mensuel_gnf"])
        revenu_mensuel = revenu_mensuel + prix

print("Revenu mensuel (GNF) :", revenu_mensuel)
print("Revenu moyen par actif (GNF) :", revenu_mensuel / actifs)
actifs_par_region = {}
for a in abonnes:
    if a["statut"] == "actif":
        region = a["region"]
        if region in actifs_par_region:
            actifs_par_region[region] = actifs_par_region[region] + 1
        else:
            actifs_par_region[region] = 1

print("Actifs par region :")
for region in actifs_par_region:
    print(region, ":", actifs_par_region[region])
print("Nombre de regions differentes :", len(actifs_par_region))
def nettoyer_region(region):
    r = region.strip().lower()
    r = r.replace("é", "e").replace("è", "e")
    r = r.replace("'", "")
    if r == "conakri":
        r = "conakry"
    if r == "":
        r = "inconnue"
    return r
def compter_volume(abonnes):
    """Compte les lignes, les abonnes distincts et les doublons."""
    lignes = len(abonnes)
    identifiants = set()
    for a in abonnes:
        identifiants.add(a["id_abonne"])
    distincts = len(identifiants)
    doublons = lignes - distincts
    return lignes, distincts, doublons
lignes, distincts, doublons = compter_volume(abonnes)
print("Nombre de lignes :", lignes)
print("Abonnes distincts :", distincts)
print("Lignes en double :", doublons)