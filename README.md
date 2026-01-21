# Video a Texto

Script para convertir el audio de videos a texto usando Whisper (OpenAI).

## Instalación

1. Instala Python 3.8 o superior.

2. Instala las dependencias:
```bash
pip install -r requirements.txt
```

**Nota**: Si tienes problemas instalando `torch` y `torchaudio`, instálalos por separado según tu sistema:
- Para CPU: `pip install torch torchaudio`
- Para GPU (CUDA): Visita https://pytorch.org/get-started/locally/

## Uso

### Uso básico:
```bash
python video_to_text.py "ruta/al/video.mp4"
```

### Opciones disponibles:

- `-o, --output`: Especifica la ruta del archivo de salida (por defecto: mismo nombre que el video con extensión .txt)
- `-m, --model`: Tamaño del modelo de Whisper (`tiny`, `base`, `small`, `medium`, `large`). Por defecto: `base`
  - `tiny`: Más rápido, menor precisión
  - `base`: Balance entre velocidad y precisión (recomendado)
  - `small`, `medium`, `large`: Mayor precisión, más lento y requiere más memoria
- `-l, --language`: Código de idioma (por defecto: `es` para español)
- `--keep-audio`: Mantiene el archivo de audio extraído después de la transcripción

### Ejemplos:

```bash
# Transcripción básica
python video_to_text.py "video.mp4"

# Especificar archivo de salida
python video_to_text.py "video.mp4" -o "transcripcion.txt"

# Usar modelo más preciso (más lento)
python video_to_text.py "video.mp4" -m medium

# Cambiar idioma a inglés
python video_to_text.py "video.mp4" -l en

# Mantener el archivo de audio extraído
python video_to_text.py "video.mp4" --keep-audio
```

## Notas

- El proceso puede tardar varios minutos dependiendo de la duración del video y el modelo seleccionado.
- El modelo se descargará automáticamente la primera vez que lo uses.
- El script extrae el audio temporalmente como archivo WAV, lo transcribe y luego lo elimina (a menos que uses `--keep-audio`).
