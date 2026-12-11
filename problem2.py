def find_top_seller(products: dict, sales: dict) -> str:
    som=0
    nom=""
    for i in products:
        narx=products[i]*sales[i]
        if narx > som:
            som=narx
            nom=i
    return nom


print(find_top_seller(
    {"Olma": 5000, "Banan": 8000, "Uzum": 7000},
    {"Olma": 10,   "Banan": 5,    "Uzum": 8}
))