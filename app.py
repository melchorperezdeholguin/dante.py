mejora este código como si fueras un game de profesional, hazlo adictivo y perfecto: mejora este código comonsi fueras un gamedev senior.

import streamlit as st
import random
import base64
import os
from pathlib import Path

# ======================================================================
#  EL PURGATORIO DE DANTE  ·  RPG de texto catequético
#  Versión 1.0
# ======================================================================

st.set_page_config(
    page_title="El Purgatorio de Dante",
    page_icon="🕊️",
    layout="centered",
    initial_sidebar_state="collapsed",
)

# ----------------------------------------------------------------------
#  CONFIGURACIÓN
# ----------------------------------------------------------------------
PREGUNTAS_POR_PARTIDA = 4
PURIFICACION_ACIERTO = 25
BONO_RACHA = 10
ESPERANZA_ACIERTO = 5
ESPERANZA_FALLO = 30

# ----------------------------------------------------------------------
#  ESTILO · luz de purgatorio, pergamino y fuego suave
# ----------------------------------------------------------------------
CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Cinzel:wght@400;600;700&family=EB+Garamond:ital,wght@0,400;0,500;1,400&display=swap');

.stApp {
    background-color: #0f0c14;
    background-image:
        radial-gradient(ellipse at 20% 10%, rgba(180, 120, 60, 0.18), transparent 55%),
        radial-gradient(ellipse at 80% 90%, rgba(90, 50, 120, 0.22), transparent 60%),
        linear-gradient(180deg, #1a1220 0%, #0c0810 100%);
}

.block-container {
    max-width: 860px;
    padding-top: 1.8rem;
    padding-bottom: 5rem !important;
}

h1, h2, h3 {
    font-family: 'Cinzel', Georgia, serif !important;
    color: #e8c97a !important;
    letter-spacing: 0.04em;
}

.pergamino {
    position: relative;
    background: linear-gradient(155deg, #221a28 0%, #1a1220 55%, #241c2e 100%);
    border: 1px solid #7a5c2e;
    border-radius: 6px;
    padding: 1.35rem 1.6rem 1.1rem 1.6rem;
    margin: 0.7rem 0;
    box-shadow:
        inset 0 0 80px rgba(0, 0, 0, 0.75),
        0 8px 28px rgba(0, 0, 0, 0.5);
}

.pergamino p {
    font-family: 'EB Garamond', Georgia, serif;
    font-size: 1.08rem;
    line-height: 1.8;
    color: #e8dcc8;
    text-align: justify;
    margin: 0.5rem 0;
}

.maestro { color: #f0d78a !important; font-style: italic; }

.firma {
    text-align: right;
    color: #b89a6a;
    font-size: 0.85rem;
    letter-spacing: 0.05em;
    margin-top: 0.8rem;
}

.adorno {
    display: block;
    text-align: center;
    color: #b89a6a;
    font-size: 1rem;
    letter-spacing: 0.4em;
    margin-bottom: 0.5rem;
}

.acierto {
    border-color: #4a7a5a;
    box-shadow: inset 0 0 70px rgba(30, 70, 40, 0.28), 0 6px 22px rgba(0,0,0,0.45);
}
.fallo {
    border-color: #7a3a4a;
    box-shadow: inset 0 0 70px rgba(70, 20, 30, 0.3), 0 6px 22px rgba(0,0,0,0.45);
}
.honor {
    border-color: #e0b95f;
    box-shadow: inset 0 0 80px rgba(120, 90, 20, 0.3), 0 0 30px rgba(224, 185, 95, 0.25);
}

.pregunta-titulo {
    font-family: 'Cinzel', Georgia, serif;
    font-size: 0.92rem;
    letter-spacing: 0.14em;
    text-transform: uppercase;
    color: #e0b95f;
    border-bottom: 1px solid #5a4220;
    padding-bottom: 0.4rem;
    margin-bottom: 0.85rem;
}

.pregunta-texto {
    font-family: 'EB Garamond', Georgia, serif;
    font-size: 1.14rem;
    line-height: 1.7;
    color: #eadcbf;
}

div.stButton > button {
    font-family: 'Cinzel', Georgia, serif;
    background: linear-gradient(180deg, #3b2a18 0%, #241a10 100%);
    border: 1px solid #8a6a33;
    color: #f0d59a;
    border-radius: 4px;
    padding: 0.65rem 1rem;
    letter-spacing: 0.04em;
    font-size: 0.98rem;
    transition: all 0.18s ease;
}
div.stButton > button:hover {
    background: linear-gradient(180deg, #5a421f 0%, #35240f 100%);
    border-color: #d9b45e;
    color: #fff3d0;
    box-shadow: 0 0 14px rgba(217, 180, 94, 0.3);
}

div[data-testid="stProgress"] {
    background: #1b1209;
    border: 1px solid #4a3619;
    border-radius: 999px;
    height: 16px;
    padding: 2px;
}
div[data-testid="stProgress"] div[role="progressbar"] {
    background: linear-gradient(90deg, #6d4f1c 0%, #e0b95f 100%) !important;
    border-radius: 999px !important;
}

.atributo {
    font-family: 'Cinzel', Georgia, serif;
    color: #c9a860;
    letter-spacing: 0.1em;
    font-size: 0.88rem;
    text-transform: uppercase;
}
.cifra {
    font-family: 'Cinzel', Georgia, serif;
    color: #f0d59a;
    font-size: 0.92rem;
}

.puntos {
    display: block;
    text-align: center;
    color: #e0b95f;
    font-size: 0.95rem;
    letter-spacing: 0.35em;
    margin: 0.1rem 0 0.3rem 0;
}

.racha {
    text-align: center;
    color: #f0d59a;
    font-family: 'Cinzel', Georgia, serif;
    letter-spacing: 0.2em;
    font-size: 0.78rem;
    margin: 0.15rem 0 0.35rem 0;
}

#MainMenu, footer, header { visibility: hidden; }
div[data-testid="stStatusWidget"] { display: none !important; }
</style>
"""
st.markdown(CSS, unsafe_allow_html=True)

# ----------------------------------------------------------------------
#  BANCO DE PREGUNTAS (basado en tu contenido + catecismo)
# ----------------------------------------------------------------------
PREGUNTAS = [
    {
        "id": "naturaleza",
        "categoria": "I · La naturaleza del Purgatorio",
        "pregunta": (
            "Virgilio se detiene en la primera terraza y te pregunta: "
            "«Dante, ¿qué es verdaderamente el Purgatorio?»"
        ),
        "opciones": [
            "Un tercer lugar eterno, distinto del cielo y del infierno.",
            "Una sala de espera aburrida donde las almas no progresan.",
            "La purificación de quienes ya aman a Dios, antes de entrar en el cielo.",
            "Un castigo eterno para los que dudaron de la fe.",
        ],
        "correcta": 2,
        "exito": "Virgilio asiente con gravedad: «Has comprendido. No es condena, sino misericordia que limpia».",
        "explicacion": (
            "El Purgatorio no es un destino final. Es el estado de purificación de las almas "
            "que murieron en gracia de Dios, pero aún necesitan ser limpiadas antes de ver Su rostro."
        ),
    },
    {
        "id": "pena",
        "categoria": "II · Las dos penas del pecado",
        "pregunta": (
            "Un alma te susurra: «El pecado deja dos marcas. ¿Cuál pagó Cristo en la cruz "
            "de modo que nadie más pueda sufrirla?»"
        ),
        "opciones": [
            "La pena temporal (las manchas que aún quedan).",
            "La pena eterna (el alejamiento definitivo de Dios).",
            "Ambas por completo, de modo que nadie sufre nunca más.",
            "Ninguna: cada uno debe pagar todo por sí mismo.",
        ],
        "correcta": 1,
        "exito": "El alma se ilumina: «Sí… la muerte eterna fue vencida. Nosotros solo purgamos lo temporal».",
        "explicacion": (
            "Jesús pagó la <em>pena eterna</em> (Romanos 6,23). La pena temporal —las consecuencias "
            "y manchas que aún quedan— se purifica aquí o en esta vida, para que el alma esté limpia."
        ),
    },
    {
        "id": "mateo",
        "categoria": "III · Las palabras de Jesús",
        "pregunta": (
            "Recuerdas las palabras del Señor: «No saldrás de allí hasta que pagues el último centavo» "
            "(Mt 5,25-26). ¿Qué significan en este monte?"
        ),
        "opciones": [
            "Que del infierno también se puede salir si se paga.",
            "Que hay una deuda que debe ser saldada antes de entrar en la gloria.",
            "Que Dios es cruel y exige un pago imposible.",
            "Que nadie puede salvarse, porque siempre falta algo.",
        ],
        "correcta": 1,
        "exito": "Una luz suave desciende: «El último centavo… no es venganza, es justicia que prepara el abrazo».",
        "explicacion": (
            "Jesús habla de una prisión de la que se sale una vez pagada la deuda. "
            "El Purgatorio no es el Infierno (de donde nadie sale), sino el lugar donde "
            "se completa lo que aún falta para la pureza del cielo."
        ),
    },
    {
        "id": "fuego",
        "categoria": "IV · El fuego de Pablo",
        "pregunta": (
            "San Pablo escribe: «Sufrirá pérdida, pero él se salvará, aunque así como por fuego» "
            "(1 Cor 3,15). ¿Qué le ocurre a quien construyó con materiales débiles pero creyó?"
        ),
        "opciones": [
            "Se pierde para siempre.",
            "Se salva, aunque su obra pase por el fuego.",
            "No le ocurre nada: la fe basta y el fuego no toca.",
            "Queda atrapado eternamente entre el cielo y el infierno.",
        ],
        "correcta": 1,
        "exito": "El fuego que te rodea ya no quema: purifica. Virgilio sonríe por primera vez.",
        "explicacion": (
            "La obra imperfecta se quema, pero la persona que tiene fundamento en Cristo "
            "se salva. El fuego del Purgatorio no destruye al alma: la limpia."
        ),
    },
]

# ----------------------------------------------------------------------
#  ESTADO
# ----------------------------------------------------------------------
DEFAULTS = {
    "pantalla": "inicio",
    "purificacion": 0,
    "esperanza": 100,
    "indice": 0,
    "resultado": None,
    "aciertos": 0,
    "fallos": 0,
    "racha": 0,
    "mejor_racha": 0,
    "partida": None,
    "historial": [],
}

for k, v in DEFAULTS.items():
    if k not in st.session_state:
        st.session_state[k] = v

def construir_partida():
    partida = []
    for p in random.sample(PREGUNTAS, min(PREGUNTAS_POR_PARTIDA, len(PREGUNTAS))):
        ops = list(p["opciones"])
        correcta_texto = ops[p["correcta"]]
        random.shuffle(ops)
        nueva_correcta = ops.index(correcta_texto)
        partida.append({**p, "opciones": ops, "correcta": nueva_correcta})
    return partida

if st.session_state["partida"] is None:
    st.session_state["partida"] = construir_partida()

def reiniciar():
    for k, v in DEFAULTS.items():
        st.session_state[k] = v
    st.session_state["historial"] = []
    st.session_state["partida"] = construir_partida()

def iniciar():
    st.session_state["pantalla"] = "ascension"

def responder(i):
    preg = st.session_state["partida"][st.session_state["indice"]]
    if i == preg["correcta"]:
        st.session_state["racha"] += 1
        st.session_state["mejor_racha"] = max(st.session_state["mejor_racha"], st.session_state["racha"])
        bono = BONO_RACHA if st.session_state["racha"] >= 2 else 0
        st.session_state["purificacion"] = min(100, st.session_state["purificacion"] + PURIFICACION_ACIERTO + bono)
        st.session_state["esperanza"] = min(100, st.session_state["esperanza"] + ESPERANZA_ACIERTO)
        st.session_state["aciertos"] += 1
        st.session_state["resultado"] = {
            "tipo": "acierto",
            "texto": preg["exito"],
            "explicacion": preg["explicacion"],
            "bono": bono,
            "racha": st.session_state["racha"],
        }
        st.session_state["historial"].append({"cat": preg["categoria"], "ok": True})
    else:
        st.session_state["racha"] = 0
        st.session_state["esperanza"] = max(0, st.session_state["esperanza"] - ESPERANZA_FALLO)
        st.session_state["fallos"] += 1
        st.session_state["resultado"] = {
            "tipo": "fallo",
            "elegido": preg["opciones"][i],
            "correcta": preg["opciones"][preg["correcta"]],
            "explicacion": preg["explicacion"],
        }
        st.session_state["historial"].append({"cat": preg["categoria"], "ok": False})

def siguiente():
    st.session_state["indice"] += 1
    st.session_state["resultado"] = None
    if (st.session_state["indice"] >= len(st.session_state["partida"])
            or st.session_state["esperanza"] <= 0):
        st.session_state["pantalla"] = "juicio"

# ----------------------------------------------------------------------
#  COMPONENTES
# ----------------------------------------------------------------------
def barra():
    c1, c2 = st.columns(2)
    with c1:
        st.markdown("<span class='atributo'>🕊️ Purificación</span>", unsafe_allow_html=True)
        st.progress(st.session_state["purificacion"] / 100)
        st.markdown(f"<div class='cifra'>{st.session_state['purificacion']} / 100</div>", unsafe_allow_html=True)
    with c2:
        st.markdown("<span class='atributo'>🌅 Esperanza</span>", unsafe_allow_html=True)
        st.progress(st.session_state["esperanza"] / 100)
        st.markdown(f"<div class='cifra'>{st.session_state['esperanza']} / 100</div>", unsafe_allow_html=True)

def render_inicio():
    st.markdown(
        "<div style='text-align:center; font-family:Cinzel,serif; font-size:0.78rem; "
        "letter-spacing:0.3em; color:#b89a6a; margin-bottom:0.3rem;'>"
        "MONTE DEL PURGATORIO · CANTO I</div>",
        unsafe_allow_html=True,
    )
    st.title("El Purgatorio de Dante")
    st.markdown(
        "<div style='text-align:center; color:#a08a63; letter-spacing:0.18em; "
        "font-size:0.82rem; margin-top:-0.5rem; margin-bottom:1.3rem;'>"
        "UN RPG DE TEXTO CATEQUÉTICO</div>",
        unsafe_allow_html=True,
    )

    st.markdown(
        """
        <div class="pergamino">
            <span class="adorno">❦</span>
            <p class="maestro">«Has dejado atrás el Infierno, Dante. Ahora el monte se alza ante ti.
            Las almas aquí no están condenadas: están siendo limpiadas.</p>
            <p class="maestro">Para volver al mundo de los vivos debes demostrar que comprendes
            la doctrina de la purificación. Falla, y las sombras te retendrán milenios.»</p>
            <p class="firma">— Virgilio, tu guía</p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.markdown(
        f"""
        <div class="pergamino">
            <p>Eres <strong>Dante Alighieri</strong>. Tu esperanza está intacta (100).
            Tu purificación aún es nula (0). Deberás atravesar <strong>{PREGUNTAS_POR_PARTIDA} terrazas</strong>.</p>
            <p style="color:#b89a6a; font-style:italic;">
            Cada acierto eleva tu alma. Cada error oscurece la esperanza.
            Solo quien alcanza la cumbre puede regresar.</p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.write("")
    if st.button("⚔  Comenzar la ascensión", use_container_width=True, type="primary"):
        iniciar()
        st.rerun()

def render_ascension():
    idx = st.session_state["indice"]
    partida = st.session_state["partida"]

    if idx >= len(partida):
        st.session_state["pantalla"] = "juicio"
        st.rerun()

    st.markdown(
        "<div style='text-align:center; font-family:Cinzel,serif; font-size:1.25rem; "
        "color:#e8c97a; letter-spacing:0.1em;'>LA ASCENSIÓN</div>"
        "<div style='text-align:center; color:#b89a6a; letter-spacing:0.2em; "
        "font-size:0.78rem; margin-top:0.25rem;'>DANTE · MONTE DEL PURGATORIO</div>",
        unsafe_allow_html=True,
    )

    st.write("")
    barra()

    total = len(partida)
    st.markdown(
        f"<p style='text-align:center; letter-spacing:0.22em; color:#a08a63; "
        f"font-size:0.8rem; margin-top:0.5rem;'>TERRAZA {idx + 1} DE {total}</p>",
        unsafe_allow_html=True,
    )

    marcado = "●" * (total - idx) + "○" * idx
    st.markdown(f"<span class='puntos'>{marcado}</span>", unsafe_allow_html=True)

    if st.session_state["racha"] >= 2:
        st.markdown(
            f"<div class='racha'>🔥 RACHA DE {st.session_state['racha']} · +{BONO_RACHA} PURIFICACIÓN</div>",
            unsafe_allow_html=True,
        )

    preg = partida[idx]

    if st.session_state["resultado"] is None:
        st.markdown(
            f"""
            <div class="pergamino">
                <span class="adorno">❦</span>
                <div class="pregunta-titulo">{preg['categoria']}</div>
                <div class="pregunta-texto">{preg['pregunta']}</div>
            </div>
            """,
            unsafe_allow_html=True,
        )
        st.write("")
        for i, op in enumerate(preg["opciones"]):
            if st.button(f"{'ABCD'[i]})  {op}", key=f"op_{idx}_{i}", use_container_width=True):
                responder(i)
                st.rerun()
    else:
        r = st.session_state["resultado"]
        if r["tipo"] == "acierto":
            extra = f" · Racha ×{r['racha']} (+{r['bono']})" if r["bono"] else ""
            st.markdown(
                f"""
                <div class="pergamino acierto">
                    <div class="pregunta-titulo" style="color:#9fe0a0; border-bottom-color:#3f6b3f;">
                        ✦ LA LUZ TE TOCA
                    </div>
                    <p style="color:#f0d59a;">{r['texto']}</p>
                    <p style="font-size:0.97rem; color:#cdbb96;">{r['explicacion']}</p>
                    <p class="firma">+{PURIFICACION_ACIERTO + r['bono']} Purificación · +{ESPERANZA_ACIERTO} Esperanza{extra}</p>
                </div>
                """,
                unsafe_allow_html=True,
            )
        else:
            st.markdown(
                f"""
                <div class="pergamino fallo">
                    <div class="pregunta-titulo" style="color:#e88a7a; border-bottom-color:#6b2f2f;">
                        ✖ LA SOMBRA SE ESPESA
                    </div>
                    <p style="color:#e3d3b4;">Elegiste: <em>{r['elegido']}</em></p>
                    <p style="color:#d9b45e; margin-top:0.5rem;">
                        <strong>La respuesta correcta:</strong> {r['correcta']}</p>
                    <p style="font-size:0.97rem; color:#cdbb96;">{r['explicacion']}</p>
                    <p class="firma">−{ESPERANZA_FALLO} Esperanza · Racha rota</p>
                </div>
                """,
                unsafe_allow_html=True,
            )

        st.write("")
        if st.session_state["esperanza"] <= 0 or st.session_state["indice"] + 1 >= total:
            label = "✦  Recibir el juicio de las estrellas"
        else:
            label = "➜ Subir a la siguiente terraza"
        if st.button(label, use_container_width=True, type="primary"):
            siguiente()
            st.rerun()

def render_juicio():
    pur = st.session_state["purificacion"]
    esp = st.session_state["esperanza"]
    aciertos = st.session_state["aciertos"]
    total = len(st.session_state["partida"])

    st.markdown(
        "<div style='text-align:center; font-family:Cinzel,serif; font-size:1.3rem; "
        "color:#e8c97a; letter-spacing:0.15em;'>EL JUICIO DE LAS ESTRELLAS</div>",
        unsafe_allow_html=True,
    )
    st.markdown(
        f"<div style='text-align:center; color:#b89a6a; letter-spacing:0.18em; "
        f"font-size:0.8rem; margin-bottom:1.1rem;'>"
        f"Purificación {pur} · Esperanza {esp} · Aciertos {aciertos}/{total}</div>",
        unsafe_allow_html=True,
    )

    barra()
    st.write("")

    if esp <= 0:
        titulo = "HAS QUEDADO ATRAPADO"
        mensaje = (
            "La esperanza se apagó. Las sombras del monte te envuelven. "
            "Virgilio baja la mirada: «No esta vez, Dante. Aquí permanecerás milenios, "
            "hasta que otra luz te alcance». El camino de regreso se cierra."
        )
        clase = "fallo"
        adorno = "✝"
    elif aciertos == total:
        titulo = "LIBERADO CON GLORIA"
        mensaje = (
            "Las estrellas descienden. Beatrice te espera al otro lado. "
            "Virgilio, con voz quebrada de alegría: «Has comprendido la misericordia que limpia. "
            "Vuelve al mundo de los vivos, poeta. Cuenta lo que has visto»."
        )
        clase = "acierto honor"
        adorno = "✠  ✦  ✠"
    elif pur >= 50:
        titulo = "PUEDES REGRESAR"
        mensaje = (
            "Has alcanzado la pureza suficiente. El velo se rasga. "
            "Puedes volver al mundo de los vivos, aunque aún quede camino por recorrer en el alma."
        )
        clase = "acierto"
        adorno = "❦"
    else:
        titulo = "AÚN NO"
        mensaje = (
            "La cumbre está lejos. Virgilio suspira: «Tu comprensión es incompleta. "
            "Debes volver a meditar las verdades del catecismo antes de intentar de nuevo la ascensión»."
        )
        clase = ""
        adorno = "❦"

    st.markdown(
        f"""
        <div class="pergamino {clase}">
            <span class="adorno">{adorno}</span>
            <div class="pregunta-titulo" style="text-align:center;">{titulo}</div>
            <p style="font-size:1.15rem; line-height:1.75; text-align:center; color:#f0d59a;">
                {mensaje}
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    # Actas
    if st.session_state["historial"]:
        filas = "".join(
            f"<p style='color:{'#9fe0a0' if h['ok'] else '#e88a7a'}; margin:0.15rem 0;'>"
            f"{'✔' if h['ok'] else '✘'} &nbsp;{h['cat']}</p>"
            for h in st.session_state["historial"]
        )
        st.markdown(
            f"""
            <div class="pergamino">
                <span class="adorno">❦</span>
                <div class="pregunta-titulo" style="text-align:center;">Actas de la ascensión</div>
                {filas}
            </div>
            """,
            unsafe_allow_html=True,
        )

    st.write("")
    if st.button("↻ Volver a intentar la ascensión", use_container_width=True, type="primary"):
        reiniciar()
        st.rerun()

# ----------------------------------------------------------------------
#  ENRUTADOR
# ----------------------------------------------------------------------
if st.session_state["pantalla"] == "inicio":
    render_inicio()
elif st.session_state["pantalla"] == "ascension":
    render_ascension()
else:
    render_juicio() 