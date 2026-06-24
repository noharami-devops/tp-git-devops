def saluer(nom):
    return f"Bonjour, {nom} !"

def additionner(a, b):
    return a + b

if __name__ == "__main__":
    print(saluer("DevOps"))
def multiplier(a, b):
    return a * b
<<<<<<< HEAD
<<<<<<< HEAD

=======
>>>>>>> feature/logging

import datetime

def log(message):
    ts = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    print(f"[{ts}] {message}")
<<<<<<< HEAD
=======
def diviser(a, b):
    if b == 0:
        raise ValueError("Division par zéro impossible")
    return a / b
>>>>>>> feature/division

def diviser(a, b):
    if b == 0:
        raise ValueError("Division par zéro impossible")
    return a / b
=======
>>>>>>> feature/logging

def moyenne(liste):
    if not liste:
        raise ValueError("Liste vide")
    return sum(liste) / len(liste)

def mediane(liste):
    s = sorted(liste)
    n = len(s)
    return s[n//2] if n % 2 else (s[n//2-1] + s[n//2]) / 2
