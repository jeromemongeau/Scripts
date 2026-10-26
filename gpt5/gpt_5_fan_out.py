#!/usr/bin/env python3
"""
Script simplifié pour extraire les requêtes de recherche de GPT-5.
"""

import openai
import os
import json
import re
import unicodedata
from datetime import datetime
from dotenv import load_dotenv

# Try to load from .env file first
load_dotenv()

# Set up API key (try .env first, then config.py)
api_key = os.getenv('OPENAI_API_KEY')

if not api_key:
    # Fallback to config.py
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

openai.api_key = api_key

def extract_search_queries(prompt):
    """
    Envoie un prompt à GPT-5 et extrait uniquement les requêtes de recherche.
    
    Args:
        prompt: Le prompt de recherche à envoyer
        
    Returns:
        List des requêtes de recherche ou None si erreur
    """
    try:
        # Configuration de l'outil de recherche web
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
        
        response = openai.chat.completions.create(
            model="gpt-5",
            messages=[{"role": "user", "content": prompt}],
            tools=tools,
            tool_choice="auto",
            max_completion_tokens=1000
        )
        
        # Extraire uniquement les requêtes de recherche
        queries = []
        
        if hasattr(response, 'choices') and response.choices:
            choice = response.choices[0]
            if hasattr(choice, 'message') and hasattr(choice.message, 'tool_calls') and choice.message.tool_calls:
                for tool_call in choice.message.tool_calls:
                    if hasattr(tool_call, 'function') and tool_call.function:
                        try:
                            # Parser les arguments JSON pour extraire la requête
                            args = json.loads(tool_call.function.arguments)
                            if 'query' in args:
                                queries.append(args['query'])
                        except (json.JSONDecodeError, KeyError):
                            continue
        
        return queries if queries else None
        
    except Exception as e:
        print(f"❌ Erreur lors de l'appel à GPT-5: {e}")
        return None

def save_queries_to_markdown(queries, prompt, filename=None):
    """
    Sauvegarde les requêtes de recherche dans un fichier Markdown.
    
    Args:
        queries: List des requêtes de recherche
        prompt: Le prompt original utilisé
        filename: Nom du fichier (optionnel, généré automatiquement si non fourni)
    """
    if not filename:
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"gpt5_queries_{timestamp}.md"
    
    try:
        with open(filename, 'w', encoding='utf-8') as f:
            f.write(f"# Requêtes de recherche GPT-5\n\n")
            f.write(f"**Prompt original:** {prompt}\n\n")
            f.write(f"**Date:** {datetime.now().strftime('%d/%m/%Y %H:%M:%S')}\n\n")
            f.write(f"**Nombre de requêtes:** {len(queries)}\n\n")
            f.write("---\n\n")
            
            for query in queries:
                f.write(f"- {sanitize_text(query)}\n")
        
        print(f"✅ Requêtes sauvegardées dans: {filename}")
        return filename
    except Exception as e:
        print(f"❌ Erreur lors de la sauvegarde: {e}")
        return None

# Nettoie les caractères de contrôle et normalise les accents
def sanitize_text(text):
    if not isinstance(text, str):
        text = str(text)
    normalized = unicodedata.normalize("NFC", text)
    # Retire les caractères de contrôle sauf tabulation, retour chariot et newline
    cleaned = re.sub(r"[\x00-\x08\x0B-\x0C\x0E-\x1F\x7F]", "", normalized)
    return cleaned

# Exemple d'utilisation
if __name__ == "__main__":
    prompt = "Quel serait un bon cadeau de noel a faire a mon frere en 2025 qui aime les jeux de société ? Recherche des informations récentes sur le web."
    
    print("🔄 Extraction des requêtes de recherche GPT-5...")
    queries = extract_search_queries(prompt)
    
    if queries:
        print(f"✅ {len(queries)} requêtes extraites avec succès!")
        
        # Afficher les requêtes
        print("\n🔍 Requêtes de recherche trouvées:")
        for i, query in enumerate(queries, 1):
            print(f"  {i}. {sanitize_text(query)}")
        
        # Sauvegarder dans un fichier Markdown
        filename = save_queries_to_markdown(queries, prompt)
        
        if filename:
            print(f"\n💾 Fichier Markdown créé: {filename}")
    else:
        print("❌ Aucune requête de recherche trouvée")
        # Sauvegarder quand même un fichier Markdown avec métadonnées et 0 requête
        filename = save_queries_to_markdown([], prompt)
        if filename:
            print(f"\n💾 Fichier Markdown (0 requête) créé: {filename}")