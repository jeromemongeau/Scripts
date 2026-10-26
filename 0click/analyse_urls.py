import re
from collections import Counter
import markdown

# Lire les URLs depuis url0.txt
with open('urlall.txt', 'r') as file:
    urls = file.readlines()

# Fonction pour analyser les mots dans les URLs

def analyse_mots(urls):
    # Extraire les mots
    mots = [re.findall(r"\w+", url) for url in urls]
    mots = [mot for sousliste in mots for mot in sousliste]
    compteur_mots = Counter(mots)
    return compteur_mots
# Fonction pour grouper les URLs par thème

def groupe_par_theme(urls):
    themes = {}
    for url in urls:
        parts = url.strip().split('/')
        for part in parts:
            if part not in themes:
                themes[part] = []
            themes[part].append(url)
    return themes

# Identifier les motifs et imprimer les résultats
compteur_mots = analyse_mots(urls)
print("Analyse des mots dans les URLs:", compteur_mots)

groupes_themes = groupe_par_theme(urls)
print("Groupe des URLs par thème:")
for theme, group in groupes_themes.items():
    print(f"Thème: {theme}, Total: {len(group)}")

# Fonction pour enregistrer les résultats dans fichier Markdown
def enregistrer_markdown(compteur_mots, groupes_themes):
    total_urls = len(urls)
    md_content = "# Analyse des URLs\n"
    md_content += "## Fréquence des mots\n"
    for mot, freq in compteur_mots.most_common():
        pourcentage = (freq / total_urls) * 100
        md_content += f"- {mot}: {freq} ({pourcentage:.2f}% du total)\n"
    md_content += "\n## Groupes par thème\n"
    for theme, group in groupes_themes.items():
        pourcentage = (len(group) / total_urls) * 100
        md_content += f"- Thème: {theme}, Total: {len(group)} ({pourcentage:.2f}% du total)\n"
    with open('resultats_analyse_urlsall.md', 'w', encoding='utf-8') as f:
        f.write(md_content)

# Exécution de l'enregistrement
enregistrer_markdown(compteur_mots, groupes_themes)
print("Les résultats ont été enregistrés dans resultats_analyse_urls.md avec les pourcentages")
