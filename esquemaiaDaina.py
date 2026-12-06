EDUCATIONAL_RULES = {
    "infantil": {
        "tipus": ["dibuix_animat", "lectoescriptura"],
    },
    "primaria": {
        "tipus": [
            "diacritics", "accentuacio_paraules", "diftongs_hiats", "regla_duc",
            "concepte_udc", "descomposicio_factorial", "mcm_mcd",
            "operacions_fraccions_sumes", "operacions_fraccions_restes",
            "operacions_fraccions_multiplicacions", "operacions_fraccions_divisions",
            "operacions_nombres_sumes", "operacions_nombres_restes",
            "operacions_nombres_multiplicacions", "operacions_nombres_divisions"
        ],
    },
    "eso": {
        "tipus": ["sintaxi", "equacions", "polinomis", "sistemes"],
    },
    "batxillerat": {
        "tipus": ["derivades", "integrals"],
    }
}


def _node_fulla_automatica(tipus):
    """ Genera un node fulla de menú a partir d'un 'tipus', amb l'etiqueta deduïda automàticament """
    return {"label": tipus.replace("_", " ").capitalize(), "tipus": tipus}


def _menu_pla(llista_tipus):
    """ Genera un menú d'un sol nivell (totes les opcions són fulles) a partir d'una llista de 'tipus' """
    return {tipus: _node_fulla_automatica(tipus) for tipus in llista_tipus}


# Estructura jeràrquica dels menús de navegació de cada etapa.
# Cada node és, o bé una fulla amb "tipus" (porta directament a un exercici/programa),
# o bé una branca amb "children" (un altre diccionari de nodes, que obre un submenú).
EDUCATIONAL_MENU = {
    "infantil": _menu_pla(EDUCATIONAL_RULES["infantil"]["tipus"]),
    "primaria": {
        "llengua": {
            "label": "Llengua",
            "children": {
                "accentuacio": {
                    "label": "Accentuació",
                    "children": {
                        "diacritica": {"label": "Diacrítica", "tipus": "diacritics"},
                        "paraules": {"label": "Paraules", "tipus": "accentuacio_paraules"},
                    }
                },
                "diftongs_hiats": {"label": "Diftongs i Hiats", "tipus": "diftongs_hiats"},
                "duc": {"label": "DUC", "tipus": "regla_duc"},
            }
        },
        "matematiques": {
            "label": "Matemàtiques",
            "children": {
                "concepte_udc": {"label": "Concepte UDC", "tipus": "concepte_udc"},
                "descomposicio": {"label": "Descomposició", "tipus": "descomposicio_factorial"},
                "mcm_mcd": {"label": "mcm i Mcd", "tipus": "mcm_mcd"},
                "operacions": {
                    "label": "Operacions",
                    "children": {
                        "fraccions": {
                            "label": "Fraccions",
                            "children": {
                                "sumes": {"label": "Sumes", "tipus": "operacions_fraccions_sumes"},
                                "restes": {"label": "Restes", "tipus": "operacions_fraccions_restes"},
                                "multiplicacions": {"label": "Multiplicacions", "tipus": "operacions_fraccions_multiplicacions"},
                                "divisions": {"label": "Divisions", "tipus": "operacions_fraccions_divisions"},
                            }
                        },
                        "nombres": {
                            "label": "Nombres",
                            "children": {
                                "sumes": {"label": "Sumes", "tipus": "operacions_nombres_sumes"},
                                "restes": {"label": "Restes", "tipus": "operacions_nombres_restes"},
                                "multiplicacions": {"label": "Multiplicacions", "tipus": "operacions_nombres_multiplicacions"},
                                "divisions": {"label": "Divisions", "tipus": "operacions_nombres_divisions"},
                            }
                        },
                    }
                },
            }
        },
    },
    "eso": {
        "llengua": {
            "label": "Llengua",
            "children": {
                "sintaxi": {"label": "Sintaxi", "tipus": "sintaxi"},
            }
        },
        "matematiques": {
            "label": "Matemàtiques",
            "children": {
                "equacions": {"label": "Equacions", "tipus": "equacions"},
                "polinomis": {"label": "Polinomis", "tipus": "polinomis"},
                "sistemes": {"label": "Sistemes", "tipus": "sistemes"},
            }
        },
    },
    "batxillerat": {
        "matematiques": {
            "label": "Matemàtiques",
            "children": {
                "derivades": {"label": "Derivades", "tipus": "derivades"},
                "integrals": {"label": "Integrals", "tipus": "integrals"},
            }
        },
    },
}