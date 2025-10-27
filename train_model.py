"""
Módulo de entrenamiento del modelo LSTM para detección de emociones
Entrena automáticamente con 400 épocas sin detenerse
"""

import pandas as pd
import numpy as np
import pickle
import os
import re

from sklearn.preprocessing import LabelEncoder
from sklearn.model_selection import train_test_split

import tensorflow as tf
from tensorflow import keras
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Embedding, LSTM, Dense, Dropout, Bidirectional
from tensorflow.keras.preprocessing.text import Tokenizer
from tensorflow.keras.preprocessing.sequence import pad_sequences




# Configuración
DATASET_PATH = "dataset_emociones_organizado.csv"
MODEL_DIR = "modelos_entrenados"
MAX_WORDS = 5000
MAX_LEN = 100
EMBEDDING_DIM = 128
EPOCHS = 400  # 400 épocas de entrenamiento completo

def limpiar_texto(texto):
    """Preprocesa el texto eliminando caracteres especiales"""
    texto = str(texto).lower()
    texto = re.sub(r'[^a-záéíóúñ\s]', '', texto)
    texto = re.sub(r'\s+', ' ', texto).strip()
    return texto

def cargar_y_preprocesar_datos():
    """Carga y preprocesa el dataset de emociones"""
    print("📂 Cargando dataset...")
    
    if not os.path.exists(DATASET_PATH):
        raise FileNotFoundError(
            f"❌ No se encontró el archivo {DATASET_PATH}\n"
            "Por favor, coloca tu archivo CSV en la carpeta del proyecto."
        )
    
    df = pd.read_csv(DATASET_PATH)
    
    # Verificar columnas requeridas
    if not all(col in df.columns for col in ['Texto', 'Emoción']):
        raise ValueError("❌ El CSV debe contener las columnas 'Texto' y 'Emoción'")
    
    print(f"✅ Dataset cargado: {len(df)} registros")
    print(f"📊 Emociones encontradas: {df['Emoción'].unique()}")
    
    # Limpiar textos
    df['Texto_Limpio'] = df['Texto'].apply(limpiar_texto)
    
    # Eliminar filas vacías
    df = df[df['Texto_Limpio'].str.len() > 0]
    
    return df

def crear_tokenizer(textos):
    """Crea y entrena el tokenizador"""
    print("🔤 Creando tokenizador...")
    tokenizer = Tokenizer(num_words=MAX_WORDS, oov_token="<OOV>")
    tokenizer.fit_on_texts(textos)
    print(f"✅ Vocabulario creado: {len(tokenizer.word_index)} palabras")
    return tokenizer

def preparar_datos(df, tokenizer):
    """Prepara los datos para el entrenamiento"""
    print("⚙️ Preparando datos para entrenamiento...")
    
    # Tokenizar textos
    sequences = tokenizer.texts_to_sequences(df['Texto_Limpio'])
    X = pad_sequences(sequences, maxlen=MAX_LEN, padding='post', truncating='post')
    
    # Codificar etiquetas
    label_encoder = LabelEncoder()
    y = label_encoder.fit_transform(df['Emoción'])
    
    print(f"✅ Datos preparados: {X.shape[0]} muestras")
    print(f"📋 Clases: {list(label_encoder.classes_)}")
    
    return X, y, label_encoder

def crear_modelo(num_classes):
    """Crea la arquitectura del modelo LSTM"""
    print("🧠 Creando arquitectura del modelo...")
    
    model = Sequential([
        Embedding(input_dim=MAX_WORDS, output_dim=EMBEDDING_DIM, input_length=MAX_LEN),
        Bidirectional(LSTM(128, return_sequences=True)),
        Dropout(0.5),
        Bidirectional(LSTM(64)),
        Dropout(0.5),
        Dense(64, activation='relu'),
        Dropout(0.3),
        Dense(num_classes, activation='softmax')
    ])
    
    model.compile(
        optimizer='adam',
        loss='sparse_categorical_crossentropy',
        metrics=['accuracy']
    )
    
    print("✅ Modelo creado exitosamente")
    model.summary()
    
    return model

def entrenar_modelo():
    """Función principal de entrenamiento - 400 épocas completas"""
    print("\n" + "="*60)
    print("🚀 INICIANDO ENTRENAMIENTO DEL MODELO")
    print("⏱️  400 ÉPOCAS - NO SE DETENDRÁ HASTA COMPLETAR")
    print("="*60 + "\n")
    
    # Crear directorio para modelos
    os.makedirs(MODEL_DIR, exist_ok=True)
    
    # Cargar y preprocesar datos
    df = cargar_y_preprocesar_datos()
    
    # Crear tokenizer
    tokenizer = crear_tokenizer(df['Texto_Limpio'])
    
    # Preparar datos
    X, y, label_encoder = preparar_datos(df, tokenizer)
    
    # Dividir en entrenamiento y validación
    X_train, X_val, y_train, y_val = train_test_split(
        X, y, test_size=0.2, random_state=42, stratify=y
    )
    
    print(f"\n📊 División de datos:")
    print(f"   Entrenamiento: {len(X_train)} muestras")
    print(f"   Validación: {len(X_val)} muestras")
    
    # Crear modelo
    num_classes = len(label_encoder.classes_)
    model = crear_modelo(num_classes)
    
    # Callbacks para guardar el mejor modelo
    callbacks = [
        keras.callbacks.ModelCheckpoint(
            filepath=os.path.join(MODEL_DIR, 'modelo_emociones.h5'),
            monitor='val_accuracy',
            save_best_only=True,
            verbose=1
        ),
        keras.callbacks.EarlyStopping(
            monitor='val_loss',
            patience=50,  # Alta paciencia para permitir 400 épocas
            restore_best_weights=True,
            verbose=1
        ),
        keras.callbacks.ReduceLROnPlateau(
            monitor='val_loss',
            factor=0.5,
            patience=20,
            min_lr=1e-7,
            verbose=1
        )
    ]
    
    print(f"\n🎯 INICIANDO ENTRENAMIENTO DE {EPOCHS} ÉPOCAS")
    print("⚠️  Este proceso puede tomar varios minutos u horas...")
    print("💡 El modelo se guardará automáticamente al finalizar\n")
    
    # Entrenar el modelo - 400 ÉPOCAS COMPLETAS
    history = model.fit(
        X_train, y_train,
        validation_data=(X_val, y_val),
        epochs=EPOCHS,
        batch_size=32,
        callbacks=callbacks,
        verbose=1
    )
    
    # Guardar tokenizer y label encoder
    print("\n💾 Guardando tokenizer y label encoder...")
    with open(os.path.join(MODEL_DIR, 'tokenizer.pkl'), 'wb') as f:
        pickle.dump(tokenizer, f)
    
    with open(os.path.join(MODEL_DIR, 'label_encoder.pkl'), 'wb') as f:
        pickle.dump(label_encoder, f)
    
    # Evaluación final
    print("\n📈 EVALUACIÓN FINAL DEL MODELO:")
    loss, accuracy = model.evaluate(X_val, y_val, verbose=0)
    print(f"   Pérdida: {loss:.4f}")
    print(f"   Precisión: {accuracy*100:.2f}%")
    
    print("\n" + "="*60)
    print("✅ ENTRENAMIENTO COMPLETADO EXITOSAMENTE")
    print(f"📁 Modelo guardado en: {MODEL_DIR}/")
    print("="*60 + "\n")
    
    return model, history

if __name__ == "__main__":
    try:
        entrenar_modelo()
    except Exception as e:
        print(f"\n❌ ERROR DURANTE EL ENTRENAMIENTO: {str(e)}")
        raise
