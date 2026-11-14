def f7(a):  # diagonales
    m = len(a[0])
    k = min(len(a), m)
    return (f"Diagonale principale : {[a[i][i] for i in range(k)]}\n"
            f"Diagonale secondaire : {[a[i][m - 1 - i] for i in range(k)]}")
def f9(a):  # somme au-dessus de la diagonale principale (j > i)
    return ("Somme au-dessus de la diagonale principale : "
            f"{sum(v for i, ligne in enumerate(a) for j, v in enumerate(ligne) if j > i)}")
    "b": ("Somme au-dessus de la diagonale principale", f9),
def f26(a):  # minimum des maximums des lignes
    maxs = [max(ligne) for ligne in a]
    v = min(maxs)
    i = maxs.index(v)
    return (f"Maximums des lignes : {maxs}\n"
            f"Minimum : {v} (ligne {i + 1}, colonne {a[i].index(v) + 1})")
     "a": ("  minimumn des maximums des lignes")
def f29(a):  # remplacer les éléments < somme de la 1re ligne (calculee avant)
    s = sum(a[0])
    for ligne in a:
        ligne[:] = [max(v, s) for v in ligne]
    return f"Somme de la première ligne : {s}\nTableau modifié :\n{afficher(a)}"
"a":( remplacer les elements inferieurs de la somme de la 1re ligne ( calculee avant)

def f31(a):  # positifs des lignes sans zéro
    return ("Somme des positifs des lignes sans zéro : "
            f"{sum(v for ligne in a if 0 not in ligne for v in ligne if v > 0)}")
"a":("positifs des lignes sans zero")
