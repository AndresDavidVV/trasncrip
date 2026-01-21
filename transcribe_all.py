#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Script auxiliar para transcribir todos los videos MP4 en el directorio actual.
"""

import sys
from pathlib import Path
from video_to_text import transcribe_video, save_transcription

def main():
    # Buscar todos los archivos MP4 en el directorio actual
    video_files = list(Path('.').glob('*.mp4'))
    
    if not video_files:
        print("No se encontraron archivos de video MP4 en el directorio actual.")
        sys.exit(1)
    
    print(f"Se encontraron {len(video_files)} archivo(s) de video.\n")
    
    for video_path in video_files:
        print(f"=" * 60)
        print(f"Procesando: {video_path.name}")
        print(f"=" * 60)
        
        try:
            # Transcribir video
            transcription = transcribe_video(str(video_path), model_size="base", language="es")
            
            # Guardar transcripción
            output_path = video_path.with_suffix(".txt")
            save_transcription(transcription, str(output_path))
            
            print(f"\n[OK] Transcripcion completada: {output_path.name}\n")
            
        except Exception as e:
            print(f"\n[ERROR] Error al procesar {video_path.name}: {str(e)}\n")
            continue
    
    print("=" * 60)
    print("Proceso completado para todos los videos.")

if __name__ == "__main__":
    main()
