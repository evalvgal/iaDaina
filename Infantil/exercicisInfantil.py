import random
from esquemaiaDaina import EDUCATIONAL_RULES
from Infantil.Dibuix.grafics_dibuix import DibuixAppGrafica
from Infantil.Lectoescriptura.nombreslletres import JocLectoEscriptura

def generar(tipus_actual):
    if tipus_actual == "dibuix_animat":
        # Crida i executa l'entorn interactiu de dibuix animat
        app_dibuix = DibuixAppGrafica()
        tornar_a_menu = app_dibuix.executar()
        if tornar_a_menu:
            return None
        return {
            "enunciat": "Dibuix Màgic i Animant",
            "detall": "Has creat un dibuix fantàstic!",
            "resposta_correcta": "creat",
            "passos": ["1. Dibuixa el que vulguis.", "2. Prem 'Animar dibuix' per veure'l cobrar vida."],
            "tipus": tipus_actual
        }

    if tipus_actual == "lectoescriptura":
        # Crida i executa l'entorn interactiu de lectoescriptura (nombres i lletres)
        app_lectoescriptura = JocLectoEscriptura()
        tornar_a_menu = app_lectoescriptura.executar()
        if tornar_a_menu:
            return None
        return {
            "enunciat": "Lectoescriptura: Nombres i Lletres",
            "detall": "Has practicat l'escriptura resseguint nombres i lletres!",
            "resposta_correcta": "practicat",
            "passos": [
                "1. Tria si vols practicar nombres o lletres.",
                "2. Mira com s'escriu l'element animat a la pissarra.",
                "3. Ressegueix-lo amb el dit per completar-lo."
            ],
            "tipus": tipus_actual
        }

    # Resta de lògica per a comptar objectes o formes
    num = random.randint(1, 5)
    obj = random.choice(EDUCATIONAL_RULES["infantil"]["banc_objectes"])
    passos = [
        f"1. Observa atentament la imatge o el grup de {obj}.",
        "2. Assenyala amb el dit cada element un per un.",
        f"3. Comptatge final: hi ha exactament {num} elements."
    ]
    return {
        "enunciat": "Compta quants elements hi ha:",
        "detall": f"Objectiu: {num} {obj}",
        "resposta_correcta": str(num),
        "passos": passos,
        "tipus": tipus_actual
    }