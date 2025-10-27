"""
Módulo de utilidades de audio para reconocimiento de voz y síntesis
"""

import os
import tempfile
from gtts import gTTS
import platform

try:
    import speech_recognition as sr
    SPEECH_RECOGNITION_AVAILABLE = True
except ImportError:
    SPEECH_RECOGNITION_AVAILABLE = False
    print("⚠️ SpeechRecognition no disponible. Instala: pip install SpeechRecognition pyaudio")

def texto_a_voz(texto, idioma='es'):
    """
    Convierte texto a voz y lo reproduce
    
    Args:
        texto: El texto a convertir
        idioma: Código de idioma (default: 'es' para español)
    
    Returns:
        str: Ruta del archivo de audio generado
    """
    try:
        # Crear archivo temporal
        temp_file = tempfile.NamedTemporaryFile(delete=False, suffix='.mp3')
        temp_path = temp_file.name
        temp_file.close()
        
        # Generar audio
        tts = gTTS(text=texto, lang=idioma, slow=False)
        tts.save(temp_path)
        
        # Reproducir según el sistema operativo
        sistema = platform.system()
        
        if sistema == 'Windows':
            os.system(f'start {temp_path}')
        elif sistema == 'Darwin':  # macOS
            os.system(f'afplay {temp_path}')
        else:  # Linux
            os.system(f'mpg123 {temp_path} || ffplay -nodisp -autoexit {temp_path}')
        
        return temp_path
        
    except Exception as e:
        print(f"❌ Error al generar voz: {str(e)}")
        return None

def voz_a_texto(duracion=5, idioma='es-ES'):
    """
    Captura audio del micrófono y lo convierte a texto
    
    Args:
        duracion: Segundos de grabación
        idioma: Código de idioma (default: 'es-ES' para español)
    
    Returns:
        str: Texto reconocido o None si hay error
    """
    if not SPEECH_RECOGNITION_AVAILABLE:
        return None
    
    try:
        recognizer = sr.Recognizer()
        
        with sr.Microphone() as source:
            print("🎤 Escuchando... Habla ahora")
            recognizer.adjust_for_ambient_noise(source, duration=0.5)
            audio = recognizer.listen(source, timeout=duracion, phrase_time_limit=duracion)
        
        print("🔄 Procesando audio...")
        texto = recognizer.recognize_google(audio, language=idioma)
        print(f"✅ Texto reconocido: {texto}")
        return texto
        
    except sr.WaitTimeoutError:
        print("⏱️ Tiempo de espera agotado")
        return None
    except sr.UnknownValueError:
        print("❌ No se pudo entender el audio")
        return None
    except sr.RequestError as e:
        print(f"❌ Error en el servicio de reconocimiento: {e}")
        return None
    except Exception as e:
        print(f"❌ Error inesperado: {str(e)}")
        return None

def verificar_microfono():
    """Verifica si hay un micrófono disponible"""
    if not SPEECH_RECOGNITION_AVAILABLE:
        return False
    
    try:
        sr.Microphone.list_microphone_names()
        return True
    except:
        return False
