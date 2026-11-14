def f7(a):  # diagonales
    m = len(a[0])
    k = min(len(a), m)
    return (f"Diagonale principale : {[a[i][i] for i in range(k)]}\n"
            f"Diagonale secondaire : {[a[i][m - 1 - i] for i in range(k)]}")
def f9(a):  # somme au-dessus de la diagonale principale (j > i)
    return ("Somme au-dessus de la diagonale principale : "
            f"{sum(v for i, ligne in enumerate(a) for j, v in enumerate(ligne) if j > i)}")
    "b": ("Somme au-dessus de la diagonale principale", f9),
s