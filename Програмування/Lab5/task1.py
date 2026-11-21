def print_in_order(keys, dict1):
    print(" MENU ".center(30, '='))
    for k in keys:
        print(f"{k}: {dict1[k]}")
    print("="*30)

menu = {
    "Borshch": 120,
    "Varenyky z vyshneiu": 110,
    "Deruny zi smetanoiu": 95,
    "Holubtsi": 135,
    "Kotleta po-kyivsky": 180,
    "Syrnyky": 105,
    "Banosh z brynzoю": 140,
    "Kholodets": 115,
    "Salo z chasnykom": 85,
    "Okroshka": 90,
    "Solyanka": 130,
    "Bograch": 155,
    "Pampushky z chasnykom": 45,
    "Nalysnyky z syrom": 100,
    "Kovbasa domashnia": 160,
    "Uzvar": 40,
    "Kompot": 35,
    "Medivnyk": 95,
    "Kyivskyi tort": 125,
    "Kvas": 50
}

keys = list(menu.keys())
keys.sort(key = lambda x: menu[x])
print_in_order(keys, menu)
keys.sort()
print_in_order(keys, menu)