# 🏫 IA-Daina: Generador de Suport Escolar (Offline)

Aplicació educativa interactiva desenvolupada en **Python** i **Pygame (`pygame-ce`)** dissenyada específicament per a entorns escolars i pissarres digitals tàctils. Funciona de manera 100% autònoma (*offline*) i compta amb una arquitectura Model-Vista (MVC) modular dividida per etapes educatives (Infantil, Primària, ESO i Batxillerat).

---

## 📂 Estructura del Projecte

El projecte està organitzat sota una estructura neta i modular seguint el patró MVC:

```text
iaDaina/
├── Batxillerat/
│   ├── Matematiques/
│   │   ├── Derivades/
│   │   │   ├── __init__.py
│   │   │   ├── derivades.py
│   │   │   ├── diccionariDerivades.py
│   │   │   └── grafics_derivades.py
│   │   ├── Integrals/
│   │   │   ├── __init__.py
│   │   │   ├── integrals.py
│   │   │   ├── diccionariIntegrals.py
│   │   │   └── grafics_integrals.py
│   │   └── __init__.py
│   ├── __init__.py
│   └── exercicisBatxillerat.py
├── ESO/
│   ├── Llengua/
│   │   ├── AnalisisSintactic/
│   │   │   ├── __init__.py
│   │   │   ├── analisisSintactic.py
│   │   │   ├── diccionariAnalisisSintactic.py
│   │   │   └── grafics_analisisSintactic.py
│   │   └── __init__.py
│   ├── Matematiques/
│   │   ├── Equacions/
│   │   │   ├── __init__.py
│   │   │   ├── equacions.py
│   │   │   ├── diccionariEquacions.py
│   │   │   └── grafics_equacions.py
│   │   ├── Polinomis/
│   │   │   ├── __init__.py
│   │   │   ├── polinomis.py
│   │   │   ├── diccionariPolinomis.py
│   │   │   └── grafics_polinomis.py
│   │   ├── Sistemes/
│   │   │   ├── __init__.py
│   │   │   ├── sistemes.py
│   │   │   ├── diccionariSistemes.py
│   │   │   └── grafics_sistemes.py
│   │   └── __init__.py
│   ├── __init__.py
│   └── exercicisESO.py
├── Infantil/
│   ├── Dibuix/
│   │   ├── __init__.py
│   │   ├── dibuix.py
│   │   └── grafics_dibuix.py
│   ├── Lectoescriptura/
│   │   ├── __init__.py
│   │   ├── nombreslletres.py
│   │   └── grafics_nombreslletres.py
│   ├── __init__.py
│   └── exercicisInfantil.py
├── Primaria/
│   ├── Llengua/
│   │   ├── Accentuacio/
│   │   │   ├── Diacritica/
│   │   │   │   ├── __init__.py
│   │   │   │   ├── diacritics.py
│   │   │   │   ├── diccionari_diacritics.py
│   │   │   │   └── grafics_diacritics.py
│   │   │   ├── Paraules/
│   │   │   │   ├── __init__.py
│   │   │   │   ├── accentuacio.py
│   │   │   │   ├── diccionari.py
│   │   │   │   └── grafics_accentuacio.py
│   │   │   └── __init__.py
│   │   └── __init__.py
│   ├── DiftongsHiats/
│   │   ├── __init__.py
│   │   ├── diftongshiat.py
│   │   ├── diccionaridiftongshiat.py
│   │   └── grafics_diftongshiat.py
│   ├── DUC/
│   │   ├── __init__.py
│   │   ├── DUC.py
│   │   └── grafics_DUC.py
│   ├── Matematiques/
│   │   ├── ConcepteUDC/
│   │   │   ├── __init__.py
│   │   │   ├── concepteUDC2.py
│   │   │   └── grafics_concepteUDC2.py
│   │   ├── Descomposicio/
│   │   │   ├── __init__.py
│   │   │   ├── descomposicio.py
│   │   │   ├── diccionariDescomposicio.py
│   │   │   └── grafics_descomposicio.py
│   │   ├── mcmMcd/
│   │   │   ├── __init__.py
│   │   │   ├── mcmMcd.py
│   │   │   ├── diccionarimcmMcd.py
│   │   │   └── grafics_mcmMcd.py
│   │   ├── Operacions/
│   │   │   ├── Fraccions/
│   │   │   │   ├── Sumes/
│   │   │   │   │   ├── __init__.py
│   │   │   │   │   ├── sumaFraccio.py
│   │   │   │   │   ├── diccionariSumaFraccio.py
│   │   │   │   │   └── grafics_sumaFraccio.py
│   │   │   │   ├── Restes/
│   │   │   │   │   ├── __init__.py
│   │   │   │   │   ├── restaFraccio.py
│   │   │   │   │   ├── diccionariRestaFraccio.py
│   │   │   │   │   └── grafics_restaFraccio.py
│   │   │   │   ├── Multiplicacions/
│   │   │   │   │   ├── __init__.py
│   │   │   │   │   ├── multiplicaFraccio.py
│   │   │   │   │   ├── diccionariMultiplicaFraccio.py
│   │   │   │   │   └── grafics_multiplicaFraccio.py
│   │   │   │   └── Divisions/
│   │   │   │       ├── __init__.py
│   │   │   │       ├── divisioFraccio.py
│   │   │   │       ├── diccionariDivisioFraccio.py
│   │   │   │       └── grafics_divisioFraccio.py
│   │   │   └── Nombres/
│   │   │       ├── Sumes/
│   │   │       │   ├── __init__.py
│   │   │       │   ├── sumes_portades.py
│   │   │       │   └── grafics_sumes.py
│   │   │       ├── Restes/
│   │   │       │   ├── __init__.py
│   │   │       │   ├── resta_portades.py
│   │   │       │   └── grafics_restes.py
│   │   │       ├── Multiplicacions/
│   │   │       │   ├── __init__.py
│   │   │       │   ├── multiplicacio.py
│   │   │       │   ├── diccionarimultiplicacio.py
│   │   │       │   └── grafics_multiplicacio.py
│   │   │       └── Divisions/
│   │   │           ├── __init__.py
│   │   │           ├── divisio.py
│   │   │           ├── diccionaridivisio.py
│   │   │           └── grafics_divisio.py
│   │   └── __init__.py
│   ├── __init__.py
│   └── exercicisPrimaria.py
├── esquemaiaDaina.py
├── grafics_iaDaina.py
├── iaDaina.py
├── iaReglesDaina.py
├── versio_iaDaina.py
└── README.md
```

### 🧸 Educació Infantil

- **Infantil/Dibuix/**: Aplicació interactiva de dibuix lliure amb animació procedimental intel·ligent. Classifica automàticament els traços (onades, personatges caminant com lletres/figures amb rebot i pas sincronitzat, mans que saluden o figures geomètriques) i els dóna vida amb partícules. Està composta per `dibuix.py` i `grafics_dibuix.py`.
- **Infantil/Lectoescriptura/**: Aplicació interactiva perquè l'alumnat practiqui l'escriptura de nombres (0-9) i lletres (majúscules i minúscules) a la pissarra digital: primer es mostra una animació de com es traça l'element i després l'infant el resegueix amb el dit. Està composta per `nombreslletres.py` (control del joc i estats) i `grafics_nombreslletres.py` (vista Pygame).
- **Infantil/exercicisInfantil.py**: Punt d'entrada de les activitats d'Infantil (Dibuix animat i Lectoescriptura).

### 🎒 Educació Primària

En entrar a l'etapa de Primària, la navegació es fa mitjançant menús en cascada: primer se selecciona **Llengua** o **Matemàtiques**; dins de Matemàtiques, l'opció **Operacions** obre al seu torn un submenú per triar entre **Fraccions** i **Nombres**, i finalment entre **Sumes**, **Restes**, **Multiplicacions** i **Divisions**.

- **Primaria/Matematiques/Operacions/Nombres/Sumes/**: Aplicació interactiva per practicar la suma amb portades amb nombres de tres xifres: mostra columna per columna (unitats, decenes i centenes) la suma de les xifres, l'animació de la portada cap a la columna següent i el resultat final. Està composta per `sumes_portades.py` (model i fases) i `grafics_sumes.py` (vista Pygame).
- **Primaria/Matematiques/Operacions/Nombres/Restes/**: Aplicació interactiva per practicar la resta amb portades (mètode de compensació) amb nombres de tres xifres: mostra columna per columna (centenes, decenes i unitats) com s'afegeix l'1 a la xifra de dalt, l'animació de la portada cap a la columna següent i la suma a la xifra de sota. Està composta per `resta_portades.py` (model i fases) i `grafics_restes.py` (vista Pygame).
- **Primaria/Matematiques/Operacions/Nombres/Multiplicacions/**: Aplicació interactiva per practicar les multiplicacions amb portades, amb tres modalitats (multiplicador d'1, 2 o 3 xifres): mostra la disposició vertical, la visualització gràfica de les portades i l'explicació pas a pas de cada producte parcial. Està composta per `multiplicacio.py` (control del joc i estats), `diccionarimultiplicacio.py` (lògica matemàtica) i `grafics_multiplicacio.py` (vista Pygame).
- **Primaria/Matematiques/Operacions/Nombres/Divisions/**: Aplicació interactiva per practicar les divisions pas a pas amb el mètode de la caixa, amb tres modalitats (divisor d'1, 2 o 3 xifres): mostra com es baixa cada xifra, l'explicació textual sincronitzada i la prova de la divisió. Està composta per `divisio.py` (control del joc i estats), `diccionaridivisio.py` (lògica matemàtica) i `grafics_divisio.py` (vista Pygame).
- **Primaria/Matematiques/Operacions/Fraccions/Sumes/**: Aplicació interactiva per practicar la suma de fraccions, amb dues modalitats: mateix denominador i denominadors diferents (amb càlcul previ de l'm.c.m.). Mostra pas a pas la suma dels numeradors i, a continuació, la reducció de la fracció mitjançant la descomposició en factors primers i el càlcul del M.C.D. Està composta per `sumaFraccio.py` (control del joc i estats), `diccionariSumaFraccio.py` (lògica matemàtica) i `grafics_sumaFraccio.py` (vista Pygame).
- **Primaria/Matematiques/Operacions/Fraccions/Restes/**: Aplicació interactiva per practicar la resta de fraccions, amb dues modalitats: mateix denominador i denominadors diferents (amb càlcul previ de l'm.c.m.). Mostra pas a pas la resta dels numeradors i, a continuació, la reducció de la fracció mitjançant la descomposició en factors primers i el càlcul del M.C.D. Està composta per `restaFraccio.py` (control del joc i estats), `diccionariRestaFraccio.py` (lògica matemàtica) i `grafics_restaFraccio.py` (vista Pygame).
- **Primaria/Matematiques/Operacions/Fraccions/Multiplicacions/**: Aplicació interactiva per practicar la multiplicació de fraccions: mostra pas a pas la multiplicació dels numeradors i dels denominadors i, a continuació, la reducció de la fracció mitjançant la descomposició en factors primers i el càlcul del M.C.D. Està composta per `multiplicaFraccio.py` (control del joc i estats), `diccionariMultiplicaFraccio.py` (lògica matemàtica) i `grafics_multiplicaFraccio.py` (vista Pygame).
- **Primaria/Matematiques/Operacions/Fraccions/Divisions/**: Aplicació interactiva per practicar la divisió de fraccions: mostra pas a pas el càlcul del numerador i el denominador del resultat (multiplicació en creu) i, a continuació, la reducció de la fracció mitjançant la descomposició en factors primers i el càlcul del M.C.D. Està composta per `divisioFraccio.py` (control del joc i estats), `diccionariDivisioFraccio.py` (lògica matemàtica) i `grafics_divisioFraccio.py` (vista Pygame).
- **Primaria/Matematiques/ConcepteUDC/**: Aplicació interactiva per treballar el concepte d'Unitats, Desenes i Centenes amb blocs de base 10 i explicacions pedagògiques progressives. Està composta per `concepteUDC2.py` (model) i `grafics_concepteUDC2.py` (vista Pygame).
- **Primaria/Matematiques/Descomposicio/**: Aplicació interactiva amb teoria dels nombres primers i de la descomposició factorial, i una zona d'exercicis que mostra pas a pas la divisió d'un número fins arribar a la seva expressió en producte de potències de factors primers. Està composta per `descomposicio.py` (control del joc i estats), `diccionariDescomposicio.py` (teoria i càlculs) i `grafics_descomposicio.py` (vista Pygame).
- **Primaria/Matematiques/mcmMcd/**: Aplicació interactiva amb teoria del Mínim Comú Múltiple (m.c.m.) i el Màxim Comú Divisor (M.C.D.), amb factorització en ratlla vertical, i una zona d'exercicis que calcula pas a pas el m.c.m. i el M.C.D. de dos números. Està composta per `mcmMcd.py` (control del joc i estats), `diccionarimcmMcd.py` (teoria i càlculs) i `grafics_mcmMcd.py` (vista Pygame).
- **Primaria/Llengua/Accentuacio/Diacritica/**: Aplicació interactiva per repassar els 15 parells d'accents diacrítics en català (bé/be, mà/ma, què/que...), amb targetes comparatives, categoria gramatical, significat i exemples amb ressaltat intel·ligent de la paraula dins la frase. Està composta per `diacritics.py` (model), `diccionari_diacritics.py` (banc de dades) i `grafics_diacritics.py` (vista Pygame).
- **Primaria/Llengua/Accentuacio/Paraules/**: Aplicació interactiva amb dues seccions: consulta de les normes d'accentuació (agudes, planes i esdrúixoles) amb exemples visuals per síl·labes, i un Mode Joc de pràctica on l'alumnat ha de deduir si una paraula porta accent. Està composta per `accentuacio.py` (model), `diccionari.py` (banc de normes i paraules) i `grafics_accentuacio.py` (vista Pygame).
- **Primaria/Llengua/DiftongsHiats/**: Aplicació interactiva amb un menú de tres seccions: teoria dels diftongs (creixents i decreixents), teoria dels hiats amb exemples, i una zona d'exercicis on l'alumnat ha d'identificar el fenomen d'una paraula i separar-la en síl·labes. Està composta per `diftongshiat.py` (control del joc i estats), `diccionaridiftongshiat.py` (banc de teoria i exercicis) i `grafics_diftongshiat.py` (vista Pygame).
- **Primaria/Llengua/DUC/**: Aplicació interactiva per aprendre la regla pnemotècnica del DUC (Desenes, Unitats, Centenes), que revela progressivament les xifres d'un número i com s'escriu en lletres en català. Està composta per `DUC.py` (model) i `grafics_DUC.py` (vista Pygame).

### 📐 Educació Secundària Obligatòria (ESO)

En entrar a l'etapa d'ESO, la navegació també és en cascada: primer se selecciona **Llengua** o **Matemàtiques**; dins de Llengua hi ha **Sintaxi** i dins de Matemàtiques hi ha **Equacions**, **Polinomis** i **Sistemes**. S'hi aniran afegint noves apps.

- **ESO/exercicisESO.py**: Punt d'entrada de les activitats d'ESO (enllaça les apps de Sintaxi, Equacions, Polinomis i Sistemes).
- **ESO/Llengua/AnalisisSintactic/**: Aplicació interactiva d'anàlisi sintàctica en català amb dos nivells (fàcil i difícil): construeix pas a pas l'arbre sintàctic descendent d'una frase (categories morfològiques, determinants, complements, subjecte i predicat) i en genera de noves aleatòriament. Està composta per `analisisSintactic.py` (control del joc i estats), `diccionariAnalisisSintactic.py` (banc de frases i lògica) i `grafics_analisisSintactic.py` (vista Pygame).
- **ESO/Matematiques/Equacions/**: Aplicació interactiva per resoldre equacions de 1r i 2n grau pas a pas, amb dues modalitats (1r grau i 2n grau, amb recordatori visual de la fórmula) i generació d'exercicis nous. Està composta per `equacions.py` (control del joc i estats), `diccionariEquacions.py` (lògica matemàtica i passos) i `grafics_equacions.py` (vista Pygame).
- **ESO/Matematiques/Polinomis/**: Aplicació interactiva d'operacions amb polinomis, amb quatre modalitats (sumes, restes, multiplicacions i divisions): mostra cada operació pas a pas amb notació de superíndex (x², x³...) i, a la divisió, la prova (multiplicació vertical i suma del residu). Està composta per `polinomis.py` (control del joc i estats), `diccionariPolinomis.py` (lògica matemàtica i passos) i `grafics_polinomis.py` (vista Pygame).
- **ESO/Matematiques/Sistemes/**: Aplicació interactiva per resoldre sistemes d'equacions amb 2 incògnites en una sola pantalla: es pot triar el mètode (substitució, igualació o reducció) i es veu la resolució pas a pas en una pissarra amb fraccions verticals i un panell d'explicació, amb generació de sistemes nous. Està composta per `sistemes.py` (control del joc i estats), `diccionariSistemes.py` (lògica matemàtica i passos) i `grafics_sistemes.py` (vista Pygame).

### 🎓 Batxillerat

En entrar a l'etapa de Batxillerat, la navegació també és en cascada: primer se selecciona **Matemàtiques** i, dins, **Derivades** o **Integrals**.

- **Batxillerat/exercicisBatxillerat.py**: Punt d'entrada de les activitats de Batxillerat (enllaça les apps de Derivades i Integrals).
- **Batxillerat/Matematiques/Derivades/**: Aplicació interactiva de derivades pas a pas, amb tres nivells (fàcil, intermig i difícil: des de potències i polinomis fins a la regla de la cadena, quocients i exponencials). Mostra superíndexs i fraccions verticals reals, avança la resolució amb 'Pas següent' i genera funcions noves. Està composta per `derivades.py` (control del joc i estats), `diccionariDerivades.py` (lògica matemàtica i passos) i `grafics_derivades.py` (vista Pygame).
- **Batxillerat/Matematiques/Integrals/**: Aplicació interactiva d'integrals pas a pas, amb la mateixa estructura de tres nivells (fàcil, intermig i difícil), superíndexs i fraccions verticals, i generació d'integrals noves. Està composta per `integrals.py` (control del joc i estats), `diccionariIntegrals.py` (lògica matemàtica i passos) i `grafics_integrals.py` (vista Pygame).

---

## ⚙️ Requisits del Sistema i Instal·lació

Abans de començar, necessites tenir instal·lat **Python** al teu ordinador.

### 1. Instal·lació de Python

### 🪟 Windows Installation

1. Ves a la web oficial de [Python](https://www.python.org/downloads/) i descarrega l'última versió recomanada.
2. Durant la instal·lació, **marca obligatòriament la casella** *"Add Python to PATH"* abans de clicar a *Install Now*.

#### 🍎 macOS Installation

1. Pots instal·lar Python des del web oficial o mitjançant [Homebrew](https://brew.sh/):

   ```bash
   brew install python
   ```

---

### 2. Instal·lació de la llibreria Pygame

Un cop tinguis Python instal·lat, obre la teva terminal i instal·la la versió compatible de Pygame (`pygame-ce`):

### 🪟 Windows (System Installation)

```cmd
pip install pygame-ce
```

#### 🍎 macOS

```bash
pip3 install pygame-ce
```

---

## ▶️ Com executar l'aplicació

Per posar en marxa el programa complet en mode d'escriptori a pantalla completa:

1. Situa't amb la terminal dins de la carpeta arrel del projecte (`iaDaina`).
2. Executa el fitxer principal del controlador:

### 🪟 Windows

```cmd
python iaDaina.py
```

#### 🍎 macOS / Linux

```bash
python3 iaDaina.py
```

## ⌨️ Dreceres de teclat

### Dreceres generals

Funcionen a tota l'aplicació, des del menú principal i dins de qualsevol programa.

| Tecla | Funció |
|-------|--------|
| **F11** | Alterna entre el mode de pantalla completa i el mode finestra. |
| **ESC** | Tanca completament l'aplicació des de qualsevol pantalla. |

### Dreceres per aplicació

#### Infantil

| Aplicació | Tecla | Funció |
|-----------|-------|--------|
| Dibuix animat | **Ctrl + Z** | Desfà l'últim traç. |
| Dibuix animat | **Ctrl + Y** | Refà el traç desfet. |
| Lectoescriptura | **Lletra o número** | Escriu l'element (lletra o nombre) que s'ha de resseguir (només a la pantalla d'especificar element). |
| Lectoescriptura | **Retrocés** | Esborra l'element escrit. |
| Lectoescriptura | **Intro** | Confirma l'element i inicia l'animació. |

#### Primària

| Aplicació | Tecla | Funció |
|-----------|-------|--------|
| Diacrítics | **←** / **→** | Norma anterior / següent. |
| Paraules (accentuació) | **←** / **→** | Norma anterior / següent (mode normes). |
| Diftongs i hiats | **Text** | Escriu la separació en síl·labes. |
| Diftongs i hiats | **Retrocés** | Esborra l'últim caràcter. |
| Diftongs i hiats | **Intro** | Valida la resposta; un cop corregida, carrega un exercici nou. |
| Regla DUC | **Espai** / **Intro** | Avança al pas següent. |
| Regla DUC | **→** / **N** | Genera un nombre nou. |
| Concepte UDC | **Espai** / **Intro** | Avança al pas següent o al nombre nou. |
| Descomposició factorial, MCM i MCD, Fraccions (sumes, restes, multiplicacions i divisions), Nombres (sumes, restes, multiplicacions i divisions) | **Espai** / **Intro** | Avança al pas següent. |
| Descomposició factorial, MCM i MCD, Fraccions (sumes, restes, multiplicacions i divisions), Nombres (sumes, restes, multiplicacions i divisions) | **N** | Genera un exercici nou. |

#### ESO

| Aplicació | Tecla | Funció |
|-----------|-------|--------|
| Sintaxi (menú) | **1** / **2** | Inicia el nivell fàcil / difícil. |
| Sintaxi (exercici) | **Espai** / **Intro** | Avança al pas següent. |
| Sintaxi (exercici) | **N** | Carrega una frase nova. |
| Sintaxi (exercici) | **Retrocés** | Torna al menú de nivells. |
| Equacions | **Espai** / **Intro** | Avança al pas següent. |
| Equacions | **N** | Genera una equació nova. |
| Polinomis (menú) | **1** / **2** / **3** / **4** | Inicia la suma / resta / multiplicació / divisió. |
| Polinomis (exercici) | **Espai** / **Intro** | Avança al pas següent. |
| Polinomis (exercici) | **N** | Genera un exercici nou. |
| Polinomis (exercici) | **Retrocés** | Torna al menú d'operacions. |
| Sistemes | **1** / **2** / **3** | Canvia el mètode: substitució / igualació / reducció. |
| Sistemes | **Espai** / **Intro** | Avança al pas següent. |
| Sistemes | **N** | Genera un sistema nou. |

#### Batxillerat

| Aplicació | Tecla | Funció |
|-----------|-------|--------|
| Derivades i Integrals (menú) | **1** / **2** / **3** | Inicia el nivell fàcil / intermig / difícil. |
| Derivades i Integrals (exercici) | **Espai** / **Intro** | Avança al pas següent. |
| Derivades i Integrals (exercici) | **N** | Genera una funció (o integral) nova. |
| Derivades i Integrals (exercici) | **Retrocés** | Torna al menú de nivells. |

> Allà on s'indica **Intro**, també funciona la tecla Intro del teclat numèric (excepte a Concepte UDC, Regla DUC, Sumes i Restes de nombres). A Integrals, al menú de nivells també es poden fer servir les xifres 1, 2 i 3 del teclat numèric.

---

## 📦 Generació d'Executables (.exe / .app)

Si vols convertir el programa en un fitxer executable independent (perquè s'obri fent doble clic sense necessitat de tenir Python instal·lat), pots emprar **PyInstaller**.

### 1. Instal·lar PyInstaller

- **Windows:**

  ```cmd
  pip install pyinstaller
  ```

- **macOS:**

  ```bash
  pip3 install pyinstaller
  ```

---

### 2. Crear l'executable

Situa't a la carpeta arrel del projecte i executa la comanda següent:

```bash
pyinstaller --noconsole --onefile iaDaina.py
```

> **Nota:** L'opció `--noconsole` amaga la finestra negra de la terminal de comandes, i `--onefile` empaqueta tot el projecte (incloent subcarpetes i recursos) en un únic fitxer executable autònom ubicat a la carpeta **`dist/`**.
