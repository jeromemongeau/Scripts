def count_slashes_in_file(filename):
    with open(filename, 'r', encoding='utf-8') as file:
        lines = file.readlines()

    count_one_slash = sum(1 for line in lines if line.count('/') == 1)
    count_two_slashes = sum(1 for line in lines if line.count('/') == 2)
    count_three_slashes = sum(1 for line in lines if line.count('/') == 3)

    return count_one_slash, count_two_slashes, count_three_slashes

files = ['url0.txt', 'url3.txt', 'urlall.txt']

for file in files:
    one, two, three = count_slashes_in_file(file)
    print(f"Results for {file}:")
    print(f"1 slash: {one}")
    print(f"2 slashes: {two}")
    print(f"3 slashes: {three}")
    print("---")

print("Processing complete.")
