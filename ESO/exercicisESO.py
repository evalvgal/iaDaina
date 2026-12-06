from ESO.Llengua.AnalisisSintactic.analisisSintactic import ControladorAnalisisSintactic
from ESO.Matematiques.Equacions.equacions import ControladorEquacions
from ESO.Matematiques.Polinomis.polinomis import ControladorPolinomis
from ESO.Matematiques.Sistemes.sistemes import ControladorSistemes

def generar(tipus_actual):
    if tipus_actual == "sistemes":
        # Crida i executa l'entorn interactiu de Sistemes d'Equacions amb 2 incògnites (substitució, igualació i reducció)
        app_sistemes = ControladorSistemes()
        tornar_a_menu = app_sistemes.executar()
        if tornar_a_menu:
            return None
        return {
            "enunciat": "Sistemes d'Equacions amb 2 Incògnites",
            "detall": "Has practicat la resolució de sistemes pels mètodes de substitució, igualació i reducció!",
            "resposta_correcta": "practicat",
            "passos": [
                "1. Tria el mètode: substitució, igualació o reducció.",
                "2. Prem 'Pas següent' per veure cada pas de la resolució.",
                "3. Comprova la solució i prem 'Nou exercici' per practicar-ne un altre."
            ],
            "tipus": tipus_actual
        }
    if tipus_actual == "polinomis":
        # Crida i executa l'entorn interactiu d'Operacions amb Polinomis (sumes, restes, multiplicacions i divisions)
        app_polinomis = ControladorPolinomis()
        tornar_a_menu = app_polinomis.executar()
        if tornar_a_menu:
            return None
        return {
            "enunciat": "Operacions amb Polinomis",
            "detall": "Has practicat les operacions amb polinomis pas a pas!",
            "resposta_correcta": "practicat",
            "passos": [
                "1. Tria l'operació: suma, resta, multiplicació o divisió de polinomis.",
                "2. Prem 'Pas següent' per veure cada pas de la resolució.",
                "3. Comprova el resultat i prem 'Nou exercici' per practicar-ne un altre."
            ],
            "tipus": tipus_actual
        }
    if tipus_actual == "equacions":
        # Crida i executa l'entorn interactiu d'Equacions de 1r i 2n grau (resolució pas a pas)
        app_equacions = ControladorEquacions()
        tornar_a_menu = app_equacions.executar()
        if tornar_a_menu:
            return None
        return {
            "enunciat": "Equacions de 1r i 2n Grau",
            "detall": "Has practicat la resolució d'equacions de 1r i 2n grau pas a pas!",
            "resposta_correcta": "practicat",
            "passos": [
                "1. Tria si vols practicar equacions de 1r grau o de 2n grau.",
                "2. Prem 'Pas següent' per veure cada pas de la resolució.",
                "3. Comprova la solució i prem 'Nou exercici' per practicar-ne una altra."
            ],
            "tipus": tipus_actual
        }
    if tipus_actual == "sintaxi":
        # Crida i executa l'entorn interactiu d'Anàlisi Sintàctica (arbre sintàctic pas a pas)
        app_analisis = ControladorAnalisisSintactic()
        tornar_a_menu = app_analisis.executar()
        if tornar_a_menu:
            return None
        return {
            "enunciat": "Anàlisi Sintàctica",
            "detall": "Has practicat l'anàlisi sintàctica construint l'arbre sintàctic pas a pas!",
            "resposta_correcta": "practicat",
            "passos": [
                "1. Tria el nivell (fàcil o difícil) i observa la frase.",
                "2. Prem 'Pas següent' per veure les categories, les funcions i el subjecte i el predicat.",
                "3. Comprova l'arbre sintàctic complet i prem 'Nova frase' per practicar-ne una altra."
            ],
            "tipus": tipus_actual
        }

    return None