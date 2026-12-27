import csv
CHEMIN_OFFRES = "donnees/offres.csv"
CHEMIN_ABONNES = "donnees/abonnes.csv"
CHEMIN_RAPPORT = "rapport_etape1.txt"

offres = {}
with open(CHEMIN_OFFRES, encoding="utf-8") as f:
    lecteur = csv.DictReader(f)
    for ligne in lecteur:
        offres[ligne["id_offre"]] = ligne

abonnes = []
with open(CHEMIN_ABONNES, encoding="utf-8") as f:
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
    """Nettoie un libelle de region : minuscules, sans accents, sans espaces en trop."""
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
lignes, identifiants, doublons = compter_volume(abonnes)
print("Nombre de lignes :", lignes)
print("Abonnes distincts :", identifiants)
print("Lignes en double :", doublons)
def compter_statuts(abonnes):
    """Compte les abonnes actifs, resilies."""
    actifs = 0
    resilies = 0
    for a in abonnes:
        if a["statut"] == "actif":
            actifs = actifs + 1
        elif a["statut"] == "résilié":
            resilies = resilies + 1
    return actifs, resilies
vus = set()
distincts = []
for a in abonnes:
    if a["id_abonne"] not in vus:
        vus.add(a["id_abonne"])
        distincts.append(a)
actifs, resilies = compter_statuts(distincts)
print("Actifs :", actifs, "-", actifs / identifiants * 100, "%")
print("Resilies :", resilies, "-", resilies / identifiants * 100, "%")
print("Taux de resiliation :", resilies / identifiants * 100, "%")
statuts_vus = set()
for a in abonnes:
    statuts_vus.add(a["statut"])
print("STATUTS VUS :", statuts_vus)
# Question 3 : les offres


infos_offres = {}
for o in offres.values():
    infos_offres[o["id_offre"]] = o
def analyser_offres(distincts, infos_offres):
            """Compte les abonnes et les resilies par offre et par type, avec les taux."""

            total_par_offre = {}
            resilies_par_offre = {}
            for a in distincts:
                offre = a["id_offre"]
                if offre not in total_par_offre:
                    total_par_offre[offre] = 0
                    resilies_par_offre[offre] = 0
                total_par_offre[offre] = total_par_offre[offre] + 1
                if a["statut"] == "résilié":
                    resilies_par_offre[offre] = resilies_par_offre[offre] + 1

            for offre in total_par_offre:
                nom = infos_offres[offre]["nom_offre"]
                total = total_par_offre[offre]
                res = resilies_par_offre[offre]
                taux = res / total * 100
                print(offre, nom, ":", total, "abonnés, taux de résiliation", round(taux, 2), "%")
    # Prépayé contre forfait
total_par_type = {}
resilies_par_type = {}
for a in distincts:
    type_offre = infos_offres[a["id_offre"]]["type_offre"]
    if type_offre not in total_par_type:
        total_par_type[type_offre] = 0
        resilies_par_type[type_offre] = 0
    total_par_type[type_offre] = total_par_type[type_offre] + 1
    if a["statut"] == "résilié":
        resilies_par_type[type_offre] = resilies_par_type[type_offre] + 1

for type_offre in total_par_type:
    total = total_par_type[type_offre]
    res = resilies_par_type[type_offre]
    taux = res / total * 100
    print(type_offre, ":", total, "abonnés, taux de résiliation", round(taux, 2), "%")
analyser_offres(distincts, infos_offres)
def analyser_regions(distincts):
    """Affiche les regions telles qu'ecrites, puis nettoyees, et compte les vides."""
    # Question 4 : les régions telles qu'écrites
par_region = {}
for a in distincts:
    region = a["region"]
    if region in par_region:
        par_region[region] = par_region[region] + 1
    else:
        par_region[region] = 1

for region in par_region:
    print(repr(region), ":", par_region[region])
analyser_regions(distincts)
def analyser_ages(distincts):
        """Compte les ages manquants et aberrants et calcule l'age moyen."""
       # Question 5 : l'âge
        ages_manquants = 0
        ages_aberrants = 0
        somme_ages = 0
        nb_ages_valides = 0
        for a in distincts:
            if a["age"] == "":
                ages_manquants = ages_manquants + 1
            else:
                age = float(a["age"])
                if age < 10 or age > 100:
                    ages_aberrants = ages_aberrants + 1
                else:
                    somme_ages = somme_ages + age
                    nb_ages_valides = nb_ages_valides + 1
        print("Âges manquants :", ages_manquants)
        print("Âges aberrants :", ages_aberrants)
        print("Âge moyen :", round(somme_ages / nb_ages_valides, 2))
analyser_ages(distincts)
def analyser_revenu(distincts, infos_offres):
    """Calcule le revenu mensuel des abonnes actifs et le prix moyen."""
# Question 6 : revenu d'abonnement
    somme_prix = 0
    nb_actifs = 0
    for a in distincts:
            if a["statut"] == "actif":
                prix = float(infos_offres[a["id_offre"]]["prix_mensuel_gnf"])
                somme_prix = somme_prix + prix
                nb_actifs = nb_actifs + 1
    print("Actifs :", nb_actifs)
    print("Prix mensuel moyen des actifs :", round(somme_prix / nb_actifs, 2), "GNF")
analyser_revenu(distincts, infos_offres)

