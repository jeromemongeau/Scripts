#!/usr/bin/env python3
"""
Script simple pour extraire uniquement les requêtes web du fichier JSON.
"""

import json
import sys

def extract_queries_only(file_path):
    """Extrait uniquement les requêtes web du fichier JSON."""
    try:
        with open(file_path, 'r', encoding='utf-8') as file:
            data = json.load(file)
    except FileNotFoundError:
        print(f"Erreur: Le fichier {file_path} n'a pas été trouvé.")
        return []
    except json.JSONDecodeError as e:
        print(f"Erreur de parsing JSON: {e}")
        return []
    
    queries = []
    
    if 'items' in data:
        for item in data['items']:
            if 'queries' in item and item['queries']:
                for query in item['queries']:
                    queries.append(query.strip())
    
    return queries

def main():
    if len(sys.argv) < 2:
        print("Usage: python extract_simple_queries.py <fichier_json>")
        print("Exemple: python extract_simple_queries.py gpt5_batch_web_queries_20250926_163124.json")
        return
    
    file_path = sys.argv[1]
    
    print("🔍 Extraction des requêtes...")
    
    queries = extract_queries_only(file_path)
    
    if not queries:
        print("❌ Aucune requête trouvée.")
        return
    
    # Afficher les requêtes
    print(f"\n=== {len(queries)} requêtes extraites ===\n")
    
    for i, query in enumerate(queries, 1):
        print(f"{i:3d}. {query}")
    
    # Sauvegarder dans un fichier simple
    output_file = file_path.replace('.json', '_simple_queries.txt')
    with open(output_file, 'w', encoding='utf-8') as f:
        for query in queries:
            f.write(f"{query}\n")
    
    print(f"\n✅ Requêtes sauvegardées dans {output_file}")

if __name__ == "__main__":
    main()
