import math
import streamlit as st

st.set_page_config(page_title='Calculadora de tamaño muestral', layout='wide', initial_sidebar_state='collapsed')

st.markdown('''<style>
:root {color-scheme: light;}
.stApp {background:#F6F0E7; color:#302B27;}
[data-testid="stHeader"] {background:transparent; height:2rem;}
.block-container {max-width:850px; padding:2rem 1.5rem 1rem;}
[data-testid="stVerticalBlock"] {gap:.35rem;}
.stApp p, .stApp label {color:#302B27;}
.editorial-top {border-top:4px solid #A34D32; display:flex; justify-content:space-between; padding-top:8px; font-size:11px; letter-spacing:1px; color:#A34D32;}
.editorial-title {font-family:Georgia,serif; font-size:clamp(25px,4vw,39px); font-weight:400; line-height:1.15; margin:8px 0; color:#302B27;}
.editorial-sub {font-size:13px; line-height:1.45; color:#655D55;}
.rule {border-top:1px solid #DCD0C2; margin:1px 0;}
.rule-dark {border-top:1px solid #302B27; margin:6px 0;}
.rule-accent {border-top:2px solid #A34D32; margin:6px 0;}
.field-label {font-size:14px; padding:8px 0; color:#302B27;}
[data-testid="stNumberInput"] input {color:#302B27; background:#FFFBF5; font-size:14px;}
[data-testid="stNumberInput"] button {background:#FFFBF5; color:#A34D32;}
[data-baseweb="input"] {border-radius:0!important; border-color:#DCD0C2!important; background:#FFFBF5!important;}
.stDownloadButton button, .stPopover button {border-radius:0; border:1px solid #A34D32; background:transparent; color:#A34D32; min-height:32px;}
.stDownloadButton button p, .stPopover button p {color:#A34D32; font-size:13px;}
.result-label {font-size:11px; letter-spacing:.8px; color:#A34D32; font-weight:600;}
.result-number {font-family:Georgia,serif; font-size:clamp(36px,7vw,72px); line-height:1.05; color:#A34D32; overflow-wrap:anywhere;}
.result-unit {font-size:13px; color:#655D55;}
.result-detail {display:flex; justify-content:space-between; font-size:13px; padding:4px 0; color:#655D55;}
.author {font-size:13px; font-weight:600; color:#302B27;}
.credit {font-size:11px; color:#655D55;}
.profile-links {font-size:12px; padding-top:6px;}
.profile-links a {color:#A34D32!important; margin-right:12px;}
@media(max-width:640px) {.block-container {padding:2rem 1rem 1rem;} .field-label {padding:2px 0;}}
</style>''', unsafe_allow_html=True)

st.markdown('''<div class="editorial-top"><span>METODOLOGÍA DE LA INVESTIGACIÓN</span><span>2026 · V. 1.0</span></div>
<div class="editorial-title" role="heading" aria-level="1">Calculadora de tamaño muestral</div>
<div class="editorial-sub">Estimación de proporciones en poblaciones finitas e infinitas.<br>Muestreo aleatorio simple · Aproximación normal.</div>
<div class="rule-dark"></div>''', unsafe_allow_html=True)

def fila(etiqueta):
    izquierda, derecha = st.columns([1, 1], vertical_alignment='center')
    izquierda.markdown(f'<div class="field-label">{etiqueta}</div>', unsafe_allow_html=True)
    return derecha

def linea(clase='rule'):
    st.markdown(f'<div class="{clase}"></div>', unsafe_allow_html=True)

def formato(valor, decimales=0):
    return f'{valor:,.{decimales}f}'.replace(',', '_').replace('.', ',').replace('_', '.')

with fila('Tipo de población'):
    tipo = st.radio('Tipo de población', ['Finita', 'Infinita'], horizontal=True, label_visibility='collapsed')
linea()
with fila('Tamaño poblacional'):
    poblacion = st.number_input('Tamaño poblacional', min_value=1, max_value=1000000000, value=1000, step=1, disabled=tipo=='Infinita', label_visibility='collapsed')
N = poblacion if tipo == 'Finita' else None
linea()
with fila('Nivel de confianza'):
    conf = st.radio('Nivel de confianza', [90,95,99], index=1, format_func=lambda x:f'{x}%', horizontal=True, label_visibility='collapsed')
linea()
with fila('Proporción esperada (%)'):
    p = st.number_input('Proporción esperada (%)', 0.01, 99.99, 50.0, step=0.1, format='%.2f', label_visibility='collapsed')
linea()
with fila('Margen de error (%)'):
    e = st.number_input('Margen de error (%)', 0.01, 99.99, 5.0, step=0.1, format='%.2f', label_visibility='collapsed')

k = {90:1.645,95:1.96,99:2.576}[conf]
a = k**2 * (p/100) * (1-p/100)
n = a/(e/100)**2 if N is None else N*a/((N-1)*(e/100)**2+a)
muestra = math.ceil(n)
fraccion = 'No aplica' if N is None else formato(100*muestra/N,2)+' %'
resultado = '\n'.join(['Calculadora de tamaño muestral', f'Población: {tipo}', f'Tamaño poblacional: {N if N is not None else "No aplica"}', f'Confianza: {conf}%', f'Valor crítico Z: {k}', f'Proporción esperada: {p}%', f'Margen de error: {e}%', f'Tamaño muestral: {muestra}', f'Fracción muestral: {fraccion}', 'Marcos Pascual Soler, PhD · Versión 1.0'])
linea('rule-accent')
izquierda, derecha = st.columns([1,1], vertical_alignment='center')
with izquierda:
    st.markdown(f'<div class="result-label">TAMAÑO MUESTRAL REQUERIDO</div><div class="result-number">{formato(muestra)}</div><div class="result-unit">Unidades muestrales</div>', unsafe_allow_html=True)
with derecha:
    st.markdown(f'<div class="result-detail"><span>Valor crítico Z</span><strong>{str(k).replace(".",",")}</strong></div><div class="result-detail"><span>Fracción muestral</span><strong>{fraccion}</strong></div>', unsafe_allow_html=True)
    st.download_button('Descargar resultados', resultado, 'resultado.txt', 'text/plain')
linea('rule-dark')
izquierda, centro, derecha = st.columns([2.4,1,1.5], vertical_alignment='center')
with izquierda:
    st.markdown('<div class="author">Marcos Pascual Soler, PhD</div><div class="credit">Desarrollo con apoyo de IA generativa (ChatGPT).</div>', unsafe_allow_html=True)
with centro:
    st.markdown('<div class="profile-links"><a href="https://orcid.org/0000-0001-7862-3855" target="_blank" rel="noopener noreferrer">ORCID</a><a href="https://www.linkedin.com/in/marcos-pascual-soler-phd-955bbb131/" target="_blank" rel="noopener noreferrer">LinkedIn</a></div>', unsafe_allow_html=True)
with derecha:
    with st.popover('Notas metodológicas'):
        st.markdown('**Fundamento estadístico**')
        st.write('Población infinita')
        st.latex(r'n=\frac{Z^2p(1-p)}{e^2}')
        st.write('Población finita')
        st.latex(r'n=\frac{NZ^2p(1-p)}{(N-1)e^2+Z^2p(1-p)}')
        st.caption('N: tamaño poblacional; Z: valor crítico; p: proporción esperada; e: margen de error absoluto. p y e se expresan como fracciones en las fórmulas. El resultado se redondea al entero superior.')
        st.markdown('**Limitaciones**')
        st.write('Muestreo aleatorio simple, estimación de una proporción y aproximación normal. No incluye ajustes por no respuesta, diseños complejos ni cálculos de potencia para contrastes de hipótesis. La aproximación puede ser inadecuada con proporciones extremas o muestras pequeñas.')
        st.markdown('**Referencias bibliográficas**\n\n- Cochran, W. G. (1977). *Sampling techniques* (3.ª ed.). John Wiley & Sons.\n- Lohr, S. L. (2021). *Sampling: Design and analysis* (3.ª ed.). Chapman & Hall/CRC.')
        st.markdown('**Declaración de uso de inteligencia artificial**')
        st.write('Para el desarrollo de esta herramienta se ha utilizado inteligencia artificial generativa (ChatGPT) como apoyo en la elaboración del código, la implementación de la interfaz interactiva y su adaptación a un entorno web. La responsabilidad sobre el contenido, la metodología estadística y la revisión de los resultados corresponde al autor.')
