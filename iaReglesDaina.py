from esquemaiaDaina import EDUCATIONAL_RULES, EDUCATIONAL_MENU
from Infantil.exercicisInfantil import generar as gen_infantil
from Primaria.exercicisPrimaria import generar as gen_primaria
from ESO.exercicisESO import generar as gen_eso
from Batxillerat.exercicisBatxillerat import generar as gen_batx

class ModelReglesEscolars:
    def __init__(self):
        self.etapa_actual = None
        self.tipus_actual = None
        self.exercici_actual = None
        self.pila_menu = []       # Pila de (etiqueta_pare, menu_pare) per poder retrocedir pels submenús
        self.etiqueta_actual = None
        self.menu_actual = {}

    def configurar_etapa(self, etapa):
        self.etapa_actual = etapa.lower()
        if self.etapa_actual not in EDUCATIONAL_RULES:
            raise ValueError("Etapa no reconeguda.")
        self.pila_menu = []
        self.etiqueta_actual = None
        self.menu_actual = EDUCATIONAL_MENU[self.etapa_actual]

    def obtenir_menu_actual(self):
        """ Retorna el diccionari {clau: node} del menú (o submenú) que toca mostrar ara """
        return self.menu_actual

    def seleccionar_opcio_menu(self, clau):
        """
        Selecciona una opció del menú que s'està mostrant.
        Si l'opció porta a un submenú, hi navega i retorna False.
        Si l'opció és una fulla (porta a un exercici/programa), fixa el tipus i retorna True.
        """
        node = self.menu_actual[clau]
        if "children" in node:
            self.pila_menu.append((self.etiqueta_actual, self.menu_actual))
            self.etiqueta_actual = node["label"]
            self.menu_actual = node["children"]
            return False
        self.tipus_actual = node["tipus"]
        return True

    def retrocedir_menu(self):
        """
        Torna al nivell de menú anterior dins la mateixa etapa.
        Retorna True si encara queda un submenú per mostrar (cal continuar a MENU_SUBTIPUS),
        o False si ja no queden nivells i cal tornar a la selecció d'etapa.
        """
        if not self.pila_menu:
            return False
        self.etiqueta_actual, self.menu_actual = self.pila_menu.pop()
        return True

    def obtenir_titol_menu(self):
        """ Construeix el fil d'Ariadna (breadcrumb) del menú actual, p.e. 'Matemàtiques > Operacions' """
        etiquetes = [etiqueta for etiqueta, _ in self.pila_menu if etiqueta]
        if self.etiqueta_actual:
            etiquetes.append(self.etiqueta_actual)
        return " > ".join(etiquetes)

    def generar_nou_exercici(self):
        if not self.etapa_actual or not self.tipus_actual:
            raise ValueError("Cal configurar l'etapa i el subtipus primer.")
        
        # Deriva la generació cap al mòdul de la carpeta corresponent
        if self.etapa_actual == "infantil":
            self.exercici_actual = gen_infantil(self.tipus_actual)
        elif self.etapa_actual == "primaria":
            self.exercici_actual = gen_primaria(self.tipus_actual)
        elif self.etapa_actual == "eso":
            self.exercici_actual = gen_eso(self.tipus_actual)
        elif self.etapa_actual == "batxillerat":
            self.exercici_actual = gen_batx(self.tipus_actual)
            
        return self.exercici_actual

    def validar_resposta(self, resposta_usuari):
        if not self.exercici_actual:
            return False
        return resposta_usuari.strip().lower() == self.exercici_actual["resposta_correcta"].lower()