"""
Módulo de respuestas empáticas por emoción
Contiene múltiples respuestas variadas para cada emoción
"""

import random

# Diccionario de respuestas empáticas por emoción
RESPUESTAS = {
    "Tristeza": [
        "Lamento que te sientas así. Estoy aquí contigo. 💙",
        "A veces hablar ayuda, cuéntame más si quieres. 🤗",
        "No estás solo, tus emociones son válidas. 🫂",
        "Es normal sentirse triste a veces. Permítete sentir. 💜",
        "Estoy aquí para escucharte sin juzgar. 🌟",
        "Tus sentimientos importan. ¿Quieres contarme más? 💙",
        "La tristeza es parte de ser humano. Te acompaño. 🤍",
        "Está bien no estar bien. Tómate tu tiempo. 🌸"
    ],
    
    "Ansiedad": [
        "Respira hondo, estás haciendo lo mejor posible. 🌬️",
        "Es normal sentirse así, todo pasará poco a poco. 🌈",
        "Intenta respirar: inhala 4 segundos, exhala 6. 🧘",
        "La ansiedad es temporal. Estás seguro/a ahora. 💚",
        "Toma un momento para ti. Todo va a estar bien. ☀️",
        "Estás siendo muy valiente al enfrentar esto. 💪",
        "Concéntrate en el presente. Aquí y ahora estás bien. 🌿",
        "Tu ansiedad no te define. Eres más fuerte de lo que crees. ⭐"
    ],
    
    "Enojo": [
        "Entiendo tu frustración. Es válido sentirse así. 🔥",
        "Está bien estar enojado/a. ¿Qué te molestó? 💢",
        "Tu enojo es una señal. ¿Qué necesitas expresar? 🗣️",
        "Respira profundo. El enojo es energía que puedes canalizar. ⚡",
        "Es importante reconocer lo que sientes. Te escucho. 👂",
        "Tus límites fueron cruzados. Eso es comprensible. 🛡️",
        "El enojo es una emoción válida. ¿Cómo puedo ayudarte? 🤝",
        "Permítete sentir sin juzgarte. Estoy aquí. 💪"
    ],
    
    "Felicidad": [
        "¡Qué alegría escuchar eso! Me contagias tu energía. 😄",
        "¡Celebremos juntos! Te lo mereces. 🎉",
        "Tu felicidad ilumina el día. ¡Sigue así! ✨",
        "¡Maravilloso! Disfruta este momento. 🌟",
        "Me encanta verte tan feliz. ¡Qué bonito! 💛",
        "¡Esa energía positiva es contagiosa! 🌈",
        "¡Qué hermoso! Guarda este momento en tu corazón. 💖",
        "Tu sonrisa hace la diferencia. ¡Sigue brillando! ☀️"
    ],
    
    "Gratitud": [
        "Qué hermoso que expreses gratitud. 🙏",
        "La gratitud transforma todo. Gracias por compartir. 💝",
        "Es un placer acompañarte. Gracias a ti. 🌸",
        "Tu agradecimiento me llena de alegría. 🤗",
        "Reconocer lo bueno es un acto de amor. 💚",
        "Gracias por tu confianza. Estoy aquí para ti. 🌟",
        "La gratitud es el camino a la paz. Qué lindo. 🕊️",
        "Tu corazón agradecido es inspirador. 💛"
    ],
    
    # Respuesta por defecto para emociones no reconocidas
    "Neutral": [
        "Te escucho. Cuéntame más sobre cómo te sientes. 👂",
        "Estoy aquí para ti. ¿Qué hay en tu mente? 💭",
        "Gracias por compartir conmigo. ¿Cómo puedo ayudarte? 🤝",
        "Entiendo. ¿Quieres hablar más sobre eso? 💬",
        "Estoy aquí para escucharte sin juzgar. 🌟"
    ]
}

# Palabras de alerta para situaciones de crisis
PALABRAS_CRISIS = [
    "suicid", "matarme", "morir", "acabar con", "quitarme la vida",
    "no quiero vivir", "terminar con todo", "hacerme daño", "lastimar"
]

RESPUESTA_CRISIS = """
⚠️ **IMPORTANTE: No estás solo/a**

Detecté que podrías estar pasando por un momento muy difícil. 
Por favor, busca ayuda profesional inmediata:

📞 **Líneas de ayuda 24/7:**
- México: 800 290 0024 (Línea de la Vida)
- España: 024 (Línea de Atención al Suicidio)
- Argentina: 135 (Centro de Asistencia al Suicida)
- Colombia: 106 (Línea Nacional)
- Chile: 600 360 7777 (Salud Responde)

🏥 También puedes:
- Ir a urgencias del hospital más cercano
- Llamar a servicios de emergencia
- Contactar a un familiar o amigo de confianza

💙 Tu vida tiene valor. La ayuda profesional existe y funciona.
"""

def obtener_respuesta(emocion, texto_usuario=""):
    """
    Obtiene una respuesta empática basada en la emoción detectada
    
    Args:
        emocion: La emoción detectada
        texto_usuario: El texto original del usuario (para detectar crisis)
    
    Returns:
        str: Respuesta empática apropiada
    """
    # Verificar situación de crisis
    texto_lower = texto_usuario.lower()
    if any(palabra in texto_lower for palabra in PALABRAS_CRISIS):
        return RESPUESTA_CRISIS
    
    # Obtener respuestas para la emoción
    respuestas_disponibles = RESPUESTAS.get(emocion, RESPUESTAS["Neutral"])
    
    # Seleccionar una respuesta aleatoria
    return random.choice(respuestas_disponibles)

def obtener_icono_emocion(emocion):
    """Retorna el emoji correspondiente a cada emoción"""
    iconos = {
        "Tristeza": "😢",
        "Ansiedad": "😰",
        "Enojo": "😡",
        "Felicidad": "😄",
        "Gratitud": "🙏",
        "Neutral": "😐"
    }
    return iconos.get(emocion, "💭")

def agregar_respuesta_personalizada(emocion, respuesta):
    """Permite agregar nuevas respuestas al sistema"""
    if emocion in RESPUESTAS:
        RESPUESTAS[emocion].append(respuesta)
        return True
    return False
