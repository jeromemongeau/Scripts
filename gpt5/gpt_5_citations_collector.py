#!/usr/bin/env python3
"""
Script pour recueillir les citations depuis l'outil de recherche web d'OpenAI.
Lit un fichier de requêtes (une par ligne), interroge GPT-5 avec l'outil web_search
et extrait les citations des réponses pour les sauvegarder en JSON et Markdown.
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


def extract_citations_from_content(content):
    """
    Extrait les citations du contenu de réponse.
    Recherche les patterns de citations typiques.
    """
    if not content:
        return []
    
    citations = []
    
    # Pattern pour les citations avec guillemets
    quote_patterns = [
        r'"([^"]{20,200})"',  # Citations entre guillemets doubles
        r"'([^']{20,200})'",  # Citations entre guillemets simples
        r'«\s*([^»]{20,200})\s*»',  # Citations françaises
        r'„([^"]{20,200})"',  # Citations allemandes
    ]
    
    for pattern in quote_patterns:
        matches = re.findall(pattern, content, re.IGNORECASE | re.MULTILINE)
        citations.extend(matches)
    
    # Pattern pour les citations avec attribution (ex: "Citation" - Auteur)
    attribution_pattern = r'"([^"]{20,200})"\s*[-–—]\s*([A-Za-zÀ-ÿ\s\.]{2,50})'
    attribution_matches = re.findall(attribution_pattern, content, re.IGNORECASE | re.MULTILINE)
    
    for quote, author in attribution_matches:
        citations.append(f'"{quote}" - {author.strip()}')
    
    # Pattern pour les citations numérotées (ex: 1. "Citation")
    numbered_pattern = r'\d+\.\s*"([^"]{20,200})"'
    numbered_matches = re.findall(numbered_pattern, content, re.IGNORECASE | re.MULTILINE)
    citations.extend(numbered_matches)
    
    # Nettoyer et dédupliquer
    cleaned_citations = []
    seen = set()
    
    for citation in citations:
        cleaned = sanitize_text(citation).strip()
        if cleaned and len(cleaned) > 10 and cleaned not in seen:
            cleaned_citations.append(cleaned)
            seen.add(cleaned)
    
    return cleaned_citations


def call_gpt5_with_web_search(prompt, model="gpt-5", index=None):
    """
    Appelle GPT-5 avec l'outil de recherche web et extrait les citations.
    Retourne (index, content, citations[], web_queries[], error)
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
            tool_choice="required",  # Force l'utilisation de l'outil
            max_completion_tokens=2000,
        )
        
        content = None
        web_queries = []
        citations = []

        if hasattr(response, "choices") and response.choices:
            choice = response.choices[0]
            
            # Contenu normal de l'assistant
            if hasattr(choice, "message") and hasattr(choice.message, "content"):
                content = choice.message.content
                if content:
                    citations = extract_citations_from_content(content)
                    if index:
                        print(f"   [{index}] 📝 {len(citations)} citation(s) extraite(s)")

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
                sanitize_text(content) if content else None, 
                citations,
                [sanitize_text(q) for q in web_queries], 
                None)
        
    except Exception as e:
        if index:
            print(f"   [{index}] ❌ Erreur: {e}")
        return (index, None, [], [], str(e))


def process_batch_parallel(queries_batch, model="gpt-5", max_workers=10):
    """
    Traite un batch de requêtes en parallèle.
    Retourne une liste de (index, content, citations, web_queries, error)
    """
    results = []
    
    with ThreadPoolExecutor(max_workers=max_workers) as executor:
        # Soumettre toutes les tâches
        future_to_index = {
            executor.submit(call_gpt5_with_web_search, query, model, idx): idx 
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


def save_citations_to_markdown(all_results, source_file, model, output_file=None):
    """
    Sauvegarde les citations dans un fichier Markdown formaté.
    """
    if not output_file:
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        output_file = f"gpt5_citations_{timestamp}.md"
    
    try:
        with open(output_file, "w", encoding="utf-8") as f:
            f.write(f"# Citations GPT-5\n\n")
            f.write(f"**Fichier source:** {source_file}\n")
            f.write(f"**Modèle:** {model}\n")
            f.write(f"**Date:** {datetime.now().strftime('%d/%m/%Y %H:%M:%S')}\n")
            f.write(f"**Nombre de requêtes traitées:** {len(all_results)}\n\n")
            
            total_citations = sum(len(result.get('citations', [])) for result in all_results)
            f.write(f"**Total de citations extraites:** {total_citations}\n\n")
            f.write("---\n\n")
            
            for result in all_results:
                idx = result.get('index', 0)
                prompt = result.get('prompt', '')
                content = result.get('content', '')
                citations = result.get('citations', [])
                error = result.get('error')
                
                f.write(f"## Requête {idx}\n\n")
                f.write(f"**Prompt:** {prompt}\n\n")
                
                if error:
                    f.write(f"**❌ Erreur:** {error}\n\n")
                else:
                    if content:
                        f.write(f"**Réponse:**\n{content}\n\n")
                    
                    if citations:
                        f.write(f"**Citations extraites ({len(citations)}):**\n\n")
                        for i, citation in enumerate(citations, 1):
                            f.write(f"{i}. {citation}\n")
                    else:
                        f.write("**Aucune citation extraite**\n")
                
                f.write("\n---\n\n")
        
        print(f"✅ Citations sauvegardées dans: {output_file}")
        return output_file
    except Exception as e:
        print(f"❌ Erreur de sauvegarde Markdown: {e}")
        return None


def main():
    parser = argparse.ArgumentParser(description="Collecteur de citations GPT-5 depuis un fichier de requêtes")
    parser.add_argument("--input", "-i", default="recherche.md", help="Fichier d'entrée (une requête par ligne)")
    parser.add_argument("--model", "-m", default="gpt-5", help="Nom du modèle à utiliser")
    parser.add_argument("--max", type=int, default=None, help="Nombre max de lignes à traiter")
    parser.add_argument("--batch-size", "-b", type=int, default=10, help="Taille du batch parallèle (défaut: 10)")
    parser.add_argument("--workers", "-w", type=int, default=10, help="Nombre de workers parallèles (défaut: 10)")
    parser.add_argument("--output", "-o", help="Nom du fichier de sortie (sans extension)")
    args = parser.parse_args()

    openai.api_key = get_api_key()

    try:
        queries = read_queries_file(args.input)
    except FileNotFoundError:
        print(f"❌ Fichier introuvable: {args.input}")
        exit(1)

    if args.max is not None:
        queries = queries[: args.max]

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    
    if args.output:
        base_name = args.output
    else:
        base_name = f"gpt5_citations_{timestamp}"
    
    json_out = f"{base_name}.json"
    md_out = f"{base_name}.md"

    all_results = []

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
        for idx, content, citations, web_q, error in batch_results:
            global_idx = batch_start + idx
            prompt = queries[global_idx - 1]
            
            print(f" → ({global_idx}/{len(queries)}) {prompt[:80]}{'...' if len(prompt) > 80 else ''}")
            if error:
                print(f"   ⚠️ Erreur: {error}")
            elif citations:
                print(f"   📝 {len(citations)} citation(s) extraite(s)")

            now_iso = datetime.utcnow().isoformat() + "Z"

            all_results.append({
                "index": global_idx,
                "prompt": prompt,
                "model": args.model,
                "content": content,
                "citations": citations,
                "web_queries": web_q,
                "error": error,
                "created_at": now_iso,
            })

    # Écriture du fichier JSON
    try:
        with open(json_out, "w", encoding="utf-8") as f:
            json.dump({
                "source_file": args.input,
                "model": args.model,
                "batch_size": args.batch_size,
                "workers": args.workers,
                "count": len(all_results),
                "total_citations": sum(len(result.get('citations', [])) for result in all_results),
                "items": all_results,
            }, f, ensure_ascii=False, indent=2)
        print(f"\n✅ Résultats sauvegardés dans: {json_out}")
    except Exception as e:
        print(f"❌ Erreur de sauvegarde JSON: {e}")

    # Écriture du fichier Markdown
    save_citations_to_markdown(all_results, args.input, args.model, md_out)

    # Statistiques finales
    total_citations = sum(len(result.get('citations', [])) for result in all_results)
    successful_requests = len([r for r in all_results if not r.get('error')])
    
    print(f"\n📊 Statistiques finales:")
    print(f"   • Requêtes traitées: {len(all_results)}")
    print(f"   • Requêtes réussies: {successful_requests}")
    print(f"   • Total citations extraites: {total_citations}")
    print(f"   • Moyenne citations/requête: {total_citations/len(all_results):.1f}")


if __name__ == "__main__":
    main()







