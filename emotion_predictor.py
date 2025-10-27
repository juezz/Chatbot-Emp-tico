"""
Módulo de predicción de emociones usando el modelo entrenado
"""

import numpy as np
import pickle
import os
from keras.models import load_model
from keras.preprocessing.sequence import pad_sequences
import re

MODEL_DIR = "modelos_entrenados"
MAX_LEN = 100

class EmotionPredictor:
    """Clase para predecir emociones a partir de texto"""
    
    def __init__(self):
        self.model = None
        self.tokenizer = None
        self.label_encoder = None
        self.cargar_modelo()
    
    def cargar_modelo(self):
        """Carga el modelo y los componentes necesarios"""
        model_path = os.path.join(MODEL_DIR, 'modelo_emociones.h5')
        tokenizer_path = os.path.join(MODEL_DIR, 'tokenizer.pkl')
        encoder_path = os.path.join(MODEL_DIR, 'label_encoder.pkl')
        
        if not all(os.path.exists(p) for p in [model_path, tokenizer_path, encoder_path]):
            raise FileNotFoundError(
                "❌ Modelo no encontrado. Ejecuta train_model.py primero."
            )
        
        print("📥 Cargando modelo entrenado...")
        self.model = load_model(model_path)
        
        with open(tokenizer_path, 'rb') as f:
            self.tokenizer = pickle.load(f)
        
        with open(encoder_path, 'rb') as f:
            self.label_encoder = pickle.load(f)
        
        print("✅ Modelo cargado exitosamente")
    
    def limpiar_texto(self, texto):
        """Preprocesa el texto"""
        texto = str(texto).lower()
        texto = re.sub(r'[^a-záéíóúñ\s]', '', texto)
        texto = re.sub(r'\s+', ' ', texto).strip()
        return texto
    
    def predecir_emocion(self, texto):
        """
        Predice la emoción de un texto
        
        Returns:
            tuple: (emocion, confianza, probabilidades_dict)
        """
        # Limpiar texto
        texto_limpio = self.limpiar_texto(texto)
        
        if not texto_limpio:
            return "Neutral", 0.0, {}
        
        # Tokenizar y preparar
        sequence = self.tokenizer.texts_to_sequences([texto_limpio])
        padded = pad_sequences(sequence, maxlen=MAX_LEN, padding='post', truncating='post')
        
        # Predecir
        prediccion = self.model.predict(padded, verbose=0)[0]
        
        # Obtener emoción y confianza
        idx_max = np.argmax(prediccion)
        emocion = self.label_encoder.classes_[idx_max]
        confianza = float(prediccion[idx_max])
        
        # Crear diccionario de probabilidades
        probabilidades = {
            self.label_encoder.classes_[i]: float(prediccion[i])
            for i in range(len(prediccion))
        }
        
        return emocion, confianza, probabilidades
    
    def obtener_emociones_disponibles(self):
        """Retorna la lista de emociones que el modelo puede detectar"""
        return list(self.label_encoder.classes_)

# Función auxiliar para uso rápido
def predecir(texto):
    """Función rápida para predecir emoción"""
    predictor = EmotionPredictor()
    return predictor.predecir_emocion(texto)
