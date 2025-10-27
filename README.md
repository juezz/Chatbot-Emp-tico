# 🤍 Chatbot Empático 2.0

Asistente emocional inteligente con reconocimiento de voz, análisis de emociones mediante redes neuronales LSTM y respuestas empáticas personalizadas.

## 🌟 Características

- 🧠 **Red Neuronal LSTM** entrenada con 400 épocas para detección precisa de emociones
- 🎤 **Reconocimiento de voz** para interacción natural
- 🔊 **Síntesis de voz** para respuestas habladas
- 💬 **Respuestas empáticas** variadas y contextuales
- 📊 **Análisis de probabilidades** de cada emoción
- 💾 **Historial de conversaciones** guardado automáticamente
- ⚠️ **Detección de crisis** con recursos de ayuda inmediata

## 📋 Emociones Detectadas

- 😢 Tristeza
- 😰 Ansiedad
- 😡 Enojo
- 😄 Felicidad
- 🙏 Gratitud

## 🚀 Instalación

### 1. Clonar o descargar el proyecto

\`\`\`bash
cd chatbot_empatico
\`\`\`

### 2. Instalar dependencias

\`\`\`bash
pip install -r requirements.txt
\`\`\`

**Nota para PyAudio:**
- **Windows**: `pip install pipwin && pipwin install pyaudio`
- **macOS**: `brew install portaudio && pip install pyaudio`
- **Linux**: `sudo apt-get install portaudio19-dev && pip install pyaudio`

### 3. Preparar el dataset

Coloca tu archivo `dataset_emociones_organizado.csv` en la carpeta raíz del proyecto.

**Formato requerido del CSV:**
\`\`\`csv
ID,Emoción,Texto
1,Tristeza,Me siento muy triste hoy
2,Felicidad,Estoy muy contento con mi vida
3,Ansiedad,Me preocupa el futuro
...
\`\`\`

## 📖 Uso

### Paso 1: Entrenar el modelo (primera vez)

\`\`\`bash
python train_model.py
\`\`\`

Este proceso entrenará el modelo con **400 épocas completas** y puede tomar varias horas dependiendo de tu hardware. El entrenamiento NO se detendrá hasta completar todas las épocas.

**Archivos generados:**
- `modelos_entrenados/modelo_emociones.h5`
- `modelos_entrenados/tokenizer.pkl`
- `modelos_entrenados/label_encoder.pkl`

### Paso 2: Ejecutar la aplicación

\`\`\`bash
streamlit run app.py
\`\`\`

La aplicación se abrirá automáticamente en tu navegador en `http://localhost:8501`

## 🎯 Funcionalidades de la Interfaz

### Modo Escritura ⌨️
1. Escribe tu mensaje en el área de texto
2. Haz clic en "📤 Enviar mensaje"
3. Observa la emoción detectada y la respuesta empática
4. Opcionalmente, reproduce la respuesta con voz

### Modo Voz 🎤
1. Ve a la pestaña "🎤 Hablar"
2. Ajusta la duración de grabación (3-10 segundos)
3. Haz clic en "🎤 Iniciar grabación"
4. Habla claramente
5. El sistema transcribirá y procesará tu mensaje automáticamente

## 📁 Estructura del Proyecto

\`\`\`
chatbot_empatico/
├── train_model.py              # Entrenamiento del modelo (400 épocas)
├── emotion_predictor.py        # Predicción de emociones
├── respuestas.py               # Respuestas empáticas por emoción
├── app.py                      # Interfaz Streamlit
├── audio_utils.py              # Utilidades de voz
├── requirements.txt            # Dependencias
├── README.md                   # Este archivo
├── dataset_emociones_organizado.csv  # Tu dataset (debes agregarlo)
├── modelos_entrenados/         # Modelos generados (se crea automáticamente)
│   ├── modelo_emociones.h5
│   ├── tokenizer.pkl
│   └── label_encoder.pkl
└── conversaciones.csv          # Historial (se genera automáticamente)
\`\`\`

## ⚙️ Configuración Avanzada

### Modificar épocas de entrenamiento

Edita `train_model.py` línea 23:
\`\`\`python
EPOCHS = 400  # Cambia este valor
\`\`\`

### Agregar nuevas respuestas

Edita `respuestas.py` y agrega respuestas al diccionario `RESPUESTAS`:
\`\`\`python
RESPUESTAS = {
    "Tristeza": [
        "Tu nueva respuesta aquí...",
        # ... más respuestas
    ]
}
\`\`\`

### Ajustar parámetros del modelo

En `train_model.py`:
\`\`\`python
MAX_WORDS = 5000      # Tamaño del vocabulario
MAX_LEN = 100         # Longitud máxima de secuencias
EMBEDDING_DIM = 128   # Dimensión de embeddings
\`\`\`

## 🔧 Solución de Problemas

### Error: "Modelo no encontrado"
- Asegúrate de haber ejecutado `train_model.py` primero
- Verifica que exista la carpeta `modelos_entrenados/`

### Error: "Dataset no encontrado"
- Coloca `dataset_emociones_organizado.csv` en la raíz del proyecto
- Verifica que el CSV tenga las columnas: ID, Emoción, Texto

### Error con PyAudio
- Sigue las instrucciones de instalación específicas para tu sistema operativo
- En Windows, usa `pipwin` como se indica arriba

### Micrófono no funciona
- Verifica permisos de micrófono en tu sistema
- Asegúrate de que PyAudio esté correctamente instalado
- Prueba con diferentes navegadores

## 📊 Rendimiento del Modelo

El modelo LSTM entrenado con 400 épocas típicamente alcanza:
- **Precisión de entrenamiento**: 85-95%
- **Precisión de validación**: 75-85%
- **Tiempo de inferencia**: <100ms por predicción

## ⚠️ Consideraciones Éticas

Este chatbot es una herramienta de **apoyo emocional**, NO un reemplazo de ayuda profesional:

- ✅ Úsalo para reflexión personal y apoyo emocional básico
- ✅ Comparte tus sentimientos en un espacio seguro
- ❌ NO lo uses como sustituto de terapia profesional
- ❌ En crisis, busca ayuda profesional inmediata

### Recursos de Crisis

El chatbot detecta automáticamente palabras de alerta y proporciona:
- Líneas de ayuda 24/7 por país
- Recomendaciones de acción inmediata
- Recursos de salud mental

## 🤝 Contribuciones

Este proyecto es de código abierto. Puedes:
- Agregar más emociones al dataset
- Mejorar las respuestas empáticas
- Optimizar la arquitectura del modelo
- Traducir a otros idiomas

## 📝 Licencia

Proyecto educativo de código abierto. Úsalo libremente con atribución.

## 🙏 Agradecimientos

Desarrollado con:
- TensorFlow/Keras para deep learning
- Streamlit para la interfaz
- gTTS para síntesis de voz
- SpeechRecognition para reconocimiento de voz

---

**💙 Recuerda: Tus emociones son válidas. No estás solo/a.**
