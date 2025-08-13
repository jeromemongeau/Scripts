# Convertisseur QuickTime vers GIF

Ce script Python convertit facilement des vidéos QuickTime (et autres formats) en fichiers GIF animés.

## Installation

1. **Installer Python** (version 3.7 ou supérieure)
   - Téléchargez depuis [python.org](https://www.python.org/downloads/)

2. **Installer les dépendances**
   ```bash
   pip install -r requirements.txt
   ```

   Ou installez manuellement :
   ```bash
   pip install moviepy Pillow numpy imageio imageio-ffmpeg
   ```

## Utilisation

### Utilisation de base
```bash
python quicktime_to_gif.py video.mov
```

### Options disponibles

```bash
python quicktime_to_gif.py video.mov [options]
```

**Options :**
- `-o, --output` : Spécifier le nom du fichier de sortie
- `--fps` : Définir les images par seconde (défaut: 10)
- `--resize` : Facteur de redimensionnement (défaut: 1.0)
- `--max-duration` : Durée maximale en secondes
- `--list-formats` : Afficher les formats supportés

### Exemples d'utilisation

1. **Conversion simple**
   ```bash
   python quicktime_to_gif.py ma_video.mov
   ```

2. **Spécifier le nom de sortie**
   ```bash
   python quicktime_to_gif.py ma_video.mov -o mon_gif.gif
   ```

3. **Réduire la taille et augmenter le FPS**
   ```bash
   python quicktime_to_gif.py ma_video.mov --resize 0.5 --fps 15
   ```

4. **Limiter la durée à 10 secondes**
   ```bash
   python quicktime_to_gif.py ma_video.mov --max-duration 10
   ```

5. **Voir les formats supportés**
   ```bash
   python quicktime_to_gif.py --list-formats
   ```

## Formats supportés

Le script supporte tous les formats vidéo compatibles avec moviepy :
- QuickTime (.mov)
- MP4 (.mp4)
- AVI (.avi)
- MKV (.mkv)
- WebM (.webm)
- Et bien d'autres...

## Conseils d'optimisation

1. **Pour des fichiers plus petits** : Utilisez `--resize 0.5` pour réduire la taille de moitié
2. **Pour une animation plus fluide** : Augmentez le FPS avec `--fps 15` ou `--fps 20`
3. **Pour des fichiers plus rapides** : Réduisez le FPS avec `--fps 5` ou `--fps 8`
4. **Pour limiter la taille** : Utilisez `--max-duration` pour tronquer la vidéo

## Dépannage

### Erreur "No module named 'moviepy'"
```bash
pip install moviepy
```

### Erreur "ffmpeg not found"
Le script utilise ffmpeg en arrière-plan. Sur Windows, il sera automatiquement téléchargé par imageio-ffmpeg.

### Fichier GIF trop volumineux
- Réduisez la résolution avec `--resize 0.3`
- Diminuez le FPS avec `--fps 5`
- Limitez la durée avec `--max-duration`

## Fonctionnalités

- Conversion automatique de QuickTime vers GIF
- Redimensionnement configurable
- Contrôle du FPS (images par seconde)
- Limitation de la durée
- Gestion d'erreurs robuste
- Interface en ligne de commande intuitive
- Support de multiples formats vidéo 