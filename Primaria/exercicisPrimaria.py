import random
from fractions import Fraction
from Primaria.Matematiques.ConcepteUDC.grafics_concepteUDC2 import ConcepteUDC2AppGrafica
from Primaria.Llengua.Accentuacio.Diacritica.grafics_diacritics import DiacriticsAppGrafica
from Primaria.Llengua.Accentuacio.Paraules.grafics_accentuacio import AccentuacioAppGrafica
from Primaria.Llengua.DiftongsHiats.diftongshiat import JocDiftongsHiat
from Primaria.Llengua.DUC.grafics_DUC import DUCAppGrafica
from Primaria.Matematiques.Descomposicio.descomposicio import ControladorDescomposicio
from Primaria.Matematiques.mcmMcd.mcmMcd import ControladorMcmMcd
from Primaria.Matematiques.Operacions.Fraccions.Divisions.divisioFraccio import ControladorDivisioFraccio
from Primaria.Matematiques.Operacions.Fraccions.Multiplicacions.multiplicaFraccio import ControladorMultiplicaFraccio

def generar(tipus_actual):
    if tipus_actual == "concepte_udc":
        # Crida i executa l'entorn interactiu de Concepte UDC (Unitats, Desenes i Centenes)
        app_concepte_udc = ConcepteUDC2AppGrafica()
        tornar_a_menu = app_concepte_udc.executar()
        if tornar_a_menu:
            return None
        return {
            "enunciat": "Concepte d'Unitats, Desenes i Centenes",
            "detall": "Has explorat com es descomponen els números en blocs de base 10!",
            "resposta_correcta": "explorat",
            "passos": [
                "1. Observa el número i els seus blocs de Centenes, Desenes i Unitats.",
                "2. Prem 'Següent Pas' per veure el desglossament i les equivalències.",
                "3. Prem '¡Canviar Número!' per practicar amb un número nou."
            ],
            "tipus": tipus_actual
        }

    if tipus_actual == "diacritics":
        # Crida i executa l'entorn interactiu dels Accents Diacrítics
        app_diacritics = DiacriticsAppGrafica()
        tornar_a_menu = app_diacritics.executar()
        if tornar_a_menu:
            return None
        return {
            "enunciat": "Els Accents Diacrítics en Català",
            "detall": "Has repassat les parelles de paraules amb i sense accent diacrític!",
            "resposta_correcta": "repassat",
            "passos": [
                "1. Observa la paraula AMB accent diacrític i la paraula SENSE accent.",
                "2. Llegeix el seu significat i la categoria gramatical de cadascuna.",
                "3. Fixa't en els exemples per distingir-les dins d'una frase."
            ],
            "tipus": tipus_actual
        }

    if tipus_actual == "accentuacio_paraules":
        # Crida i executa l'entorn interactiu d'Accentuació de Paraules (agudes, planes, esdrúixoles)
        app_accentuacio = AccentuacioAppGrafica()
        tornar_a_menu = app_accentuacio.executar()
        if tornar_a_menu:
            return None
        return {
            "enunciat": "Accentuació de Paraules en Català",
            "detall": "Has repassat les normes d'accentuació de paraules agudes, planes i esdrúixoles!",
            "resposta_correcta": "repassat",
            "passos": [
                "1. Consulta les normes d'accentuació o passa al Mode Joc.",
                "2. Observa la paraula sense accent i pensa si n'hauria de portar.",
                "3. Comprova la resposta i la seva descomposició en síl·labes."
            ],
            "tipus": tipus_actual
        }

    if tipus_actual == "diftongs_hiats":
        # Crida i executa l'entorn interactiu de Diftongs i Hiats
        app_diftongshiat = JocDiftongsHiat()
        tornar_a_menu = app_diftongshiat.executar()
        if tornar_a_menu:
            return None
        return {
            "enunciat": "Diftongs i Hiats en Català",
            "detall": "Has repassat la teoria dels diftongs i hiats i practicat amb exercicis!",
            "resposta_correcta": "practicat",
            "passos": [
                "1. Consulta la teoria dels diftongs (creixents i decreixents) i dels hiats.",
                "2. A la Zona d'Exercicis, identifica el fenomen de la paraula mostrada.",
                "3. Separa la paraula per síl·labes i comprova la resposta."
            ],
            "tipus": tipus_actual
        }

    if tipus_actual == "regla_duc":
        # Crida i executa l'entorn interactiu de la Regla Pnemotècnica del DUC
        app_duc = DUCAppGrafica()
        tornar_a_menu = app_duc.executar()
        if tornar_a_menu:
            return None
        return {
            "enunciat": "La Regla Pnemotècnica del DUC",
            "detall": "Has après a descompondre un número en Desenes, Unitats i Centenes amb el DUC!",
            "resposta_correcta": "après",
            "passos": [
                "1. Observa el número i prem 'Veure el DUC' per revelar les seves xifres.",
                "2. Prem 'Veure com s'escriu' per descobrir com s'escriu en lletres.",
                "3. Prem '¡Canviar Número!' per practicar amb un número nou."
            ],
            "tipus": tipus_actual
        }

    if tipus_actual == "descomposicio_factorial":
        # Crida i executa l'entorn interactiu de Descomposició en Factors Primers
        app_descomposicio = ControladorDescomposicio()
        tornar_a_menu = app_descomposicio.executar()
        if tornar_a_menu:
            return None
        return {
            "enunciat": "Descomposició en Factors Primers",
            "detall": "Has repassat els nombres primers i practicat la descomposició factorial pas a pas!",
            "resposta_correcta": "practicat",
            "passos": [
                "1. Consulta la teoria dels nombres primers i de la descomposició factorial.",
                "2. A la Zona d'Exercicis, prem 'Següent pas' per descobrir cada divisió.",
                "3. Comprova l'expressió final en forma de producte de potències."
            ],
            "tipus": tipus_actual
        }

    if tipus_actual == "mcm_mcd":
        # Crida i executa l'entorn interactiu del m.c.m. i el M.C.D.
        app_mcm_mcd = ControladorMcmMcd()
        tornar_a_menu = app_mcm_mcd.executar()
        if tornar_a_menu:
            return None
        return {
            "enunciat": "Mínim Comú Múltiple i Màxim Comú Divisor",
            "detall": "Has repassat la teoria del m.c.m. i el M.C.D. i practicat el càlcul pas a pas!",
            "resposta_correcta": "practicat",
            "passos": [
                "1. Consulta la teoria del m.c.m. i del M.C.D. amb la factorització en ratlla vertical.",
                "2. A la Zona d'Exercicis, prem 'Següent pas' per descobrir cada divisió dels dos números.",
                "3. Comprova els resultats finals del m.c.m. i el M.C.D."
            ],
            "tipus": tipus_actual
        }

    if tipus_actual == "operacions_fraccions_divisions":
        # Crida i executa l'entorn interactiu de Divisió de Fraccions (amb reducció pel M.C.D.)
        app_divisio_fraccio = ControladorDivisioFraccio()
        tornar_a_menu = app_divisio_fraccio.executar()
        if tornar_a_menu:
            return None
        return {
            "enunciat": "Divisió de Fraccions",
            "detall": "Has practicat la divisió de fraccions i la reducció del resultat amb el M.C.D.!",
            "resposta_correcta": "practicat",
            "passos": [
                "1. Observa com es calcula el numerador i el denominador del resultat.",
                "2. Prem 'Següent pas' per veure la descomposició en factors primers i el M.C.D.",
                "3. Comprova la fracció resultat reduïda al màxim."
            ],
            "tipus": tipus_actual
        }

    if tipus_actual == "operacions_fraccions_multiplicacions":
        # Crida i executa l'entorn interactiu de Multiplicació de Fraccions (amb reducció pel M.C.D.)
        app_multiplica_fraccio = ControladorMultiplicaFraccio()
        tornar_a_menu = app_multiplica_fraccio.executar()
        if tornar_a_menu:
            return None
        return {
            "enunciat": "Multiplicació de Fraccions",
            "detall": "Has practicat la multiplicació de fraccions i la reducció del resultat amb el M.C.D.!",
            "resposta_correcta": "practicat",
            "passos": [
                "1. Observa com es multipliquen els numeradors i els denominadors.",
                "2. Prem 'Següent pas' per veure la descomposició en factors primers i el M.C.D.",
                "3. Comprova la fracció resultat reduïda al màxim."
            ],
            "tipus": tipus_actual
        }

    if tipus_actual.startswith("operacions_nombres_"):
        operador = tipus_actual[len("operacions_nombres_"):]
        return _generar_operacio_nombres(tipus_actual, operador)

    if tipus_actual.startswith("operacions_fraccions_"):
        operador = tipus_actual[len("operacions_fraccions_"):]
        return _generar_operacio_fraccions(tipus_actual, operador)


def _text_fraccio(fraccio):
    """ Representa una Fraction com a text: enter si es simplifica a denominador 1, si no num/den """
    if fraccio.denominator == 1:
        return str(fraccio.numerator)
    return f"{fraccio.numerator}/{fraccio.denominator}"


def _generar_fraccio_simple():
    """ Genera una fracció pròpia senzilla (numerador < denominador) per als exercicis de Primària """
    denominador = random.randint(2, 9)
    numerador = random.randint(1, denominador - 1)
    return Fraction(numerador, denominador)


def _generar_operacio_nombres(tipus_actual, operador):
    """ Genera un exercici d'Operacions amb Nombres (enters) per a sumes, restes, multiplicacions i divisions """
    if operador == "sumes":
        n1, n2 = random.randint(1, 50), random.randint(1, 50)
        res = n1 + n2
        detall = f"{n1} + {n2} = ?"
        passos = [
            f"1. Tenim una suma de {n1} més {n2}.",
            "2. Ajuntem les quantitats comptant cap endavant.",
            f"3. El resultat final és {res}."
        ]
    elif operador == "restes":
        n1, n2 = random.randint(1, 50), random.randint(1, 50)
        n_gran, n_petit = (n1, n2) if n1 >= n2 else (n2, n1)
        res = n_gran - n_petit
        detall = f"{n_gran} - {n_petit} = ?"
        passos = [
            f"1. Tenim una resta: {n_gran} menys {n_petit}.",
            "2. Traiem la quantitat menor de la major.",
            f"3. El resultat final és {res}."
        ]
    elif operador == "multiplicacions":
        n1, n2 = random.randint(2, 12), random.randint(2, 12)
        res = n1 * n2
        detall = f"{n1} × {n2} = ?"
        passos = [
            f"1. Tenim una multiplicació: {n1} per {n2}.",
            f"2. Sumem {n1} de manera iterativa {n2} vegades.",
            f"3. El resultat final és {res}."
        ]
    else:  # divisions
        divisor = random.randint(2, 10)
        quocient = random.randint(2, 10)
        dividend = divisor * quocient
        res = quocient
        detall = f"{dividend} ÷ {divisor} = ?"
        passos = [
            f"1. Tenim una divisió: {dividend} entre {divisor}.",
            f"2. Repartim {dividend} en grups iguals de {divisor}.",
            f"3. El resultat final és {res}."
        ]

    return {
        "enunciat": "Exercici d'Operacions amb Nombres:",
        "detall": detall,
        "resposta_correcta": str(res),
        "passos": passos,
        "tipus": tipus_actual
    }


def _generar_operacio_fraccions(tipus_actual, operador):
    """ Genera un exercici d'Operacions amb Fraccions per a sumes, restes, multiplicacions i divisions """
    f1 = _generar_fraccio_simple()
    f2 = _generar_fraccio_simple()

    if operador == "sumes":
        res = f1 + f2
        detall = f"{_text_fraccio(f1)} + {_text_fraccio(f2)} = ?"
        passos = [
            f"1. Tenim la suma de fraccions {_text_fraccio(f1)} + {_text_fraccio(f2)}.",
            "2. Busquem un denominador comú i sumem els numeradors.",
            f"3. Simplifiquem si cal: el resultat final és {_text_fraccio(res)}."
        ]
    elif operador == "restes":
        if f1 < f2:
            f1, f2 = f2, f1
        res = f1 - f2
        detall = f"{_text_fraccio(f1)} - {_text_fraccio(f2)} = ?"
        passos = [
            f"1. Tenim la resta de fraccions {_text_fraccio(f1)} - {_text_fraccio(f2)}.",
            "2. Busquem un denominador comú i restem els numeradors.",
            f"3. Simplifiquem si cal: el resultat final és {_text_fraccio(res)}."
        ]
    elif operador == "multiplicacions":
        res = f1 * f2
        detall = f"{_text_fraccio(f1)} × {_text_fraccio(f2)} = ?"
        passos = [
            f"1. Tenim la multiplicació de fraccions {_text_fraccio(f1)} × {_text_fraccio(f2)}.",
            "2. Multipliquem numerador per numerador i denominador per denominador.",
            f"3. Simplifiquem si cal: el resultat final és {_text_fraccio(res)}."
        ]
    else:  # divisions
        f2_invertida = Fraction(f2.denominator, f2.numerator)
        res = f1 / f2
        detall = f"{_text_fraccio(f1)} ÷ {_text_fraccio(f2)} = ?"
        passos = [
            f"1. Tenim la divisió de fraccions {_text_fraccio(f1)} ÷ {_text_fraccio(f2)}.",
            f"2. Multipliquem {_text_fraccio(f1)} per la fracció invertida {_text_fraccio(f2_invertida)}.",
            f"3. Simplifiquem si cal: el resultat final és {_text_fraccio(res)}."
        ]

    return {
        "enunciat": "Exercici d'Operacions amb Fraccions:",
        "detall": detall,
        "resposta_correcta": _text_fraccio(res),
        "passos": passos,
        "tipus": tipus_actual
    }