from Batxillerat.Matematiques.Derivades.derivades import ControladorDerivades
from Batxillerat.Matematiques.Integrals.integrals import ControladorIntegrals

def generar(tipus_actual):
    if tipus_actual == "derivades":
        # Crida i executa l'entorn interactiu de Derivades pas a pas (nivell fàcil, intermig i difícil)
        app_derivades = ControladorDerivades()
        tornar_a_menu = app_derivades.executar()
        if tornar_a_menu:
            return None
        return {
            "enunciat": "Derivades pas a pas",
            "detall": "Has practicat el càlcul de derivades pas a pas!",
            "resposta_correcta": "practicat",
            "passos": [
                "1. Tria el nivell (fàcil, intermig o difícil) i observa la funció.",
                "2. Prem 'Pas següent' per veure cada regla de derivació aplicada.",
                "3. Comprova la derivada final i prem 'Nova funció' per practicar-ne una altra."
            ],
            "tipus": tipus_actual
        }

    if tipus_actual == "integrals":
        # Crida i executa l'entorn interactiu d'Integrals pas a pas (nivell fàcil, intermig i difícil)
        app_integrals = ControladorIntegrals()
        tornar_a_menu = app_integrals.executar()
        if tornar_a_menu:
            return None
        return {
            "enunciat": "Integrals pas a pas",
            "detall": "Has practicat el càlcul d'integrals pas a pas!",
            "resposta_correcta": "practicat",
            "passos": [
                "1. Tria el nivell (fàcil, intermig o difícil) i observa la funció.",
                "2. Prem 'Pas següent' per veure cada regla d'integració aplicada.",
                "3. Comprova la primitiva final i prem 'Nova integral' per practicar-ne una altra."
            ],
            "tipus": tipus_actual
        }

    return None