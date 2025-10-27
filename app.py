"""
Interfaz principal del Chatbot Empático 2.0
Aplicación Streamlit con reconocimiento de voz y análisis emocional
"""

import streamlit as st
import pandas as pd
import os
from datetime import datetime
import time

# Importar módulos del proyecto con manejo de errores
try:
    from emotion_predictor import EmotionPredictor
except Exception as e:
    EmotionPredictor = None
    _error_emotion_predictor = e

try:
    from respuestas import obtener_respuesta, obtener_icono_emocion
except Exception as e:
    def obtener_respuesta(emocion, texto):
        return "Lo siento, no pude generar una respuesta empática (módulo 'respuestas' no cargó)."
    def obtener_icono_emocion(emocion):
        return "❓"
    _error_respuestas = e

try:
    from audio_utils import texto_a_voz, voz_a_texto, verificar_microfono
except Exception as e:
    def texto_a_voz(texto):
        return None
    def voz_a_texto(duracion=5):
        return None
    def verificar_microfono():
        return False
    _error_audio = e

try:
    import train_model
except Exception as e:
    train_model = None
    _error_train_model = e


# Configuración de la página
st.set_page_config(
    page_title="Chatbot Empático 2.0",
    page_icon="🤍",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Estilos CSS personalizados
st.markdown("""
<style>
    .main-header {
        font-size: 3rem;
        font-weight: bold;
        text-align: center;
        color: #FF6B9D;
        margin-bottom: 1rem;
    }

    /* Cuadro de emoción */
    .emotion-box {
        padding: 1.5rem;
        border-radius: 10px;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: #ffffff; /* texto blanco */
        margin: 1rem 0;
        text-align: center;
        font-size: 1.5rem;
    }

    /* Cuadro de respuesta del bot */
    .response-box {
        padding: 1.5rem;
        border-radius: 10px;
        background-color: #222831; /* fondo más oscuro */
        color: #f8f9fa; /* texto claro */
        margin: 1rem 0;
        border-left: 5px solid #00adb5;
    }

    /* Cuadro de mensaje del usuario */
    .user-message {
        padding: 1rem;
        border-radius: 10px;
        background-color: #393e46; /* gris medio oscuro */
        color: #eeeeee; /* texto blanco-gris */
        margin: 0.5rem 0;
        border-left: 5px solid #00adb5;
    }

    /* Cuadro de advertencia */
    .warning-box {
        padding: 1rem;
        border-radius: 10px;
        background-color: #fff3cd;
        border: 2px solid #ffc107;
        margin: 1rem 0;
        color: #222;
    }

    /* Ajuste general de texto */
    h3, h4, h5, label, p {
        color: #f8f9fa !important; /* texto blanco en fondo oscuro */
    }

    .stMarkdown {
        color: #f8f9fa !important;
    }
</style>
""", unsafe_allow_html=True)

# Inicializar session state
if 'conversaciones' not in st.session_state:
    st.session_state.conversaciones = []
if 'predictor' not in st.session_state:
    st.session_state.predictor = None
if 'modelo_cargado' not in st.session_state:
    st.session_state.modelo_cargado = False

def verificar_modelo_existe():
    """Verifica si el modelo entrenado existe"""
    model_path = os.path.join("modelos_entrenados", "modelo_emociones.h5")
    return os.path.exists(model_path)

def cargar_predictor():
    """Carga el predictor de emociones"""
    try:
        if st.session_state.predictor is None:
            st.session_state.predictor = EmotionPredictor()
            st.session_state.modelo_cargado = True
        return True
    except Exception as e:
        st.error(f"❌ Error al cargar el modelo: {str(e)}")
        return False

def guardar_conversacion(texto_usuario, emocion, respuesta_bot):
    """Guarda la conversación en un archivo CSV"""
    conversacion = {
        'Fecha': datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        'Texto Usuario': texto_usuario,
        'Emoción Detectada': emocion,
        'Respuesta Bot': respuesta_bot
    }
    
    st.session_state.conversaciones.append(conversacion)
    
    # Guardar en CSV
    df = pd.DataFrame(st.session_state.conversaciones)
    df.to_csv('conversaciones.csv', index=False)

def procesar_texto(texto):
    """Procesa el texto del usuario y genera respuesta"""
    if not texto or texto.strip() == "":
        st.warning("⚠️ Por favor, escribe o di algo primero.")
        return
    
    with st.spinner("🧠 Analizando emoción..."):
        # Predecir emoción
        emocion, confianza, probabilidades = st.session_state.predictor.predecir_emocion(texto)
        
        # Obtener respuesta empática
        respuesta = obtener_respuesta(emocion, texto)
        
        # Mostrar resultados
        col1, col2 = st.columns([1, 1])
        
        with col1:
            st.markdown("### 🗣️ Tu mensaje:")
            st.markdown(f'<div class="user-message">{texto}</div>', unsafe_allow_html=True)
            
            st.markdown("### 🎭 Emoción detectada:")
            icono = obtener_icono_emocion(emocion)
            st.markdown(
                f'<div class="emotion-box">{icono} {emocion} ({confianza*100:.1f}%)</div>',
                unsafe_allow_html=True
            )
            
            # Mostrar probabilidades
            with st.expander("📊 Ver todas las probabilidades"):
                prob_df = pd.DataFrame(
                    list(probabilidades.items()),
                    columns=['Emoción', 'Probabilidad']
                )
                prob_df['Probabilidad'] = prob_df['Probabilidad'].apply(lambda x: f"{x*100:.2f}%")
                st.dataframe(prob_df, use_container_width=True)
        
        with col2:
            st.markdown("### 💬 Respuesta empática:")
            st.markdown(f'<div class="response-box">{respuesta}</div>', unsafe_allow_html=True)
            
            # Botón para reproducir voz
            if st.button("🔊 Escuchar respuesta", key="play_audio"):
                with st.spinner("🎵 Generando audio..."):
                    audio_path = texto_a_voz(respuesta)
                    if audio_path:
                        st.success("✅ Audio reproducido")
                    else:
                        st.error("❌ Error al generar audio")
        
        # Guardar conversación
        guardar_conversacion(texto, emocion, respuesta)
        
        st.success("✅ Conversación guardada")

def main():
    """Función principal de la aplicación"""
    
    # Header
    st.markdown('<h1 class="main-header">🤍 Chatbot Empático 2.0</h1>', unsafe_allow_html=True)
    st.markdown(
        '<p style="text-align: center; font-size: 1.2rem; color: #666;">Asistente Emocional con IA, Voz y Texto</p>',
        unsafe_allow_html=True
    )
    
    # Advertencia ética
    st.markdown("""
    <div class="warning-box">
        ⚠️ <strong>Importante:</strong> Este chatbot es una herramienta de apoyo emocional, 
        NO reemplaza la ayuda profesional. Si estás en crisis, busca ayuda inmediata.
    </div>
    """, unsafe_allow_html=True)
    
    # Sidebar
    with st.sidebar:
        st.header("⚙️ Configuración")
        
        # Verificar si existe el modelo
        modelo_existe = verificar_modelo_existe()
        
        if not modelo_existe:
            st.warning("⚠️ Modelo no encontrado")
            st.info("📚 Necesitas entrenar el modelo primero")
            
            # Verificar dataset
            if train_model and os.path.exists(train_model.DATASET_PATH):
                st.success(f"✅ Dataset encontrado: {train_model.DATASET_PATH}")
                
                if st.button("🚀 Entrenar Modelo (400 épocas)", type="primary", key="btn_entrenar"):
                    st.warning("⏱️ El entrenamiento puede tomar varias horas...")
                    st.info("💡 Revisa la consola para ver el progreso detallado")
                    
                    with st.spinner("🧠 Entrenando modelo... (esto tomará tiempo)"):
                        try:
                            train_model.entrenar_modelo()
                            st.success("✅ ¡Modelo entrenado exitosamente!")
                            st.balloons()
                            st.rerun()
                        except Exception as e:
                            st.error(f"❌ Error: {str(e)}")
            else:
                if train_model:
                    st.error(f"❌ Dataset no encontrado: {train_model.DATASET_PATH}")
                else:
                    st.error("❌ Módulo de entrenamiento no cargó correctamente.")
                st.info("""
                📝 Coloca tu archivo CSV con las columnas:
                - ID
                - Emoción
                - Texto
                """)
                
                # Opción para subir dataset
                if train_model:
                    uploaded_file = st.file_uploader(
                        "Sube tu dataset aquí",
                        type=['csv'],
                        help="Archivo CSV con columnas: ID, Emoción, Texto"
                    )
                    
                    if uploaded_file is not None:
                        with open(train_model.DATASET_PATH, 'wb') as f:
                            f.write(uploaded_file.getbuffer())
                        st.success("✅ Dataset cargado. Ahora entrena el modelo.")
                        st.rerun()
        
        else:
            st.success("✅ Modelo entrenado disponible")
            
            # Cargar predictor
            if not st.session_state.modelo_cargado:
                if EmotionPredictor is not None and cargar_predictor():
                    st.success("✅ Modelo cargado en memoria")
                elif EmotionPredictor is None:
                    st.error(f"❌ No se pudo cargar EmotionPredictor: {_error_emotion_predictor}")
            
            # Información del modelo
            if st.session_state.predictor:
                emociones = st.session_state.predictor.obtener_emociones_disponibles()
                st.info(f"🎭 Emociones detectables: {len(emociones)}")
                with st.expander("Ver emociones"):
                    for emocion in emociones:
                        st.write(f"{obtener_icono_emocion(emocion)} {emocion}")
            
            # Estadísticas
            st.markdown("---")
            st.header("📊 Estadísticas")
            st.metric("Conversaciones", len(st.session_state.conversaciones))
            
            if st.button("🔄 Reiniciar Chat", key="btn_reiniciar"):
                st.session_state.conversaciones = []
                st.success("✅ Chat reiniciado")
                st.rerun()
            
            if st.button("💾 Descargar Conversaciones", key="btn_descargar"):
                if st.session_state.conversaciones:
                    df = pd.DataFrame(st.session_state.conversaciones)
                    csv = df.to_csv(index=False)
                    st.download_button(
                        "📥 Descargar CSV",
                        csv,
                        "conversaciones.csv",
                        "text/csv",
                        key="download_conv"
                    )
                else:
                    st.warning("No hay conversaciones para descargar")
    
    # Área principal
    if modelo_existe and st.session_state.modelo_cargado and st.session_state.predictor:
        st.markdown("---")
        st.header("💬 Conversación")
        
        # Tabs para diferentes modos de entrada
        tab1, tab2 = st.tabs(["⌨️ Escribir", "🎤 Hablar"])
        
        with tab1:
            st.markdown("### Escribe tu mensaje:")
            texto_input = st.text_area(
                "¿Cómo te sientes hoy?",
                height=100,
                placeholder="Escribe aquí cómo te sientes...",
                label_visibility="collapsed",
                key="texto_input_area"
            )
            
            if st.button("📤 Enviar mensaje", type="primary", use_container_width=True, key="btn_enviar_texto"):
                if texto_input:
                    procesar_texto(texto_input)
                else:
                    st.warning("⚠️ Escribe algo primero")
        
        with tab2:
            st.markdown("### Habla con el chatbot:")
            
            if verificar_microfono():
                col1, col2 = st.columns([1, 1])
                
                with col1:
                    duracion = st.slider(
                        "Duración de grabación (segundos)",
                        3,
                        10,
                        5,
                        key="slider_duracion"
                    )
                
                with col2:
                    if st.button("🎤 Iniciar grabación", type="primary", use_container_width=True, key="btn_grabar_audio"):
                        with st.spinner("🎤 Escuchando..."):
                            texto_voz = voz_a_texto(duracion=duracion)
                            
                            if texto_voz:
                                st.success(f"✅ Texto reconocido: {texto_voz}")
                                procesar_texto(texto_voz)
                            else:
                                st.error("❌ No se pudo reconocer el audio. Intenta de nuevo.")
            else:
                st.warning("""
                ⚠️ Micrófono no disponible
                
                Para usar esta función, instala:
                streamlit-mic-recorder
                """)

if __name__ == "__main__":
    main()
