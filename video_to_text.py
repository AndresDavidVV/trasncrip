#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Script para convertir el audio de videos a texto usando Whisper.
"""

import os
import sys
import argparse
from pathlib import Path
import whisper


def transcribe_video(video_path, model_size="base", language="es"):
    """
    Transcribe el audio de un video a texto usando Whisper.
    
    Args:
        video_path: Ruta al archivo de video
        model_size: Tamaño del modelo de Whisper ("tiny", "base", "small", "medium", "large")
        language: Código de idioma (por defecto "es" para español)
    
    Returns:
        Texto transcrito
    """
    print(f"Cargando modelo Whisper ({model_size})...")
    model = whisper.load_model(model_size)
    
    print(f"Transcribiendo video: {video_path}")
    print("Esto puede tardar varios minutos dependiendo de la duración del video...")
    
    result = model.transcribe(str(video_path), language=language)
    return result["text"]


def save_transcription(text, output_path):
    """
    Guarda el texto transcrito en un archivo.
    
    Args:
        text: Texto a guardar
        output_path: Ruta del archivo de salida
    """
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"Transcripción guardada en: {output_path}")


def main():
    parser = argparse.ArgumentParser(
        description="Convierte el audio de un video a texto usando Whisper"
    )
    parser.add_argument(
        "video_path",
        type=str,
        help="Ruta al archivo de video"
    )
    parser.add_argument(
        "-o", "--output",
        type=str,
        help="Ruta del archivo de salida (por defecto: mismo nombre que el video con extensión .txt)"
    )
    parser.add_argument(
        "-m", "--model",
        type=str,
        default="base",
        choices=["tiny", "base", "small", "medium", "large"],
        help="Tamaño del modelo de Whisper (default: base)"
    )
    parser.add_argument(
        "-l", "--language",
        type=str,
        default="es",
        help="Código de idioma (default: es para español)"
    )
    args = parser.parse_args()
    
    # Verificar que el archivo de video existe
    video_path = Path(args.video_path)
    if not video_path.exists():
        print(f"Error: El archivo {video_path} no existe.")
        sys.exit(1)
    
    # Definir ruta de archivo de salida
    if args.output:
        output_path = Path(args.output)
    else:
        output_path = video_path.with_suffix(".txt")
    
    try:
        # Transcribir video a texto
        transcription = transcribe_video(str(video_path), args.model, args.language)
        
        # Guardar transcripción
        save_transcription(transcription, str(output_path))
        
        print("\n¡Proceso completado exitosamente!")
        print(f"Archivo de texto generado: {output_path}")
        
    except KeyboardInterrupt:
        print("\n\nProceso interrumpido por el usuario.")
        sys.exit(1)
    except Exception as e:
        print(f"\nError durante el proceso: {str(e)}")
        sys.exit(1)


if __name__ == "__main__":
    main()
