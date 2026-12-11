
import streamlit as st
from itertools import product

# =========================================================
# CONFIGURACIÓN
# =========================================================

st.set_page_config(
    page_title="optimizate ñaño",
    layout="centered"
)

# =========================================================
# COLORES
# =========================================================

st.markdown("""
<style>

/* ATAQUE */
div[data-testid="stProgressBar"] div[role="progressbar"][aria-label="Ataque"] {
    background-color: orange !important;
}

/* PRECISION */
div[data-testid="stProgressBar"] div[role="progressbar"][aria-label="Precision"] {
    background-color: #ff9500 !important;
}

/* CRITICA */
div[data-testid="stProgressBar"] div[role="progressbar"][aria-label="Critica"] {
    background-color: red !important;
}

/* DAÑO CRITICO */
div[data-testid="stProgressBar"] div[role="progressbar"][aria-label="DañoCritico"] {
    background-color: #ff2b2b !important;
}

/* ARMADURA */
div[data-testid="stProgressBar"] div[role="progressbar"][aria-label="Armadura"] {
    background-color: gray !important;
}

/* ESQUIVA */
div[data-testid="stProgressBar"] div[role="progressbar"][aria-label="Esquiva"] {
    background-color: #8a8a8a !important;
}

/* SALUD */
div[data-testid="stProgressBar"] div[role="progressbar"][aria-label="Salud"] {
    background-color: darkgreen !important;
}

/* BOTIN */
div[data-testid="stProgressBar"] div[role="progressbar"][aria-label="Botin"] {
    background-color: limegreen !important;
}

/* HAMBRE */
div[data-testid="stProgressBar"] div[role="progressbar"][aria-label="Hambre"] {
    background-color: #7b1e3a !important;
}

/* ENERGIA */
div[data-testid="stProgressBar"] div[role="progressbar"][aria-label="Energia"] {
    background-color: navy !important;
}

/* PRODUCCION */
div[data-testid="stProgressBar"] div[role="progressbar"][aria-label="Produccion"] {
    background-color: gold !important;
}

/* GESTION */
div[data-testid="stProgressBar"] div[role="progressbar"][aria-label="Gestion"] {
    background-color: hotpink !important;
}

</style>
""", unsafe_allow_html=True)

# =========================================================
# TITULO
# =========================================================

st.title("🇪🇨 optimizate ñaño")
st.write("Sistema automático de builds para War Era")

# =========================================================
# ENTRADAS
# =========================================================

modo = st.selectbox(
    "Selecciona el modo",
    ["war", "eco"]
)

nivel_jugador = st.number_input(
    "Nivel del jugador",
    min_value=1,
    max_value=50,
    value=50,
    step=1
)

empresas_deseadas = st.number_input(
    "Cantidad de empresas",
    min_value=2,
    max_value=12,
    value=12,
    step=1
)

# =========================================================
# FUNCIONES GENERALES
# =========================================================

def costo_niveles(nivel):
    """Costo acumulado de mejorar una estadística."""
    return nivel * (nivel + 1) // 2


def copiar_build(stats):
    return {
        nombre: datos.copy()
        for nombre, datos in stats.items()
    }


# =========================================================
# BOTÓN PRINCIPAL
# =========================================================

if st.button("🇪🇨 CALCULAR BUILD", use_container_width=True):

    # =====================================================
    # PUNTOS DEL JUGADOR
    # =====================================================

    puntos_totales = nivel_jugador * 4

    # =====================================================
    # COSTO DE EMPRESAS
    # =====================================================

    niveles_empresas = empresas_deseadas - 2

    costo_empresas = costo_niveles(niveles_empresas)

    puntos = puntos_totales - costo_empresas

    # =====================================================
    # INFORMACIÓN
    # =====================================================

    st.subheader("📊 INFORMACIÓN")

    col1, col2 = st.columns(2)

    with col1:
        st.metric("Nivel", nivel_jugador)
        st.metric("Puntos totales", puntos_totales)

    with col2:
        st.metric("Empresas", empresas_deseadas)
        st.metric("Costo empresas", costo_empresas)

    st.write(f"**Puntos disponibles para estadísticas: {puntos}**")

    st.divider()

    # =====================================================
    # VALIDACIÓN
    # =====================================================

    if puntos < 0:

        st.error("No tienes suficientes puntos para esa cantidad de empresas.")

    elif puntos == 0:

        st.error("No quedan puntos disponibles para mejorar estadísticas.")

    else:

        puntos_iniciales = puntos

        # =================================================
        # ESTADÍSTICAS WAR
        # =================================================

        if modo == "war":

            stats = {

                "Ataque": {
                    "valor": 100,
                    "incremento": 25,
                    "maximo": 350,
                    "nivel": 0
                },

                "Precision": {
                    "valor": 50,
                    "incremento": 5,
                    "maximo": 85,
                    "nivel": 0
                },

                "Critica": {
                    "valor": 10,
                    "incremento": 5,
                    "maximo": 60,
                    "nivel": 0
                },

                "DañoCritico": {
                    "valor": 100,
                    "incremento": 20,
                    "maximo": 300,
                    "nivel": 0
                },

                "Armadura": {
                    "valor": 0,
                    "incremento": 6,
                    "maximo": 60,
                    "nivel": 0
                },

                "Esquiva": {
                    "valor": 0,
                    "incremento": 4,
                    "maximo": 40,
                    "nivel": 0
                },

                "Salud": {
                    "valor": 100,
                    "incremento": 10,
                    "maximo": 200,
                    "nivel": 0
                },

                "Botin": {
                    "valor": 5,
                    "incremento": 2,
                    "maximo": 25,
                    "nivel": 0
                },

                "Hambre": {
                    "valor": 4,
                    "incremento": 1,
                    "maximo": 14,
                    "nivel": 0
                }
            }

        # =================================================
        # ESTADÍSTICAS ECO
        # =================================================

        else:

            stats = {

                "Energia": {
                    "valor": 100,
                    "incremento": 10,
                    "maximo": 200,
                    "nivel": 0
                },

                "Produccion": {
                    "valor": 30,
                    "incremento": 3,
                    "maximo": 60,
                    "nivel": 0
                },

                "Gestion": {
                    "valor": 2,
                    "incremento": 2,
                    "maximo": 22,
                    "nivel": 0
                }
            }

        # =================================================
        # FUNCIÓN DE PUNTUACIÓN WAR
        # =================================================

        def calcular_war(build):

            ataque = build["Ataque"]["valor"]

            precision = (
                build["Precision"]["valor"] / 100
            )

            critica = (
                build["Critica"]["valor"] / 100
            )

            daño_critico = (
                build["DañoCritico"]["valor"] / 100
            )

            armadura = build["Armadura"]["valor"]
            esquiva = build["Esquiva"]["valor"]
            salud = build["Salud"]["valor"]

            botin = build["Botin"]["valor"]
            hambre = build["Hambre"]["valor"]

            # DAÑO OFENSIVO
            daño_base = ataque * precision * 0.95

            bonus_critico = (
                daño_base *
                critica *
                daño_critico
            )

            daño_total = (
                daño_base +
                bonus_critico
            )

            # DEFENSA
            defensa = (
                armadura * 2.9 +
                esquiva * 3.7 +
                salud * 1.2
            )

            # UTILIDAD
            utilidad = (
                botin * 10 +
                hambre * 14
            )

            # PRIORIDADES
            prioridad_precision = precision * 170

            prioridad_critica = critica * 145

            prioridad_salud = salud * 0.8

            prioridad_hambre = hambre * 10

            prioridad_botin = botin * 5

            # SINERGIA
            sinergia = (
                precision *
                critica *
                daño_critico *
                120
            )

            # EQUILIBRIO
            valores = [
                ataque / 3,
                precision * 100,
                critica * 100,
                daño_critico / 2,
                salud / 2
            ]

            diferencia = max(valores) - min(valores)

            penalizacion = diferencia * 0.7

            return (
                daño_total +
                defensa +
                utilidad +
                prioridad_precision +
                prioridad_critica +
                prioridad_salud +
                prioridad_hambre +
                prioridad_botin +
                sinergia -
                penalizacion
            )

        # =================================================
        # FUNCIÓN DE PUNTUACIÓN ECO
        # =================================================

        def calcular_eco(build):

            energia = build["Energia"]["valor"]

            produccion = build["Produccion"]["valor"]

            gestion = build["Gestion"]["valor"]

            # TRABAJOS POSIBLES
            trabajos_posibles = energia // 10

            # VALORES PRINCIPALES
            valor_energia = energia * 16

            valor_produccion = produccion * 11

            valor_gestion = gestion * 10

            # SINERGIA
            sinergia = (
                min(energia, produccion * 3) * 2
            )

            # BONUS DE GESTIÓN
            bonus_gestion = (
                gestion * produccion * 0.08
            )

            # BONUS POR TRABAJOS
            bonus_trabajos = (
                trabajos_posibles * 5
            )

            economia = (
                valor_energia +
                valor_produccion +
                valor_gestion +
                sinergia +
                bonus_gestion +
                bonus_trabajos
            )

            # BONUS POR EMPRESAS
            economia *= (
                1 + empresas_deseadas * 0.10
            )

            return economia

        # =================================================
        # OPTIMIZADOR WAR
        # =================================================

        if modo == "war":

            st.info("⚔️ Optimizando estadísticas de combate...")

            # ---------------------------------------------
            # PRIORIDAD DE HAMBRE
            # ---------------------------------------------

            # Primero intentamos alcanzar Hambre 8.
            # Esto consume 10 puntos en total.

            while stats["Hambre"]["nivel"] < 4:

                costo = stats["Hambre"]["nivel"] + 1

                if costo > puntos:
                    break

                stats["Hambre"]["nivel"] += 1

                stats["Hambre"]["valor"] += (
                    stats["Hambre"]["incremento"]
                )

                puntos -= costo

            # ---------------------------------------------
            # OPTIMIZADOR GREEDY
            # ---------------------------------------------

            while puntos > 0:

                mejor_stat = None

                mejor_ratio = float("-inf")

                actual = calcular_war(stats)

                for nombre, datos in stats.items():

                    if datos["valor"] >= datos["maximo"]:
                        continue

                    costo = datos["nivel"] + 1

                    if costo > puntos:
                        continue

                    temp = copiar_build(stats)

                    temp[nombre]["valor"] += (
                        datos["incremento"]
                    )

                    temp[nombre]["nivel"] += 1

                    nuevo = calcular_war(temp)

                    mejora = nuevo - actual

                    ratio = mejora / costo

                    if ratio > mejor_ratio:

                        mejor_ratio = ratio

                        mejor_stat = nombre

                if mejor_stat is None:
                    break

                costo = stats[mejor_stat]["nivel"] + 1

                stats[mejor_stat]["nivel"] += 1

                stats[mejor_stat]["valor"] += (
                    stats[mejor_stat]["incremento"]
                )

                puntos -= costo

            # ---------------------------------------------
            # APROVECHAR PUNTOS RESTANTES
            # ---------------------------------------------

            # Si quedan puntos, se intenta encontrar
            # cualquier mejora que pueda comprarse.

            while puntos > 0:

                opciones = []

                for nombre, datos in stats.items():

                    costo = datos["nivel"] + 1

                    if (
                        datos["valor"] < datos["maximo"]
                        and costo <= puntos
                    ):

                        opciones.append(nombre)

                if not opciones:
                    break

                # Elegir la mejora con mayor puntuación
                # por punto invertido.

                mejor_stat = max(
                    opciones,
                    key=lambda nombre: (
                        calcular_war(
                            {
                                **stats,
                                nombre: {
                                    **stats[nombre],
                                    "valor": (
                                        stats[nombre]["valor"] +
                                        stats[nombre]["incremento"]
                                    ),
                                    "nivel": stats[nombre]["nivel"] + 1
                                }
                            }
                        ) - calcular_war(stats)
                    ) / (stats[nombre]["nivel"] + 1)
                )

                costo = stats[mejor_stat]["nivel"] + 1

                stats[mejor_stat]["nivel"] += 1

                stats[mejor_stat]["valor"] += (
                    stats[mejor_stat]["incremento"]
                )

                puntos -= costo

        # =================================================
        # OPTIMIZADOR ECO
        # =================================================

        else:

            st.info("🏭 Optimizando economía y producción...")

            mejor_build = None

            mejor_puntuacion = float("-inf")

            menor_sobrante = float("inf")

            # Enumerar todas las combinaciones posibles
            # de niveles para las tres estadísticas.

            for nivel_energia, nivel_produccion, nivel_gestion in product(
                range(11),
                range(11),
                range(11)
            ):

                costo = (
                    costo_niveles(nivel_energia) +
                    costo_niveles(nivel_produccion) +
                    costo_niveles(nivel_gestion)
                )

                if costo > puntos:
                    continue

                sobrante = puntos - costo

                temp = copiar_build(stats)

                temp["Energia"]["nivel"] = nivel_energia

                temp["Energia"]["valor"] = (
                    100 + nivel_energia * 10
                )

                temp["Produccion"]["nivel"] = nivel_produccion

                temp["Produccion"]["valor"] = (
                    30 + nivel_produccion * 3
                )

                temp["Gestion"]["nivel"] = nivel_gestion

                temp["Gestion"]["valor"] = (
                    2 + nivel_gestion * 2
                )

                puntuacion = calcular_eco(temp)

                # Primero minimizar puntos sobrantes.
                # Después elegir la combinación de mayor puntuación.

                if sobrante < menor_sobrante:

                    menor_sobrante = sobrante

                    mejor_puntuacion = puntuacion

                    mejor_build = temp

                elif (
                    sobrante == menor_sobrante
                    and puntuacion > mejor_puntuacion
                ):

                    mejor_puntuacion = puntuacion

                    mejor_build = temp

            if mejor_build is not None:

                stats = mejor_build

                puntos = menor_sobrante

        # =================================================
        # RESULTADOS
        # =================================================

        puntos_utilizados = puntos_iniciales - puntos

        st.divider()

        st.subheader("🇪🇨 BUILD ÓPTIMA 🇪🇨")

        st.write(f"**Modo:** {modo.upper()}")

        st.write("---")

        for nombre, datos in stats.items():

            progreso = (
                datos["valor"] /
                datos["maximo"]
            )

            st.write(
                f"✅ **{nombre}:** "
                f"{datos['valor']} "
                f"(Nivel {datos['nivel']})"
            )

            st.progress(
                min(progreso, 1.0),
                text=nombre
            )

        # =================================================
        # RESUMEN DE PUNTOS
        # =================================================

        st.divider()

        st.subheader("💰 RESUMEN DE PUNTOS")

        col1, col2, col3 = st.columns(3)

        with col1:
            st.metric(
                "Disponibles",
                puntos_iniciales
            )

        with col2:
            st.metric(
                "Utilizados",
                puntos_utilizados
            )

        with col3:
            st.metric(
                "Sobrantes",
                puntos
            )

        if puntos == 0:

            st.success(
                "🔥 ¡Perfecto! Aprovechaste todos tus puntos."
            )

        elif puntos <= 3:

            st.success(
                f"Build optimizada. Solo sobraron {puntos} puntos."
            )

        else:

            st.warning(
                f"Quedaron {puntos} puntos sin utilizar porque "
                "no alcanzan para otra mejora disponible."
            )

# =========================================================
# FOOTER
# =========================================================

st.markdown("""
<hr style="border:1px solid #30363d; margin-top:40px;">

<div style="
text-align:center;
color:#8b949e;
font-size:14px;
padding:20px;
">

Developed by <b>Antonio Pluas</b><br>
War Era Ecuadorian company© 2026

</div>
""", unsafe_allow_html=True)
