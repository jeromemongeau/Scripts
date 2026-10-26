#!/usr/bin/env python3
"""
Script simple: extrait toutes les web queries du fichier JSON et les met dans une liste texte.
"""

import json
import argparse


def extract_queries_from_json(json_file, output_file=None):
    """
    Extrait toutes les web queries du fichier JSON et les sauvegarde dans un fichier texte.
    """
    try:
        with open(json_file, "r", encoding="utf-8") as f:
            data = json.load(f)
    except FileNotFoundError:
        print(f"[ERROR] Fichier introuvable: {json_file}")
        return
    except json.JSONDecodeError as e:
        print(f"[ERROR] Erreur de lecture JSON: {e}")
        return

    all_queries = []
    
    for item in data["items"]:
        if item["web_queries"] and item["error"] is None:
            # Diviser les queries par ligne et nettoyer
            queries = [q.strip() for q in item["web_queries"].split('\n') if q.strip()]
            all_queries.extend(queries)
    
    # Dédupliquer en gardant l'ordre
    unique_queries = []
    seen = set()
    for query in all_queries:
        if query not in seen:
            unique_queries.append(query)
            seen.add(query)
    
    # Générer le nom de fichier de sortie
    if not output_file:
        output_file = json_file.replace('.json', '_queries_list.txt')
    
    # Sauvegarder
    try:
        with open(output_file, "w", encoding="utf-8") as f:
            for query in unique_queries:
                f.write(query + "\n")
        
        print(f"[SUCCESS] {len(unique_queries)} queries uniques extraites et sauvegardées dans: {output_file}")
        print(f"[INFO] Total queries avant déduplication: {len(all_queries)}")
        print(f"[INFO] Queries dupliquées supprimées: {len(all_queries) - len(unique_queries)}")
        
    except Exception as e:
        print(f"[ERROR] Erreur de sauvegarde: {e}")


def main():
    parser = argparse.ArgumentParser(description="Extrait les web queries d'un fichier JSON vers une liste texte")
    parser.add_argument("--input", "-i", default="web_queries_from_enhanced_20250929_200808.json", help="Fichier JSON d'entrée")
    parser.add_argument("--output", "-o", help="Fichier de sortie (défaut: auto-généré)")
    args = parser.parse_args()

    extract_queries_from_json(args.input, args.output)


if __name__ == "__main__":
    main()
