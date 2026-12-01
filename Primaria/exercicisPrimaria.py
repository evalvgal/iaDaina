from Primaria.Matematiques.ConcepteUDC.grafics_concepteUDC2 import ConcepteUDC2AppGrafica
from Primaria.Llengua.Accentuacio.Diacritica.grafics_diacritics import DiacriticsAppGrafica
from Primaria.Llengua.Accentuacio.Paraules.grafics_accentuacio import AccentuacioAppGrafica
from Primaria.Llengua.DiftongsHiats.diftongshiat import JocDiftongsHiat
from Primaria.Llengua.DUC.grafics_DUC import DUCAppGrafica
from Primaria.Matematiques.Descomposicio.descomposicio import ControladorDescomposicio
from Primaria.Matematiques.mcmMcd.mcmMcd import ControladorMcmMcd
from Primaria.Matematiques.Operacions.Fraccions.Divisions.divisioFraccio import ControladorDivisioFraccio
from Primaria.Matematiques.Operacions.Fraccions.Multiplicacions.multiplicaFraccio import ControladorMultiplicaFraccio
from Primaria.Matematiques.Operacions.Fraccions.Restes.restaFraccio import ControladorRestaFraccio
from Primaria.Matematiques.Operacions.Fraccions.Sumes.sumaFraccio import ControladorSumaFraccio
from Primaria.Matematiques.Operacions.Nombres.Divisions.divisio import ControladorDivisio
from Primaria.Matematiques.Operacions.Nombres.Multiplicacions.multiplicacio import ControladorMultiplicacio
from Primaria.Matematiques.Operacions.Nombres.Restes.grafics_restes import RestaPortadesApp
from Primaria.Matematiques.Operacions.Nombres.Sumes.grafics_sumes import SumaPortadesApp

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

    if tipus_actual == "operacions_fraccions_restes":
        # Crida i executa l'entorn interactiu de Resta de Fraccions (mateix o diferent denominador, amb reducció pel M.C.D.)
        app_resta_fraccio = ControladorRestaFraccio()
        tornar_a_menu = app_resta_fraccio.executar()
        if tornar_a_menu:
            return None
        return {
            "enunciat": "Resta de Fraccions",
            "detall": "Has practicat la resta de fraccions amb mateix i diferent denominador, i la reducció del resultat amb el M.C.D.!",
            "resposta_correcta": "practicat",
            "passos": [
                "1. Tria si vols practicar amb el mateix denominador o amb denominadors diferents.",
                "2. Prem 'Següent pas' per veure el càlcul de l'm.c.m. (si cal) i la resta pas a pas.",
                "3. Comprova la fracció resultat reduïda al màxim amb el M.C.D."
            ],
            "tipus": tipus_actual
        }

    if tipus_actual == "operacions_fraccions_sumes":
        # Crida i executa l'entorn interactiu de Suma de Fraccions (mateix o diferent denominador, amb reducció pel M.C.D.)
        app_suma_fraccio = ControladorSumaFraccio()
        tornar_a_menu = app_suma_fraccio.executar()
        if tornar_a_menu:
            return None
        return {
            "enunciat": "Suma de Fraccions",
            "detall": "Has practicat la suma de fraccions amb mateix i diferent denominador, i la reducció del resultat amb el M.C.D.!",
            "resposta_correcta": "practicat",
            "passos": [
                "1. Tria si vols practicar amb el mateix denominador o amb denominadors diferents.",
                "2. Prem 'Següent pas' per veure el càlcul de l'm.c.m. (si cal) i la suma pas a pas.",
                "3. Comprova la fracció resultat reduïda al màxim amb el M.C.D."
            ],
            "tipus": tipus_actual
        }

    if tipus_actual == "operacions_nombres_divisions":
        # Crida i executa l'entorn interactiu de Divisions amb Nombres (divisor d'1, 2 o 3 xifres)
        app_divisio = ControladorDivisio()
        tornar_a_menu = app_divisio.executar()
        if tornar_a_menu:
            return None
        return {
            "enunciat": "Divisions amb Nombres",
            "detall": "Has practicat les divisions pas a pas amb divisor d'1, 2 o 3 xifres!",
            "resposta_correcta": "practicat",
            "passos": [
                "1. Tria si vols practicar amb un divisor d'1, 2 o 3 xifres.",
                "2. Prem 'Següent pas' per veure cada pas de la divisió amb el mètode de la caixa.",
                "3. Comprova el resultat amb la prova de la divisió."
            ],
            "tipus": tipus_actual
        }

    if tipus_actual == "operacions_nombres_multiplicacions":
        # Crida i executa l'entorn interactiu de Multiplicacions amb portades (multiplicador d'1, 2 o 3 xifres)
        app_multiplicacio = ControladorMultiplicacio()
        tornar_a_menu = app_multiplicacio.executar()
        if tornar_a_menu:
            return None
        return {
            "enunciat": "Multiplicacions amb Nombres",
            "detall": "Has practicat les multiplicacions amb portades amb multiplicador d'1, 2 o 3 xifres!",
            "resposta_correcta": "practicat",
            "passos": [
                "1. Tria si vols practicar amb un multiplicador d'1, 2 o 3 xifres.",
                "2. Prem 'Següent pas' per veure cada producte parcial i les portades.",
                "3. Comprova el resultat final de la multiplicació."
            ],
            "tipus": tipus_actual
        }

    if tipus_actual == "operacions_nombres_restes":
        # Crida i executa l'entorn interactiu de la Resta amb Portades (mètode de compensació)
        app_resta = RestaPortadesApp()
        tornar_a_menu = app_resta.executar()
        if tornar_a_menu:
            return None
        return {
            "enunciat": "Resta amb Portades",
            "detall": "Has practicat la resta amb portades pel mètode de compensació!",
            "resposta_correcta": "practicat",
            "passos": [
                "1. Resta primer les unitats; si la xifra de dalt és menor, hi afegeixes un 1 (10 unitats).",
                "2. La portada s'envia a sota de la columna següent i se suma a la xifra inferior.",
                "3. Repeteix amb les decenes i les centenes fins a obtenir el resultat final."
            ],
            "tipus": tipus_actual
        }

    if tipus_actual == "operacions_nombres_sumes":
        # Crida i executa l'entorn interactiu de la Suma amb Portades
        app_suma = SumaPortadesApp()
        tornar_a_menu = app_suma.executar()
        if tornar_a_menu:
            return None
        return {
            "enunciat": "Suma amb Portades",
            "detall": "Has practicat la suma amb portades!",
            "resposta_correcta": "practicat",
            "passos": [
                "1. Suma primer les unitats; si el resultat arriba a 10 o més, escrius les unitats i portes la desena.",
                "2. La portada s'envia a la columna següent i se suma a les xifres d'aquella columna.",
                "3. Repeteix amb les decenes i les centenes fins a obtenir el resultat final."
            ],
            "tipus": tipus_actual
        }