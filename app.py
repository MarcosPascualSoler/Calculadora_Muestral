import math
import streamlit as st

st.set_page_config(page_title='Calculadora de tamaño muestral', page_icon='📊')
st.title('📊 Calculadora de tamaño muestral')
st.write('Estimación de proporciones en investigación científica.')
tipo = st.radio('Tipo de población', ['Finita', 'Infinita'], horizontal=True)
N = st.number_input('Tamaño de la población (N)', 1, 1000000000, 1000) if tipo == 'Finita' else None
conf = st.selectbox('Nivel de confianza', [90, 95, 99], index=1, format_func=lambda x: f'{x}%')
k = {90: 1.645, 95: 1.96, 99: 2.576}[conf]
p = st.number_input('Proporción esperada (%)', 0.01, 99.99, 50.0, step=0.1)
e = st.number_input('Margen de error (%)', 0.01, 99.99, 5.0, step=0.1)
a = k**2 * (p/100) * (1-p/100)
n = a/(e/100)**2 if N is None else N*a/((N-1)*(e/100)**2+a)
st.metric('Tamaño muestral necesario', math.ceil(n))
st.write(f'Resultado sin redondear: {n:.3f} · Valor crítico Z: {k}')
resultado = f'Población: {tipo}\nN: {N if N is not None else "No aplica"}\nConfianza: {conf}%\nZ: {k}\nProporción: {p}%\nError: {e}%\nTamaño muestral: {math.ceil(n)}\nSin redondear: {n:.3f}'
st.download_button('Descargar resultados', resultado, 'resultado.txt', 'text/plain')
with st.expander('Fundamento estadístico y limitaciones'):
    st.latex(r'n=\frac{Z^2p(1-p)}{e^2}')
    st.latex(r'n=\frac{NZ^2p(1-p)}{(N-1)e^2+Z^2p(1-p)}')
    st.write('Muestreo aleatorio simple, estimación de una proporción y aproximación normal. No incluye ajustes por no respuesta, diseños complejos ni cálculos de potencia para contrastes de hipótesis. La aproximación puede ser inadecuada con proporciones extremas o muestras pequeñas.')
