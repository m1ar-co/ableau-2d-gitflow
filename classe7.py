"""TP Git (GitFlow) : tableau à deux dimensions, variante 10."""
import random

etat = {"lignes": 0, "colonnes": 0, "tableau": None}


def saisir(message, minimum=None):
    """Demande un entier (>= minimum) jusqu'à ce que la saisie soit valide."""
    while True:
        try:
            valeur = int(input(message))
            if minimum is None or valeur >= minimum:
                return valeur
        except ValueError:
            pass
        print("Erreur : saisie invalide.")


def afficher(a):
    largeur = max(len(str(v)) for ligne in a for v in ligne)
    return "\n".join(" ".join(str(v).rjust(largeur) for v in ligne) for ligne in a)


def menu(titre, options, retour=False):
    """Affiche un menu {touche: texte} et renvoie la touche saisie."""
    print(f"\n--- {titre} ---")
    for touche, texte in options.items():
        print(f"{touche}. {texte}")
    if retour:
        print("0. Retour")
    return input("Votre choix : ").strip().lower()


def f7(a):  # diagonales
    m = len(a[0])
    k = min(len(a), m)
    return (f"Diagonale principale : {[a[i][i] for i in range(k)]}\n"
            f"Diagonale secondaire : {[a[i][m - 1 - i] for i in range(k)]}")


def f9(a):  # somme au-dessus de la diagonale principale (j > i)
    return ("Somme au-dessus de la diagonale principale : "
            f"{sum(v for i, ligne in enumerate(a) for j, v in enumerate(ligne) if j > i)}")


def f26(a):  # minimum des maximums des lignes
    maxs = [max(ligne) for ligne in a]
    v = min(maxs)
    i = maxs.index(v)
    return (f"Maximums des lignes : {maxs}\n"
            f"Minimum : {v} (ligne {i + 1}, colonne {a[i].index(v) + 1})")


def f29(a):  # remplacer les éléments < somme de la 1re ligne (calculée avant)
    s = sum(a[0])
    for ligne in a:
        ligne[:] = [max(v, s) for v in ligne]
    return f"Somme de la première ligne : {s}\nTableau modifié :\n{afficher(a)}"


def f31(a):  # positifs des lignes sans zéro
    return ("Somme des positifs des lignes sans zéro : "
            f"{sum(v for ligne in a if 0 not in ligne for v in ligne if v > 0)}")


FONCTIONS = {
    "a": ("Diagonales principale et secondaire", f7),
    "b": ("Somme au-dessus de la diagonale principale", f9),
    "c": ("Minimum des maximums des lignes (et sa position)", f26),
    "d": ("Remplacer les éléments < somme de la 1re ligne par cette somme", f29),
    "e": ("Somme des positifs des lignes sans zéro", f31),
}


def creer():
    n, m = etat["lignes"], etat["colonnes"]
    if not n:
        print("Définissez d'abord la taille (option 1).")
        return
    k = menu("Création", {"1": "Manuellement",
                          "2": "Automatiquement (0 à 100)"}, True)
    if k in ("1", "2"):
        etat["tableau"] = [[saisir(f"Élément [{i}][{j}] : ") if k == "1"
                            else random.randint(0, 100) for j in range(m)]
                           for i in range(n)]
        print("Tableau créé.")
    elif k != "0":
        print("Erreur : choix invalide.")


def executer():
    while True:
        c = menu("Fonctions", {k: nom for k, (nom, _) in FONCTIONS.items()}, True)
        if c == "0":
            return
        print(FONCTIONS[c][1](etat["tableau"])
              if c in FONCTIONS else "Erreur : choix invalide.")


def main():
    while True:
        c = menu("MENU PRINCIPAL", {"1": "Taille du tableau", "2": "Création du tableau",
                                    "3": "Affichage du tableau",
                                    "4": "Exécution des fonctions", "5": "Quitter"})
        t = etat["tableau"]
        if c == "1":
            etat["colonnes"] = saisir("Largeur (colonnes) : ", 1)
            etat["lignes"] = saisir("Hauteur (lignes) : ", 1)
            etat["tableau"] = None
        elif c == "2":
            creer()
        elif c == "3":
            print(afficher(t) if t else "Le tableau n'a pas encore été créé (option 2).")
        elif c == "4":
            if t:
                executer()
            else:
                print("Créez d'abord le tableau (option 2).")
        elif c == "5":
            print("Au revoir !")
            return
        else:
            print("Erreur : choisissez une option de 1 à 5.")


if __name__ == "__main__":
    main()
