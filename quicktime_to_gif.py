#!/usr/bin/env python3
"""
Script pour convertir des vidéos QuickTime en GIF
Utilise moviepy pour la conversion vidéo et Pillow pour le traitement d'image
"""

import os
import sys
import argparse
from pathlib import Path
from moviepy.editor import VideoFileClip
from PIL import Image
import tempfile

def convert_quicktime_to_gif(input_path, output_path=None, fps=10, resize_factor=1.0, max_duration=None):
    """
    Convertit une vidéo QuickTime en GIF
    
    Args:
        input_path (str): Chemin vers le fichier vidéo d'entrée
        output_path (str): Chemin vers le fichier GIF de sortie (optionnel)
        fps (int): Images par seconde pour le GIF (défaut: 10)
        resize_factor (float): Facteur de redimensionnement (défaut: 1.0)
        max_duration (float): Durée maximale en secondes (optionnel)
    
    Returns:
        str: Chemin vers le fichier GIF créé
    """
    
    # Vérifier que le fichier d'entrée existe
    if not os.path.exists(input_path):
        raise FileNotFoundError(f"Le fichier {input_path} n'existe pas")
    
    # Déterminer le nom du fichier de sortie si non spécifié
    if output_path is None:
        input_file = Path(input_path)
        output_path = input_file.with_suffix('.gif')
    
    print(f"Conversion de {input_path} vers {output_path}")
    print(f"Paramètres: FPS={fps}, Redimensionnement={resize_factor}x")
    
    try:
        # Charger la vidéo
        print("Chargement de la vidéo...")
        video = VideoFileClip(input_path)
        
        # Appliquer la durée maximale si spécifiée
        if max_duration and video.duration > max_duration:
            print(f"Troncature de la vidéo à {max_duration} secondes")
            video = video.subclip(0, max_duration)
        
        # Redimensionner si nécessaire
        if resize_factor != 1.0:
            new_width = int(video.w * resize_factor)
            new_height = int(video.h * resize_factor)
            print(f"Redimensionnement à {new_width}x{new_height}")
            video = video.resize((new_width, new_height))
        
        # Convertir en GIF
        print("Conversion en GIF...")
        video.write_gif(
            output_path,
            fps=fps,
            verbose=False,
            logger=None
        )
        
        # Fermer la vidéo pour libérer les ressources
        video.close()
        
        # Vérifier la taille du fichier de sortie
        output_size = os.path.getsize(output_path) / (1024 * 1024)  # MB
        print(f"Conversion terminée! Taille du fichier: {output_size:.2f} MB")
        
        return output_path
        
    except Exception as e:
        print(f"Erreur lors de la conversion: {str(e)}")
        raise

def main():
    """Fonction principale avec interface en ligne de commande"""
    
    parser = argparse.ArgumentParser(
        description="Convertit une vidéo QuickTime en GIF",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Exemples d'utilisation:
  python quicktime_to_gif.py video.mov
  python quicktime_to_gif.py video.mov -o output.gif
  python quicktime_to_gif.py video.mov --fps 15 --resize 0.5
  python quicktime_to_gif.py video.mov --max-duration 10
        """
    )
    
    parser.add_argument(
        'input_file',
        help='Chemin vers le fichier vidéo QuickTime (.mov, .mp4, etc.)'
    )
    
    parser.add_argument(
        '-o', '--output',
        help='Chemin vers le fichier GIF de sortie (défaut: même nom avec extension .gif)'
    )
    
    parser.add_argument(
        '--fps',
        type=int,
        default=10,
        help='Images par seconde pour le GIF (défaut: 10)'
    )
    
    parser.add_argument(
        '--resize',
        type=float,
        default=1.0,
        help='Facteur de redimensionnement (défaut: 1.0, 0.5 = moitié de la taille)'
    )
    
    parser.add_argument(
        '--max-duration',
        type=float,
        help='Durée maximale en secondes (optionnel)'
    )
    
    parser.add_argument(
        '--list-formats',
        action='store_true',
        help='Afficher les formats vidéo supportés'
    )
    
    args = parser.parse_args()
    
    # Afficher les formats supportés si demandé
    if args.list_formats:
        print("Formats vidéo supportés:")
        print("- QuickTime (.mov)")
        print("- MP4 (.mp4)")
        print("- AVI (.avi)")
        print("- MKV (.mkv)")
        print("- WebM (.webm)")
        print("- Et tous les autres formats supportés par moviepy")
        return
    
    try:
        # Effectuer la conversion
        output_file = convert_quicktime_to_gif(
            input_path=args.input_file,
            output_path=args.output,
            fps=args.fps,
            resize_factor=args.resize,
            max_duration=args.max_duration
        )
        
        print(f"GIF créé avec succès: {output_file}")
        
    except FileNotFoundError as e:
        print(f"Erreur: {e}")
        sys.exit(1)
    except Exception as e:
        print(f"Erreur inattendue: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main() 