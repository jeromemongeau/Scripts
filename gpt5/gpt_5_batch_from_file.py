#!/usr/bin/env python3
"""
Script batch: lit un fichier de requêtes (une par ligne), interroge GPT-5
et enregistre deux fichiers JSON:
 - réponses normales
 - requêtes web (tool calls) utilisées par le modèle
"""

import os
import json
from datetime import datetime
import re
import unicodedata
import argparse
import asyncio
import aiohttp
from concurrent.futures import ThreadPoolExecutor, as_completed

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
            print("❌ Erreur: Aucune clé API trouvée")
            print("📝 Veuillez configurer votre clé API dans config.py ou .env")
            exit(1)

    if api_key == "your_openai_api_key_here":
        print("❌ Erreur: Clé API non configurée")
        print("📝 Veuillez remplacer 'your_openai_api_key_here' par votre vraie clé API dans config.py")
        exit(1)
    return api_key


def sanitize_text(text):
    if not isinstance(text, str):
        text = str(text)
    normalized = unicodedata.normalize("NFC", text)
    cleaned = re.sub(r"[\x00-\x08\x0B-\x0C\x0E-\x1F\x7F]", "", normalized)
    return cleaned


def call_gpt5_single(prompt, model="gpt-5", index=None):
    """
    Appelle GPT-5 avec un outil de recherche web déclaré.
    Retourne (index, assistant_content, web_search_queries[], error)
    """
    tools = [
        {
            "type": "function",
            "function": {
                "name": "web_search",
                "description": "Recherche des informations sur le web",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "query": {
                            "type": "string",
                            "description": "La requête de recherche"
                        }
                    },
                    "required": ["query"]
                }
            }
        }
    ]

    try:
        response = openai.chat.completions.create(
            model=model,
            messages=[{"role": "user", "content": prompt}],
            tools=tools,
            tool_choice="required",  # Force l'utilisation d'un outil
            max_completion_tokens=1000,
        )

        assistant_content = None
        web_queries = []

        if hasattr(response, "choices") and response.choices:
            choice = response.choices[0]
            # Contenu normal de l'assistant
            if hasattr(choice, "message") and hasattr(choice.message, "content"):
                assistant_content = choice.message.content

            # Tool calls pour la recherche web
            if hasattr(choice, "message") and hasattr(choice.message, "tool_calls") and choice.message.tool_calls:
                if index:
                    print(f"   [{index}] 🔍 {len(choice.message.tool_calls)} tool call(s) détecté(s)")
                for tool_call in choice.message.tool_calls:
                    if hasattr(tool_call, "function") and tool_call.function:
                        if index:
                            print(f"   [{index}] 📋 Fonction: {tool_call.function.name}")
                        try:
                            args = json.loads(tool_call.function.arguments)
                            if "query" in args:
                                web_queries.append(args["query"])
                                if index:
                                    print(f"   [{index}] ✅ Requête web: {args['query']}")
                        except (json.JSONDecodeError, KeyError) as e:
                            if index:
                                print(f"   [{index}] ❌ Erreur parsing tool call: {e}")
                            continue
            else:
                if index:
                    print(f"   [{index}] ⚠️ Aucun tool call détecté")

        return (index, 
                sanitize_text(assistant_content) if assistant_content else None, 
                [sanitize_text(q) for q in web_queries], 
                None)
        
    except Exception as e:
        if index:
            print(f"   [{index}] ❌ Erreur: {e}")
        return (index, None, [], str(e))


def process_batch_parallel(queries_batch, model="gpt-5", max_workers=10):
    """
    Traite un batch de requêtes en parallèle.
    Retourne une liste de (index, content, web_queries, error)
    """
    results = []
    
    with ThreadPoolExecutor(max_workers=max_workers) as executor:
        # Soumettre toutes les tâches
        future_to_index = {
            executor.submit(call_gpt5_single, query, model, idx): idx 
            for idx, query in enumerate(queries_batch, 1)
        }
        
        # Collecter les résultats au fur et à mesure
        for future in as_completed(future_to_index):
            result = future.result()
            results.append(result)
    
    # Trier par index pour maintenir l'ordre
    results.sort(key=lambda x: x[0])
    return results


def read_queries_file(path):
    with open(path, "r", encoding="utf-8") as f:
        lines = [line.strip() for line in f.readlines()]
    # Filtrer les lignes vides
    return [line for line in lines if line]


def read_enhanced_prompts_json(path):
    """
    Lit un fichier JSON de prompts améliorés et extrait les enhanced_prompt.
    Retourne une liste de (index, original_prompt, enhanced_prompt)
    """
    with open(path, "r", encoding="utf-8") as f:
        data = json.load(f)
    
    prompts = []
    for item in data.get("items", []):
        if item.get("enhanced_prompt") and not item.get("error"):
            prompts.append((
                item.get("index", 0),
                item.get("original_prompt", ""),
                item.get("enhanced_prompt", "")
            ))
    
    return prompts


def main():
    parser = argparse.ArgumentParser(description="Batch GPT-5 depuis un fichier de requêtes (une par ligne) ou JSON de prompts améliorés")
    parser.add_argument("--input", "-i", default="recherche.md", help="Fichier d'entrée (une requête par ligne ou JSON de prompts améliorés)")
    parser.add_argument("--model", "-m", default="gpt-5", help="Nom du modèle à utiliser")
    parser.add_argument("--max", type=int, default=None, help="Nombre max de lignes à traiter")
    parser.add_argument("--batch-size", "-b", type=int, default=10, help="Taille du batch parallèle (défaut: 10)")
    parser.add_argument("--workers", "-w", type=int, default=10, help="Nombre de workers parallèles (défaut: 10)")
    parser.add_argument("--json", action="store_true", help="Traiter le fichier d'entrée comme un JSON de prompts améliorés")
    args = parser.parse_args()

    openai.api_key = get_api_key()

    try:
        if args.json or args.input.endswith('.json'):
            # Mode JSON : lire les prompts améliorés
            enhanced_prompts = read_enhanced_prompts_json(args.input)
            queries = [prompt[2] for prompt in enhanced_prompts]  # enhanced_prompt
            original_prompts = {prompt[0]: prompt[1] for prompt in enhanced_prompts}  # index -> original
            print(f"📄 Mode JSON détecté: {len(queries)} prompts améliorés chargés")
        else:
            # Mode texte : lire ligne par ligne
            queries = read_queries_file(args.input)
            original_prompts = {}
            print(f"📄 Mode texte détecté: {len(queries)} requêtes chargées")
    except FileNotFoundError:
        print(f"❌ Fichier introuvable: {args.input}")
        exit(1)
    except json.JSONDecodeError as e:
        print(f"❌ Erreur de parsing JSON: {e}")
        exit(1)

    if args.max is not None:
        queries = queries[: args.max]

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    responses_out = f"gpt5_batch_responses_{timestamp}.json"
    web_out = f"gpt5_batch_web_queries_{timestamp}.json"

    all_responses = []
    all_web_queries = []

    print(f"🔄 Traitement de {len(queries)} requêtes depuis {args.input}...")
    print(f"📦 Batch size: {args.batch_size}, Workers: {args.workers}")

    # Traitement par batch
    for batch_start in range(0, len(queries), args.batch_size):
        batch_end = min(batch_start + args.batch_size, len(queries))
        batch_queries = queries[batch_start:batch_end]
        batch_num = (batch_start // args.batch_size) + 1
        total_batches = (len(queries) + args.batch_size - 1) // args.batch_size
        
        print(f"\n📦 Batch {batch_num}/{total_batches} ({len(batch_queries)} requêtes)")
        
        # Traitement parallèle du batch
        batch_results = process_batch_parallel(batch_queries, args.model, args.workers)
        
        # Traitement des résultats du batch
        for idx, content, web_q, error in batch_results:
            global_idx = batch_start + idx
            prompt = queries[global_idx - 1]
            original_prompt = original_prompts.get(global_idx, prompt)
            
            print(f" → ({global_idx}/{len(queries)}) {prompt[:80]}{'...' if len(prompt) > 80 else ''}")
            if error:
                print(f"   ⚠️ Erreur: {error}")

            now_iso = datetime.now().isoformat() + "Z"

            all_responses.append({
                "index": global_idx,
                "original_prompt": original_prompt,
                "enhanced_prompt": prompt if original_prompt != prompt else None,
                "model": args.model,
                "content": content,
                "error": error,
                "created_at": now_iso,
            })

            all_web_queries.append({
                "index": global_idx,
                "original_prompt": original_prompt,
                "enhanced_prompt": prompt if original_prompt != prompt else None,
                "model": args.model,
                "queries": web_q,
                "error": error,
                "created_at": now_iso,
            })

    # Écriture des fichiers JSON
    try:
        with open(responses_out, "w", encoding="utf-8") as f:
            json.dump({
                "source_file": args.input,
                "model": args.model,
                "batch_size": args.batch_size,
                "workers": args.workers,
                "count": len(all_responses),
                "items": all_responses,
            }, f, ensure_ascii=False, indent=2)
        print(f"\n✅ Réponses sauvegardées dans: {responses_out}")
    except Exception as e:
        print(f"❌ Erreur de sauvegarde des réponses: {e}")

    try:
        with open(web_out, "w", encoding="utf-8") as f:
            json.dump({
                "source_file": args.input,
                "model": args.model,
                "batch_size": args.batch_size,
                "workers": args.workers,
                "count": len(all_web_queries),
                "items": all_web_queries,
            }, f, ensure_ascii=False, indent=2)
        print(f"✅ Requêtes web sauvegardées dans: {web_out}")
    except Exception as e:
        print(f"❌ Erreur de sauvegarde des requêtes web: {e}")


if __name__ == "__main__":
    main()


