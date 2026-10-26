#!/usr/bin/env python3
"""
Configuration pour GPT-5 Query Extractor
"""

import os
from dotenv import load_dotenv

# Charger les variables d'environnement depuis le fichier .env
load_dotenv()

# Configuration de l'API OpenAI
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

# Instructions:
# 1. Créez un fichier .env à la racine du projet
# 2. Ajoutez votre clé API dans le fichier .env : OPENAI_API_KEY=votre_cle_api_ici
# 3. Obtenez votre clé API sur : https://platform.openai.com/api-keys
# 4. Ne commitez jamais le fichier .env avec votre vraie clé API
