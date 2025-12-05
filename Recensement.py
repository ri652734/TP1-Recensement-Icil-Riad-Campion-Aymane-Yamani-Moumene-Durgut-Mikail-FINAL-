import csv
import matplotlib.pyplot as plt

communes = ["Appoigny", "Auxerre", "Monéteau", "Perrigny", "Saint-Georges-sur-Baulche"]

fichiers = {
    "2008": "donnees_2008.csv",
    "2016": "donnees_2016.csv",
    "2021": "donnees_2021.csv",
    "2023": "donnees_2023.csv"
}

annees = []
pop_totale = []

for annee, fichier in fichiers.items():
    total = 0

    if annee in ["2008", "2016"]:
        delimiter = ","
        col_commune = "Nom de la commune"
        col_population = "Population totale"
    elif annee == "2023":
        delimiter = ";"
        col_commune = "Commune"
        col_population = "PTOT"
    elif annee == "2021":
        #2021 possède que des COM sans nom donc on lignore ici
        print(f"Le fichier {fichier} ({annee}) n'a pas de nom de commune'.")
        continue

    with open(fichier, newline='', encoding="utf-8") as f:
        lecteur = csv.DictReader(f, delimiter=delimiter)

        for ligne in lecteur:
            try:
                #.strip() pour les espaces dans les noms de commune
                if ligne[col_commune].strip() in communes:
                    #conversion en entier
                    total += int(ligne[col_population])
            except KeyError as e:
                print(f"Erreur de colonne {e} pour le fichier {fichier}. Vérifiez les noms de colonnes.")
                continue
            except ValueError:
                continue

    annees.append(annee)
    pop_totale.append(total)

#courbe
plt.figure(figsize=(10, 6))
plt.plot(annees, pop_totale, marker="o", color="pink")
plt.title("Évolution de la population des communes immédiates d'Auxerre (2021 non inclus)")
plt.xlabel("Année")
pli.color(yellow)
plt.ylabel("Population totale")
plt.grid(True)
plt.show()