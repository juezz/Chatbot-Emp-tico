# 📖 Instrucciones de Uso - Chatbot Empático 2.0

## 🚀 Inicio Rápido

### Primera vez (Entrenamiento)

1. **Coloca tu dataset**
   - Archivo: `dataset_emociones_organizado.csv`
   - Ubicación: Carpeta raíz del proyecto
   - Formato: Debe tener columnas `ID`, `Emoción`, `Texto`

2. **Entrena el modelo**
   \`\`\`bash
   python train_model.py
   \`\`\`
   - ⏱️ Durará varias horas (400 épocas completas)
   - 💡 Puedes ver el progreso en la consola
   - ✅ Se guardará automáticamente al finalizar

3. **Inicia la aplicación**
   \`\`\`bash
   streamlit run app.py
   \`\`\`

### Uso posterior (Ya entrenado)

\`\`\`bash
streamlit run app.py
\`\`\`

## 💬 Cómo Usar la Interfaz

### Opción 1: Escribir 📝

1. Ve a la pestaña "⌨️ Escribir"
2. Escribe cómo te sientes en el área de texto
3. Haz clic en "📤 Enviar mensaje"
4. Observa:
   - Tu mensaje
   - Emoción detectada con porcentaje de confianza
   - Respuesta empática del bot
5. Opcional: Haz clic en "🔊 Escuchar respuesta"

### Opción 2: Hablar 🎤

1. Ve a la pestaña "🎤 Hablar"
2. Ajusta la duración de grabación (3-10 segundos)
3. Haz clic en "🎤 Iniciar grabación"
4. Habla claramente cuando veas "Escuchando..."
5. El sistema procesará automáticamente tu voz

## 📊 Panel Lateral

### Información del Modelo
- ✅ Estado del modelo (cargado/no cargado)
- 🎭 Lista de emociones detectables
- 📈 Número de conversaciones

### Acciones Disponibles
- 🔄 **Reiniciar Chat**: Limpia el historial
- 💾 **Descargar Conversaciones**: Exporta a CSV
- 🚀 **Entrenar Modelo**: Si no existe modelo

## 📈 Entender los Resultados

### Emoción Detectada
\`\`\`
😢 Tristeza (85.3%)
\`\`\`
- **Emoji**: Representación visual
- **Nombre**: Emoción identificada
- **Porcentaje**: Confianza del modelo (0-100%)

### Probabilidades Detalladas
Haz clic en "📊 Ver todas las probabilidades" para ver:
- Distribución completa de probabilidades
- Todas las emociones consideradas
- Comparación de confianzas

## 💾 Historial y Datos

### Archivo de Conversaciones
- **Ubicación**: `conversaciones.csv`
- **Contenido**:
  - Fecha y hora
  - Texto del usuario
  - Emoción detectada
  - Respuesta del bot

### Visualizar Historial
- Los últimos 5 mensajes aparecen en la interfaz
- Haz clic en cada conversación para expandir detalles
- Descarga el CSV completo para análisis externo

## ⚠️ Situaciones de Crisis

Si el chatbot detecta palabras de alerta como:
- "suicidar", "matarme", "morir"
- "acabar con todo", "hacerme daño"

**Responderá con:**
- ⚠️ Mensaje de alerta visible
- 📞 Líneas de ayuda 24/7 por país
- 🏥 Recomendaciones de acción inmediata

**IMPORTANTE**: En crisis real, busca ayuda profesional inmediata.

## 🔧 Personalización

### Agregar Nuevas Respuestas

Edita `respuestas.py`:
\`\`\`python
RESPUESTAS = {
    "Tristeza": [
        "Tu nueva respuesta aquí",
        "Otra respuesta personalizada",
    ]
}
\`\`\`

### Cambiar Épocas de Entrenamiento

Edita `train_model.py` línea 23:
\`\`\`python
EPOCHS = 400  # Cambia este número
\`\`\`

### Ajustar Duración de Voz

En la interfaz, usa el slider:
- Mínimo: 3 segundos
- Máximo: 10 segundos
- Recomendado: 5 segundos

## 📱 Requisitos del Sistema

### Mínimos
- Python 3.8+
- 4GB RAM
- 2GB espacio en disco

### Recomendados
- Python 3.10+
- 8GB RAM
- GPU (para entrenamiento más rápido)
- Micrófono funcional

## 🐛 Problemas Comunes

### "No se pudo entender el audio"
- Habla más claro y despacio
- Acércate al micrófono
- Reduce ruido de fondo
- Aumenta duración de grabación

### "Modelo no encontrado"
- Ejecuta `python train_model.py` primero
- Verifica carpeta `modelos_entrenados/`

### Respuestas poco precisas
- Entrena con más datos
- Aumenta épocas de entrenamiento
- Mejora calidad del dataset

## 💡 Consejos de Uso

### Para Mejores Resultados
1. **Sé específico**: "Me siento ansioso por el examen" vs "Estoy mal"
2. **Usa frases completas**: Mejor contexto = mejor detección
3. **Habla naturalmente**: El modelo entiende lenguaje cotidiano

### Privacidad
- Todas las conversaciones se guardan localmente
- No se envía información a servidores externos
- Puedes eliminar `conversaciones.csv` cuando quieras

### Rendimiento
- Primera predicción puede ser lenta (carga del modelo)
- Predicciones posteriores son instantáneas (<100ms)
- Síntesis de voz toma 1-2 segundos

## 📞 Soporte

Si encuentras problemas:
1. Revisa esta guía completa
2. Verifica `README.md` para detalles técnicos
3. Revisa los mensajes de error en consola
4. Asegúrate de tener todas las dependencias instaladas

---

**🤍 Disfruta tu experiencia con el Chatbot Empático 2.0**
