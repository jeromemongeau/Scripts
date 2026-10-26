#!/usr/bin/env python3
"""
Script temporaire: extrait les prompts augmentés (sans erreurs 429) du JSON
et les envoie à GPT-5 pour générer des web queries.
"""

import os
import json
from datetime import datetime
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


def extract_web_queries_single(enhanced_prompt, model="gpt-4o", index=None, max_retries=3):
    """
    Extrait des web queries à partir d'un prompt amélioré.
    Retourne (index, web_queries, error)
    """
    
    system_prompt = """Tu es un expert en recherche web et en génération de requêtes de recherche.
    Ton rôle est d'extraire 3-5 requêtes de recherche web pertinentes à partir d'un prompt amélioré.
    
    Règles :
    - Génère 3-5 requêtes web concrètes et actionables
    - Les requêtes doivent être spécifiques et orientées résultats
    - Adapte le niveau de détail selon le contexte du prompt
    - Utilise des mots-clés pertinents pour le SEO
    - Chaque requête doit être sur une ligne séparée
    - Pas de numérotation, juste les requêtes pures
    
    Format de sortie attendu :
    requête 1
    requête 2
    requête 3
    requête 4
    requête 5"""

    user_prompt = f"""Prompt amélioré :
{enhanced_prompt}

Extrais 3-5 requêtes de recherche web pertinentes à partir de ce prompt amélioré."""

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
                max_completion_tokens=200
            )

            if hasattr(response, "choices") and response.choices:
                choice = response.choices[0]
                if hasattr(choice, "message") and hasattr(choice.message, "content"):
                    web_queries = choice.message.content.strip()
                    
                    if index:
                        print(f"   [{index}] [SUCCESS] Web queries extraites")
                    
                    return (index, web_queries, None)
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


def process_batch_parallel(prompts_batch, model="gpt-4o", max_workers=2):
    """
    Traite un batch de prompts en parallèle.
    Retourne une liste de (index, web_queries, error)
    """
    results = []
    
    with ThreadPoolExecutor(max_workers=max_workers) as executor:
        # Soumettre toutes les tâches
        future_to_index = {
            executor.submit(extract_web_queries_single, prompt, model, idx): idx 
            for idx, prompt in enumerate(prompts_batch, 1)
        }
        
        # Collecter les résultats au fur et à mesure
        for future in as_completed(future_to_index):
            result = future.result()
            results.append(result)
    
    # Trier par index pour maintenir l'ordre
    results.sort(key=lambda x: x[0])
    return results


def load_enhanced_prompts(json_file):
    """
    Charge les prompts améliorés depuis le fichier JSON et filtre les erreurs 429.
    Retourne une liste de (index, enhanced_prompt, original_prompt)
    """
    with open(json_file, "r", encoding="utf-8") as f:
        data = json.load(f)
    
    valid_prompts = []
    for item in data["items"]:
        # Filtrer les erreurs 429 et les prompts vides
        if (item["error"] is None and 
            item["enhanced_prompt"] is not None and 
            "429" not in str(item["error"])):
            valid_prompts.append((
                item["index"],
                item["enhanced_prompt"],
                item["original_prompt"]
            ))
    
    return valid_prompts


def main():
    parser = argparse.ArgumentParser(description="Extrait des web queries à partir des prompts améliorés")
    parser.add_argument("--input", "-i", default="enhanced_prompts_20250929_184311.json", help="Fichier JSON des prompts améliorés")
    parser.add_argument("--model", "-m", default="gpt-4o", help="Nom du modèle à utiliser")
    parser.add_argument("--max", type=int, default=None, help="Nombre max de prompts à traiter")
    parser.add_argument("--batch-size", "-b", type=int, default=2, help="Taille du batch parallèle (défaut: 2)")
    parser.add_argument("--workers", "-w", type=int, default=1, help="Nombre de workers parallèles (défaut: 1)")
    parser.add_argument("--output", "-o", help="Fichier de sortie (défaut: auto-généré)")
    args = parser.parse_args()

    openai.api_key = get_api_key()

    try:
        valid_prompts = load_enhanced_prompts(args.input)
    except FileNotFoundError:
        print(f"[ERROR] Fichier introuvable: {args.input}")
        exit(1)

    if args.max is not None:
        valid_prompts = valid_prompts[: args.max]

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    if args.output:
        output_file = args.output
    else:
        output_file = f"web_queries_from_enhanced_{timestamp}.json"

    all_results = []

    print(f"[INFO] Extraction de web queries pour {len(valid_prompts)} prompts depuis {args.input}...")
    print(f"[INFO] Batch size: {args.batch_size}, Workers: {args.workers}")
    print(f"[INFO] Modèle: {args.model}")

    # Traitement par batch
    for batch_start in range(0, len(valid_prompts), args.batch_size):
        batch_end = min(batch_start + args.batch_size, len(valid_prompts))
        batch_prompts = [(idx, prompt, orig) for idx, prompt, orig in valid_prompts[batch_start:batch_end]]
        batch_num = (batch_start // args.batch_size) + 1
        total_batches = (len(valid_prompts) + args.batch_size - 1) // args.batch_size
        
        print(f"\n[BATCH] Batch {batch_num}/{total_batches} ({len(batch_prompts)} prompts)")
        
        # Extraire seulement les prompts pour le traitement
        prompts_only = [prompt for _, prompt, _ in batch_prompts]
        
        # Traitement parallèle du batch
        batch_results = process_batch_parallel(prompts_only, args.model, args.workers)
        
        # Délai entre les batches pour éviter le rate limiting
        if batch_num < total_batches:
            delay = random.uniform(3, 6)
            print(f"[INFO] Délai de {delay:.1f}s avant le prochain batch...")
            time.sleep(delay)
        
        # Traitement des résultats du batch
        for i, (idx, web_queries, error) in enumerate(batch_results):
            original_idx, enhanced_prompt, original_prompt = batch_prompts[i]
            
            print(f" -> ({original_idx}) {original_prompt[:60]}{'...' if len(original_prompt) > 60 else ''}")
            if error:
                print(f"   [ERROR] Erreur: {error}")

            now_iso = datetime.now().isoformat() + "Z"

            all_results.append({
                "index": original_idx,
                "original_prompt": original_prompt,
                "enhanced_prompt": enhanced_prompt,
                "web_queries": web_queries,
                "model": args.model,
                "error": error,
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
                "extraction_criteria": {
                    "description": "Extraction de 3-5 web queries par prompt amélioré",
                    "filtered_429_errors": True,
                    "max_queries_per_prompt": 5
                },
                "items": all_results,
            }, f, ensure_ascii=False, indent=2)
        print(f"\n[SUCCESS] Web queries sauvegardées dans: {output_file}")
    except Exception as e:
        print(f"[ERROR] Erreur de sauvegarde: {e}")

    # Affichage des statistiques
    successful = len([r for r in all_results if r["web_queries"]])
    failed = len([r for r in all_results if r["error"]])
    
    print(f"\n[STATS] Statistiques:")
    print(f"   [SUCCESS] Réussis: {successful}")
    print(f"   [ERROR] Échecs: {failed}")
    
    # Sauvegarder aussi un fichier texte simple avec juste les queries
    txt_file = output_file.replace('.json', '_queries.txt')
    try:
        with open(txt_file, "w", encoding="utf-8") as f:
            for result in all_results:
                if result["web_queries"]:
                    f.write(f"=== Prompt {result['index']}: {result['original_prompt']} ===\n")
                    f.write(result["web_queries"])
                    f.write("\n\n")
        print(f"[SUCCESS] Fichier texte sauvegardé: {txt_file}")
    except Exception as e:
        print(f"[ERROR] Erreur sauvegarde texte: {e}")


if __name__ == "__main__":
    main()
