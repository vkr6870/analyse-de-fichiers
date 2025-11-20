import os 

with open('extensions_malveillantes.txt', 'r') as e:
    extensions = [ligne.strip() for ligne in e]

fichier = input("Nom du fichier à analyser : ")

with open(fichier, 'r', encoding='utf-8') as f:
    lignes = f.readlines()

for ext in extensions:
    print(f"\nRecherche : {ext}")
    for num, ligne in enumerate(lignes, start=1):
        if ext in ligne:
            print(f"  → Ligne {num} : {ligne.strip()}")