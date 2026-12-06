"""
Controlador principal de l'aplicació d'Integrals pas a pas (Patró MVC).
Connecta la vista gràfica (`grafics_integrals.py`) amb el generador de funcions
i passos del model (`diccionariIntegrals.py`).
"""
import sys
import pygame

from Batxillerat.Matematiques.Integrals.diccionariIntegrals import (
    generar_integral_facil,
    generar_integral_intermig,
    generar_integral_dificil,
)
from Batxillerat.Matematiques.Integrals.grafics_integrals import VistaIntegrals


class ControladorIntegrals:
    def __init__(self, screen=None):
        self.vista = VistaIntegrals(screen)
        self.estat = "MENU"  # MENU, FACIL, INTERMIG, DIFICIL
        self.exercici_actual = None
        self.pas_actual = 0
        self.rects_actius = {}
        self.ultimes_ids = {
            "FACIL": None,
            "INTERMIG": None,
            "DIFICIL": None,
        }

    def _carregar_nova_integral(self, nivell):
        ultima = self.ultimes_ids.get(nivell)
        if nivell == "FACIL":
            self.exercici_actual = generar_integral_facil(ultima)
        elif nivell == "INTERMIG":
            self.exercici_actual = generar_integral_intermig(ultima)
        elif nivell == "DIFICIL":
            self.exercici_actual = generar_integral_dificil(ultima)

        if self.exercici_actual:
            self.ultimes_ids[nivell] = self.exercici_actual["id"]
        self.pas_actual = 0

    def _iniciar_nivell(self, nivell):
        self.estat = nivell
        self._carregar_nova_integral(nivell)

    def _avancar_pas(self):
        if not self.exercici_actual:
            return
        total = len(self.exercici_actual["passos"])
        if self.pas_actual < total:
            self.pas_actual += 1

    def sortir(self):
        pygame.quit()
        sys.exit()

    def gestionar_esdeveniments(self) -> bool:
        """Retorna False quan cal tornar al menú de subtipus de Batxillerat (botó Enrere)."""
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.sortir()

            elif event.type == pygame.VIDEORESIZE:
                self.vista.gestionar_redimensio(event.w, event.h)

            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    self.sortir()

                elif event.key == pygame.K_F11:
                    self.vista.alternar_pantalla_completa()

                elif self.estat == "MENU":
                    if event.key in (pygame.K_1, pygame.K_KP1):
                        self._iniciar_nivell("FACIL")
                    elif event.key in (pygame.K_2, pygame.K_KP2):
                        self._iniciar_nivell("INTERMIG")
                    elif event.key in (pygame.K_3, pygame.K_KP3):
                        self._iniciar_nivell("DIFICIL")

                elif self.estat in ("FACIL", "INTERMIG", "DIFICIL"):
                    if event.key in (pygame.K_SPACE, pygame.K_RETURN, pygame.K_KP_ENTER):
                        self._avancar_pas()
                    elif event.key == pygame.K_n:
                        self._carregar_nova_integral(self.estat)
                    elif event.key == pygame.K_BACKSPACE:
                        self.estat = "MENU"

            elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                pos = event.pos

                # Botó d'ENRERE global (torna al menú de subtipus de Batxillerat)
                if self.vista.obtenir_rect_enrere_global().collidepoint(pos):
                    return False

                if self.estat == "MENU":
                    if "facil" in self.rects_actius and self.rects_actius["facil"].collidepoint(pos):
                        self._iniciar_nivell("FACIL")
                    elif "intermig" in self.rects_actius and self.rects_actius["intermig"].collidepoint(pos):
                        self._iniciar_nivell("INTERMIG")
                    elif "dificil" in self.rects_actius and self.rects_actius["dificil"].collidepoint(pos):
                        self._iniciar_nivell("DIFICIL")

                elif self.estat in ("FACIL", "INTERMIG", "DIFICIL"):
                    if "enrere" in self.rects_actius and self.rects_actius["enrere"].collidepoint(pos):
                        self.estat = "MENU"
                    elif "pas_seguent" in self.rects_actius and self.rects_actius["pas_seguent"].collidepoint(pos):
                        self._avancar_pas()
                    elif "nova_integral" in self.rects_actius and self.rects_actius["nova_integral"].collidepoint(pos):
                        self._carregar_nova_integral(self.estat)

        return True

    def renderitzar(self):
        if self.estat == "MENU":
            self.rects_actius = self.vista.dibuixar_menu_principal()
        elif self.estat in ("FACIL", "INTERMIG", "DIFICIL") and self.exercici_actual:
            self.rects_actius = self.vista.dibuixar_exercici(self.exercici_actual, self.pas_actual)

    def executar(self) -> bool:
        """Executa el bucle intern de l'aplicació. Retorna True quan cal tornar al menú de Batxillerat."""
        while True:
            continuar = self.gestionar_esdeveniments()
            if continuar is False:
                return True  # Torna al menú de subtipus de Batxillerat
            self.renderitzar()
            self.vista.actualitzar()