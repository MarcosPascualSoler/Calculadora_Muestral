with fila('Margen de error (%)'):
    e = st.number_input('Margen de error (%)', 0.01, 99.99, 5.0, step=0.1, format='%.2f', label_visibility='collapsed')

k = {90:1.645,95:1.96,99:2.576}[conf]
a = k**2 * (p/100) * (1-p/100)
n = a/(e/100)**2 if N is None else N*a/((N-1)*(e/100)**2+a)
muestra = math.ceil(n)
resultado = '\n'.join(['Calculadora de tamaño muestral', f'Población: {tipo}', f'Tamaño poblacional: {N if N is not None else "No aplica"}', f'Confianza: {conf}%', f'Valor crítico Z: {k}', f'Proporción esperada: {p}%', f'Margen de error: {e}%', f'Tamaño muestral: {muestra}', 'Marcos Pascual Soler, PhD · Versión 1.0'])
linea('rule-accent')
izquierda, derecha = st.columns([1,1], vertical_alignment='center')
with izquierda:
    st.markdown(f'<div class="result-label">TAMAÑO MUESTRAL REQUERIDO</div><div class="result-number">{formato(muestra)}</div><div class="result-unit">Unidades muestrales</div>', unsafe_allow_html=True)
with derecha:
    st.markdown(f'<div class="result-detail"><span>Valor crítico Z</span><strong>{str(k).replace(".",",")}</strong></div>', unsafe_allow_html=True)
    descargar, notas = st.columns(2, vertical_alignment='center')
    with descargar:
        st.download_button('Descargar resultados', resultado, 'resultado.txt', 'text/plain', use_container_width=True)
    with notas:
        with st.popover('Notas metodológicas', use_container_width=True):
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

linea('rule-dark')
izquierda, centro = st.columns([2.4,1], vertical_alignment='center')
with izquierda:
    st.markdown('<div class="author">Marcos Pascual Soler, PhD</div><div class="credit">Desarrollo con apoyo de IA generativa (ChatGPT).</div>', unsafe_allow_html=True)
with centro:
    st.markdown('<div class="profile-links"><a href="https://orcid.org/0000-0001-7862-3855" target="_blank" rel="noopener noreferrer">ORCID</a><a href="https://www.linkedin.com/in/marcos-pascual-soler-phd-955bbb131/" target="_blank" rel="noopener noreferrer">LinkedIn</a></div>', unsafe_allow_html=True)
