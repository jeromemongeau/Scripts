#!/usr/bin/env python3
"""
Script batch: lit un fichier de requêtes (une par ligne), demande à GPT-5 d'améliorer chaque prompt
en inventant un persona spécifique, analysant les Jobs To Be Done selon 9 dimensions, 
en inventant un contexte spécifique, en ajoutant des questions utilisateur, 
et en limitant la sortie à 750 caractères.
"""

import os
import json
from datetime import datetime
import re
import unicodedata
import argparse
from concurrent.futures import ThreadPoolExecutor, as_completed
import time
import random

import openai
from dotenv import load_dotenv


# Chargement des variables d'environnement
load_dotenv()


def get_api_key():
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        try:
            from config import OPENAI_API_KEY
            api_key = OPENAI_API_KEY
        except ImportError:
            print("[ERROR] Erreur: Aucune clé API trouvée")
            print("[INFO] Veuillez configurer votre clé API dans config.py ou .env")
            exit(1)

    if api_key == "your_openai_api_key_here":
        print("[ERROR] Erreur: Clé API non configurée")
        print("[INFO] Veuillez remplacer 'your_openai_api_key_here' par votre vraie clé API dans config.py")
        exit(1)
    return api_key


def sanitize_text(text):
    if not isinstance(text, str):
        text = str(text)
    normalized = unicodedata.normalize("NFC", text)
    cleaned = re.sub(r"[\x00-\x08\x0B-\x0C\x0E-\x1F\x7F]", "", normalized)
    return cleaned


def enhance_prompt_single(original_prompt, model="gpt-4o", index=None, max_retries=3):
    """
    Améliore un prompt en analysant les Jobs To Be Done selon 9 dimensions.
    Retourne (index, enhanced_prompt, error)
    """
    
    system_prompt = """Tu es un expert en Jobs To Be Done (JTBD) et en prompt engineering. 
    Ton rôle est d'améliorer des prompts de recherche en :
    1. Inventant un persona spécifique et réaliste pour cette recherche
    2. Analysant les intentions sous-jacentes selon 9 dimensions JTBD
    3. Inventant un contexte spécifique et réaliste pour cette recherche
    4. Ajoutant 2-3 questions que l'utilisateur pourrait se poser

    DIMENSIONS JTBD À ANALYSER :
    1. FONCTIONNELLE : Que veut accomplir concrètement la personne ?
    2. ÉMOTIONNELLE : Quels sentiments veut-elle ressentir ?
    3. SOCIALE : Comment veut-elle être perçue par les autres ?
    4. CONTEXTUELLE : Dans quel contexte spécifique se trouve-t-elle ?
    5. PROSPECTIVE : Quels objectifs futurs vise-t-elle ?
    6. IDENTITAIRE : Comment cela s'aligne avec son identité ?
    7. TRANSITOIRE : Quel changement de situation cherche-t-elle ?
    8. SYMBOLIQUE : Que représente symboliquement cette recherche ?
    9. OPPORTUNISTE : Quelles opportunités veut-elle saisir ?

    STRUCTURE DU PROMPT AMÉLIORÉ :
    - Persona inventé (profil détaillé : âge, profession, situation, motivations)
    - Contexte inventé (2-3 phrases décrivant une situation spécifique)
    - Prompt original enrichi avec les intentions JTBD
    - 2-3 questions que l'utilisateur pourrait se poser

    Le prompt amélioré doit être plus riche, plus précis et plus orienté résultats.
    LIMITE ABSOLUE : 750 caractères maximum."""

    user_prompt = f"""Prompt original : "{original_prompt}"

    Améliore ce prompt en :
    1. Inventant un persona spécifique et réaliste (profil détaillé : âge, profession, situation, motivations)
    2. Inventant un contexte spécifique et réaliste pour cette recherche
    3. Analysant les Jobs To Be Done sous-jacents selon les 9 dimensions
    4. Enrichissant le prompt avec ces intentions cachées
    5. Ajoutant 2-3 questions pertinentes que l'utilisateur pourrait se poser

    Structure attendue : [Persona] + [Contexte] + [Prompt enrichi] + [Questions]"""

    for attempt in range(max_retries):
        try:
            # Ajouter un délai aléatoire pour éviter le rate limiting
            if attempt > 0:
                delay = random.uniform(2, 5) * (2 ** attempt)  # Délai exponentiel
                if index:
                    print(f"   [{index}] [RETRY] Tentative {attempt + 1}/{max_retries} dans {delay:.1f}s...")
                time.sleep(delay)
            elif index:
                # Délai initial pour éviter de surcharger l'API
                time.sleep(random.uniform(0.5, 1.5))
            
            response = openai.chat.completions.create(
                model=model,
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": user_prompt}
                ],
                max_completion_tokens=300
            )

            if hasattr(response, "choices") and response.choices:
                choice = response.choices[0]
                if hasattr(choice, "message") and hasattr(choice.message, "content"):
                    enhanced_prompt = choice.message.content.strip()
                    
                    # Vérifier la limite de 750 caractères
                    if len(enhanced_prompt) > 750:
                        enhanced_prompt = enhanced_prompt[:747] + "..."
                        if index:
                            print(f"   [{index}] [WARNING] Prompt tronqué à 750 caractères")
                    
                    if index:
                        print(f"   [{index}] [SUCCESS] Prompt amélioré ({len(enhanced_prompt)} caractères)")
                    
                    return (index, sanitize_text(enhanced_prompt), None)
                else:
                    if index:
                        print(f"   [{index}] [ERROR] Aucun contenu dans la réponse")
                    return (index, None, "Aucun contenu dans la réponse")
            else:
                if index:
                    print(f"   [{index}] [ERROR] Aucune réponse valide")
                return (index, None, "Aucune réponse valide")
            
        except Exception as e:
            error_str = str(e)
            
            # Vérifier si c'est une erreur de rate limiting
            if "429" in error_str or "rate_limit" in error_str.lower():
                if attempt < max_retries - 1:
                    if index:
                        print(f"   [{index}] [RATE_LIMIT] Erreur 429, retry dans {random.uniform(5, 10):.1f}s...")
                    time.sleep(random.uniform(5, 10))
                    continue
                else:
                    if index:
                        print(f"   [{index}] [ERROR] Rate limit atteint après {max_retries} tentatives")
                    return (index, None, f"Rate limit atteint après {max_retries} tentatives: {error_str}")
            else:
                # Autre type d'erreur
                if index:
                    print(f"   [{index}] [ERROR] Erreur: {error_str}")
                return (index, None, error_str)
    
    # Si on arrive ici, toutes les tentatives ont échoué
    if index:
        print(f"   [{index}] [ERROR] Échec après {max_retries} tentatives")
    return (index, None, f"Échec après {max_retries} tentatives")


def process_batch_parallel(prompts_batch, model="gpt-4o", max_workers=5):
    """
    Traite un batch de prompts en parallèle.
    Retourne une liste de (index, enhanced_prompt, error)
    """
    results = []
    
    with ThreadPoolExecutor(max_workers=max_workers) as executor:
        # Soumettre toutes les tâches
        future_to_index = {
            executor.submit(enhance_prompt_single, prompt, model, idx): idx 
            for idx, prompt in enumerate(prompts_batch, 1)
        }
        
        # Collecter les résultats au fur et à mesure
        for future in as_completed(future_to_index):
            result = future.result()
            results.append(result)
    
    # Trier par index pour maintenir l'ordre
    results.sort(key=lambda x: x[0])
    return results


def read_prompts_file(path):
    with open(path, "r", encoding="utf-8") as f:
        lines = [line.strip() for line in f.readlines()]
    # Filtrer les lignes vides
    return [line for line in lines if line]


def main():
    parser = argparse.ArgumentParser(description="Améliore les prompts en analysant les Jobs To Be Done")
    parser.add_argument("--input", "-i", default="recherche.md", help="Fichier d'entrée (un prompt par ligne)")
    parser.add_argument("--model", "-m", default="gpt-4o", help="Nom du modèle à utiliser")
    parser.add_argument("--max", type=int, default=None, help="Nombre max de lignes à traiter")
    parser.add_argument("--batch-size", "-b", type=int, default=3, help="Taille du batch parallèle (défaut: 3)")
    parser.add_argument("--workers", "-w", type=int, default=2, help="Nombre de workers parallèles (défaut: 2)")
    parser.add_argument("--output", "-o", help="Fichier de sortie (défaut: auto-généré)")
    args = parser.parse_args()

    openai.api_key = get_api_key()

    try:
        prompts = read_prompts_file(args.input)
    except FileNotFoundError:
        print(f"[ERROR] Fichier introuvable: {args.input}")
        exit(1)

    if args.max is not None:
        prompts = prompts[: args.max]

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    if args.output:
        output_file = args.output
    else:
        output_file = f"enhanced_prompts_{timestamp}.json"

    all_results = []

    print(f"[INFO] Amélioration de {len(prompts)} prompts depuis {args.input}...")
    print(f"[INFO] Batch size: {args.batch_size}, Workers: {args.workers}")
    print(f"[INFO] Limite: 750 caractères par prompt amélioré")

    # Traitement par batch
    for batch_start in range(0, len(prompts), args.batch_size):
        batch_end = min(batch_start + args.batch_size, len(prompts))
        batch_prompts = prompts[batch_start:batch_end]
        batch_num = (batch_start // args.batch_size) + 1
        total_batches = (len(prompts) + args.batch_size - 1) // args.batch_size
        
        print(f"\n[BATCH] Batch {batch_num}/{total_batches} ({len(batch_prompts)} prompts)")
        
        # Traitement parallèle du batch
        batch_results = process_batch_parallel(batch_prompts, args.model, args.workers)
        
        # Délai entre les batches pour éviter le rate limiting
        if batch_num < total_batches:
            delay = random.uniform(3, 6)
            print(f"[INFO] Délai de {delay:.1f}s avant le prochain batch...")
            time.sleep(delay)
        
        # Traitement des résultats du batch
        for idx, enhanced_prompt, error in batch_results:
            global_idx = batch_start + idx
            original_prompt = prompts[global_idx - 1]
            
            print(f" -> ({global_idx}/{len(prompts)}) {original_prompt[:60]}{'...' if len(original_prompt) > 60 else ''}")
            if error:
                print(f"   [ERROR] Erreur: {error}")

            now_iso = datetime.now().isoformat() + "Z"

            all_results.append({
                "index": global_idx,
                "original_prompt": original_prompt,
                "enhanced_prompt": enhanced_prompt,
                "model": args.model,
                "error": error,
                "character_count": len(enhanced_prompt) if enhanced_prompt else 0,
                "created_at": now_iso,
            })

    # Écriture du fichier JSON
    try:
        with open(output_file, "w", encoding="utf-8") as f:
            json.dump({
                "source_file": args.input,
                "model": args.model,
                "batch_size": args.batch_size,
                "workers": args.workers,
                "count": len(all_results),
                "enhancement_criteria": {
                    "structure": [
                        "Persona inventé (profil détaillé : âge, profession, situation, motivations)",
                        "Contexte inventé (2-3 phrases décrivant une situation spécifique)",
                        "Prompt original enrichi avec les intentions JTBD",
                        "2-3 questions que l'utilisateur pourrait se poser"
                    ],
                    "jtbd_dimensions": [
                        "Fonctionnelle", "Émotionnelle", "Sociale", "Contextuelle",
                        "Prospective", "Identitaire", "Transitoire", "Symbolique", "Opportuniste"
                    ],
                    "max_characters": 750
                },
                "items": all_results,
            }, f, ensure_ascii=False, indent=2)
        print(f"\n[SUCCESS] Prompts améliorés sauvegardés dans: {output_file}")
    except Exception as e:
        print(f"[ERROR] Erreur de sauvegarde: {e}")

    # Affichage des statistiques
    successful = len([r for r in all_results if r["enhanced_prompt"]])
    failed = len([r for r in all_results if r["error"]])
    avg_length = sum(r["character_count"] for r in all_results if r["enhanced_prompt"]) / max(successful, 1)
    
    print(f"\n[STATS] Statistiques:")
    print(f"   [SUCCESS] Réussis: {successful}")
    print(f"   [ERROR] Échecs: {failed}")
    print(f"   [INFO] Longueur moyenne: {avg_length:.0f} caractères")


if __name__ == "__main__":
    main()
