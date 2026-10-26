def read_urls(filename):
    with open(filename, 'r', encoding='utf-8') as file:
        return {line.strip() for line in file}

# Lire les URLs des fichiers
urls_all = read_urls('urlall.txt')
urls_0 = read_urls('url0.txt')
urls_3 = read_urls('url3.txt')

# Filtrer les URLs avec exactement 3 slashes
urls_all_three_slashes = {url for url in urls_all if url.count('/') == 3}
urls_0_three_slashes = {url for url in urls_0 if url.count('/') == 3}
urls_3_three_slashes = {url for url in urls_3 if url.count('/') == 3}

# Trouver les URLs uniques à urlall.txt
unique_urls = urls_all_three_slashes - urls_0_three_slashes - urls_3_three_slashes

# Imprimer les résultats
print("URLs uniques dans urlall.txt avec 3 slashes:")
for url in unique_urls:
    print(url)

print(f"Total: {len(unique_urls)}")
