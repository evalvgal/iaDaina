"""
Concepte UDC 2 — Interfície gràfica i bucle principal amb Pygame.
Integrat dins d'iaDaina com a subtipus de Primària (Matemàtiques).
"""

import sys
import pygame
from Primaria.Matematiques.ConcepteUDC.concepteUDC2 import ConcepteUDC2Model
from versio_iaDaina import VERSIO_CONCEPTE_UDC, AUTORA

# ==========================================
# CONFIGURACIÓ ARQUITECTÒNICA I UX INFANTIL
# ==========================================
pygame.init()

# Resolució lògica de disseny
ANCHO_LOGICO, ALTO_LOGICO = 1200, 800

# ─────────────────────────────────────────────────────────────────
# PALETA DE COLORS IMPORTADA I ADAPTADA DE "SUMA AMB PORTADES"
# ─────────────────────────────────────────────────────────────────
COLOR_FONDO = (245, 242, 255)       # Fons lila clar molt suau (BG)
COLOR_PIZARRA = (255, 255, 255)     # Blanc pur per a l'interior de les pissarres
COLOR_TEXTO = (50, 40, 80)          # Lila fosc per a textos llegibles (TEXT_DARK)

# Colors estructurals i de blocs (Centenes, Desenes, Unitats)
COLOR_CENTENA = (230, 170, 120)     # Préssec / Marró suau (C_COL_BD)
COLOR_DECENA = (120, 170, 230)      # Blau cel educatiu (D_COL_BD)
COLOR_UNIDAD = (100, 210, 140)      # Verd menta (U_COL_BD)

# Botons i caixes d'explicació
COLOR_BOTON = (90, 160, 255)        # Blau de botó principal (BTN_MAIN)
COLOR_BOTON_HOVER = (60, 130, 230)  # Blau interactiu (BTN_HOVER)
COLOR_EXPLICACION = (255, 255, 255) # Fons net per al resum pedagògic

# Botó Enrere (torna al menú de subtipus de Primària, igual que a Infantil/Dibuix)
COLOR_BOTON_ENRERE = (51, 122, 183)
COLOR_BOTON_ENRERE_HOVER = (70, 160, 210)

# Fonts
fuente_gigante = pygame.font.SysFont("Helvetica", 70, bold=True)
fuente_grande = pygame.font.SysFont("Helvetica", 45, bold=True)
fuente_media = pygame.font.SysFont("Helvetica", 26, bold=True)
fuente_explicacion = pygame.font.SysFont("Helvetica", 22, bold=False)
fuente_explicacion_bold = pygame.font.SysFont("Helvetica", 22, bold=True)
fuente_peque = pygame.font.SysFont("Helvetica", 18, bold=True)
fuente_boton = pygame.font.SysFont("Helvetica", 32, bold=True)
fuente_enrere = pygame.font.SysFont("Helvetica", 18, bold=True)
fuente_credits = pygame.font.SysFont("Helvetica", 14, bold=False)


class BloqueBase10:
    @staticmethod
    def dibujar_cubito(superficie, x, y, tam, color):
        pygame.draw.rect(superficie, color, (x, y, tam, tam), border_radius=1)
        pygame.draw.rect(superficie, (255, 255, 255), (x, y, tam, tam), 1, border_radius=1)
        pygame.draw.rect(superficie, COLOR_TEXTO, (x, y, tam, tam), 1, border_radius=1)

    @classmethod
    def dibujar_centena(cls, superficie, x, y):
        tam_cubo = 7
        for fila in range(10):
            for col in range(10):
                cls.dibujar_cubito(superficie, x + (col * tam_cubo), y + (fila * tam_cubo), tam_cubo, COLOR_CENTENA)

    @classmethod
    def dibujar_decena(cls, superficie, x, y):
        tam_cubo = 15
        for fila in range(10):
            cls.dibujar_cubito(superficie, x, y + (fila * tam_cubo), tam_cubo, COLOR_DECENA)

    @classmethod
    def dibujar_unidad(cls, superficie, x, y):
        cls.dibujar_cubito(superficie, x, y, 22, COLOR_UNIDAD)


class ConcepteUDC2AppGrafica:
    def __init__(self, screen: pygame.Surface | None = None) -> None:
        self.model = ConcepteUDC2Model()
        self.pantalla_completa = True

        if screen is not None:
            self.ventana = screen
        else:
            info_pantalla = pygame.display.Info()
            w_real, h_real = info_pantalla.current_w, info_pantalla.current_h
            self.ventana = pygame.display.set_mode((w_real, h_real), pygame.FULLSCREEN)

        pygame.display.set_caption(f"¡Aprenem les Centenes, Desenes i Unitats! 🧮 ({VERSIO_CONCEPTE_UDC})")

        self.pantalla = pygame.Surface((ANCHO_LOGICO, ALTO_LOGICO))
        self.reloj = pygame.time.Clock()
        self._recalcular_area()

        self.columnas_x = [70, 440, 810]
        self.ancho_col, self.alto_pizarra, self.y_pizarra = 320, 360, 190

        # Botó Enrere a la part superior dreta (alineat amb el marge dret de la columna Unitats: 810 + 320 = 1130)
        self.rect_boton_enrere = pygame.Rect(ANCHO_LOGICO - 190, 16, 120, 42)

        self.rect_boton = pygame.Rect(ANCHO_LOGICO // 2 - 175, ALTO_LOGICO - 85, 350, 60)
        self.paso_explicacion = 0  # 0: Només número, 1: U/D/C, 2: Eq. Centenes, 3: Eq. Desenes

    def _recalcular_area(self) -> None:
        """Recalcula l'àrea de dibuix si es canvia entre pantalla completa i finestra."""
        w_real, h_real = self.ventana.get_size()
        escala = min(w_real / ANCHO_LOGICO, h_real / ALTO_LOGICO)
        nou_w = int(ANCHO_LOGICO * escala)
        nou_h = int(ALTO_LOGICO * escala)
        offset_x = (w_real - nou_w) // 2
        offset_y = (h_real - nou_h) // 2
        self.area_render = pygame.Rect(offset_x, offset_y, nou_w, nou_h)

    def alternar_pantalla_completa(self) -> None:
        """Permet commutar entre pantalla completa i finestra amb F11."""
        self.pantalla_completa = not self.pantalla_completa
        if self.pantalla_completa:
            info = pygame.display.Info()
            self.ventana = pygame.display.set_mode((info.current_w, info.current_h), pygame.FULLSCREEN)
        else:
            self.ventana = pygame.display.set_mode((ANCHO_LOGICO, ALTO_LOGICO), pygame.RESIZABLE)
        self._recalcular_area()

    def obtener_pos_raton_logica(self) -> tuple[int, int]:
        """Tradueix les coordenades reals (ratolí o dit a la pissarra) a les lògiques (1200x800)."""
        pos_real = pygame.mouse.get_pos()
        if self.area_render.width <= 0 or self.area_render.height <= 0:
            return (0, 0)
        x = int((pos_real[0] - self.area_render.x) * (ANCHO_LOGICO / self.area_render.width))
        y = int((pos_real[1] - self.area_render.y) * (ALTO_LOGICO / self.area_render.height))
        return (x, y)

    def avanzar_paso_o_nuevo_numero(self) -> None:
        if self.paso_explicacion < 3:
            self.paso_explicacion += 1
        else:
            self.model.generar_nuevo_numero()
            self.paso_explicacion = 0

    def procesar_eventos(self) -> bool:
        """Retorna False quan cal tornar al menú de subtipus de Primària (botó Enrere)."""
        pos_raton = self.obtener_pos_raton_logica()
        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

            if evento.type == pygame.VIDEORESIZE and not self.pantalla_completa:
                self._recalcular_area()

            if evento.type == pygame.MOUSEBUTTONDOWN and evento.button == 1:
                if self.rect_boton_enrere.collidepoint(pos_raton):
                    return False
                elif self.rect_boton.collidepoint(pos_raton):
                    self.avanzar_paso_o_nuevo_numero()

            if evento.type == pygame.KEYDOWN:
                if evento.key == pygame.K_ESCAPE:
                    pygame.quit()
                    sys.exit()
                elif evento.key == pygame.K_F11:
                    self.alternar_pantalla_completa()
                elif evento.key == pygame.K_SPACE or evento.key == pygame.K_RETURN:
                    self.avanzar_paso_o_nuevo_numero()

        return True

    def renderizar_texto_mixto(self, superficie, partes, x, y) -> None:
        x_actual = x
        for texto, es_bold, color in partes:
            fuente = fuente_explicacion_bold if es_bold else fuente_explicacion
            render = fuente.render(texto, True, color)
            superficie.blit(render, (x_actual, y))
            x_actual += render.get_width()

    def renderizar(self) -> None:
        self.pantalla.fill(COLOR_FONDO)
        pos_raton = self.obtener_pos_raton_logica()

        # Instrucció superior alineada a l'esquerra per deixar espai al botó Enrere a la dreta
        txt_instrucciones = fuente_media.render("¡Mira el número i compta els blocs màgics!", True, COLOR_TEXTO)
        self.pantalla.blit(txt_instrucciones, (70, 22))

        # Botó Enrere a la cantonada superior dreta
        color_enrere = COLOR_BOTON_ENRERE_HOVER if self.rect_boton_enrere.collidepoint(pos_raton) else COLOR_BOTON_ENRERE
        pygame.draw.rect(self.pantalla, color_enrere, self.rect_boton_enrere, border_radius=12)
        pygame.draw.rect(self.pantalla, COLOR_TEXTO, self.rect_boton_enrere, 2, border_radius=12)
        txt_btn_e = fuente_enrere.render("Enrere", True, COLOR_PIZARRA)
        self.pantalla.blit(txt_btn_e, txt_btn_e.get_rect(center=self.rect_boton_enrere.center))

        cifras = [
            (str(self.model.centenas), "Centenes", COLOR_CENTENA, self.columnas_x[0]),
            (str(self.model.decenas), "Desenes", COLOR_DECENA, self.columnas_x[1]),
            (str(self.model.unidades), "Unitats", COLOR_UNIDAD, self.columnas_x[2])
        ]

        for valor, etiqueta, color, col_x in cifras:
            centro_columna = col_x + (self.ancho_col // 2)
            txt_num = fuente_gigante.render(valor, True, color)
            self.pantalla.blit(txt_num, (centro_columna - txt_num.get_width() // 2, 60))
            txt_lbl = fuente_media.render(etiqueta, True, color)
            self.pantalla.blit(txt_lbl, (centro_columna - txt_lbl.get_width() // 2, 130))

        for i, (nombre, color) in enumerate([
            ("CENTENARS (100)", COLOR_CENTENA),
            ("DESENES (10)", COLOR_DECENA),
            ("UNITATS (1)", COLOR_UNIDAD)
        ]):
            x_col = self.columnas_x[i]
            pygame.draw.rect(self.pantalla, COLOR_PIZARRA, (x_col, self.y_pizarra, self.ancho_col, self.alto_pizarra), border_radius=15)
            pygame.draw.rect(self.pantalla, color, (x_col, self.y_pizarra, self.ancho_col, self.alto_pizarra), 4, border_radius=15)
            txt_col = fuente_peque.render(nombre, True, color)
            self.pantalla.blit(txt_col, (x_col + self.ancho_col // 2 - txt_col.get_width() // 2, self.y_pizarra + 15))

        # Dibuix de blocs adaptats
        for c in range(self.model.centenas):
            fila_c, col_c = c // 3, c % 3
            BloqueBase10.dibujar_centena(self.pantalla, self.columnas_x[0] + 45 + (col_c * 85), self.y_pizarra + 65 + (fila_c * 85))
        for d in range(self.model.decenas):
            BloqueBase10.dibujar_decena(self.pantalla, self.columnas_x[1] + 35 + (d * 27), self.y_pizarra + 90)
        for u in range(self.model.unidades):
            fila_u, col_u = u // 4, u % 4
            BloqueBase10.dibujar_unidad(self.pantalla, self.columnas_x[2] + 45 + (col_u * 60), self.y_pizarra + 80 + (fila_u * 70))

        # ==========================================
        # SECCIÓ PEDAGÒGICA INTEGRADA (PROGRESSIVA)
        # ==========================================
        y_box = 570
        rect_explicacion = pygame.Rect(70, y_box, ANCHO_LOGICO - 140, 120)
        pygame.draw.rect(self.pantalla, COLOR_PIZARRA, rect_explicacion, border_radius=15)
        pygame.draw.rect(self.pantalla, (110, 100, 140), rect_explicacion, 2, border_radius=15)

        # Plurals/Singulars en català
        str_centena = "centena" if self.model.centenas == 1 else "centenes"
        str_decena = "desena" if self.model.decenas == 1 else "desenes"
        str_unidad = "unitat" if self.model.unidades == 1 else "unitats"

        # Línia 1: Número sol (Pas 0) i desglossament (Pas 1+)
        partes_l1 = [
            ("El número ", False, COLOR_TEXTO),
            (f"{self.model.numero_actual}", True, COLOR_TEXTO)
        ]

        if self.paso_explicacion >= 1:
            partes_l1.extend([
                (" té: ", False, COLOR_TEXTO),
                (f"{self.model.centenas} ", True, COLOR_CENTENA),
                (f"{str_centena}, ", False, COLOR_TEXTO),
                (f"{self.model.decenas} ", True, COLOR_DECENA),
                (f"{str_decena} i ", False, COLOR_TEXTO),
                (f"{self.model.unidades} ", True, COLOR_UNIDAD),
                (f"{str_unidad}.", False, COLOR_TEXTO)
            ])
        else:
            partes_l1.append((" té...", False, COLOR_TEXTO))

        self.renderizar_texto_mixto(self.pantalla, partes_l1, rect_explicacion.x + 25, rect_explicacion.y + 15)

        # Línia 2: Equivalències de les centenes (Pas 2+)
        if self.paso_explicacion >= 2:
            partes_l2 = [
                ("• Les ", False, COLOR_TEXTO),
                (f"{self.model.centenas} ", True, COLOR_CENTENA),
                (f"{str_centena} equivalen a: ", False, COLOR_TEXTO),
                (f"{self.model.centenas * 10} ", True, COLOR_DECENA),
                ("desenes o a ", False, COLOR_TEXTO),
                (f"{self.model.centenas * 100} ", True, COLOR_UNIDAD),
                ("unitats.", False, COLOR_TEXTO)
            ]
            self.renderizar_texto_mixto(self.pantalla, partes_l2, rect_explicacion.x + 25, rect_explicacion.y + 50)

        # Línia 3: Equivalències de les desenes (Pas 3)
        if self.paso_explicacion >= 3:
            partes_l3 = [
                ("• Les ", False, COLOR_TEXTO),
                (f"{self.model.decenas} ", True, COLOR_DECENA),
                (f"{str_decena} equivalen a: ", False, COLOR_TEXTO),
                (f"{self.model.decenas * 10} ", True, COLOR_UNIDAD),
                ("unitats.", False, COLOR_TEXTO)
            ]
            self.renderizar_texto_mixto(self.pantalla, partes_l3, rect_explicacion.x + 25, rect_explicacion.y + 80)

        # --- SECCIÓ DEL BOTÓ ---
        color_btn = COLOR_BOTON_HOVER if self.rect_boton.collidepoint(pos_raton) else COLOR_BOTON
        pygame.draw.rect(self.pantalla, color_btn, self.rect_boton, border_radius=14)
        pygame.draw.rect(self.pantalla, COLOR_TEXTO, self.rect_boton, 2, border_radius=14)

        texto_boton = "Següent Pas" if self.paso_explicacion < 3 else "¡Canviar Número!"
        txt_btn = fuente_boton.render(texto_boton, True, (255, 255, 255))
        txt_rect = txt_btn.get_rect(center=self.rect_boton.center)
        self.pantalla.blit(txt_btn, txt_rect)

        # Reescalar la superfície virtual a la finestra real centrada
        self.ventana.fill(COLOR_FONDO)
        superficie_escalada = pygame.transform.smoothscale(self.pantalla, (self.area_render.width, self.area_render.height))
        self.ventana.blit(superficie_escalada, self.area_render.topleft)

        w_real, h_real = self.ventana.get_size()
        txt_credits = fuente_credits.render(f"{VERSIO_CONCEPTE_UDC} · {AUTORA}", True, COLOR_TEXTO)
        self.ventana.blit(txt_credits, txt_credits.get_rect(right=w_real - 25, bottom=h_real - 10))

        pygame.display.flip()

    def executar(self) -> bool:
        """Executa el bucle intern de l'aplicació. Retorna True quan cal tornar al menú de Primària."""
        while True:
            self.reloj.tick(60)
            continuar = self.procesar_eventos()
            if continuar is False:
                return True  # Torna al menú de subtipus de Primària
            self.renderizar()
