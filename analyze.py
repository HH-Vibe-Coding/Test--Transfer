import csv
from collections import defaultdict

def load_products(file_path):
    products = []
    with open(file_path, mode='r') as file:
        reader = csv.DictReader(file)
        for row in reader:
            row['price_usd'] = float(row['price_usd'])
            row['stock_quantity'] = int(row['stock_quantity'])
            products.append(row)
    return products

def summarize(products):
    print(f"Total products: {len(products)}")

    by_category = defaultdict(list)
    for p in products:
        by_category[p['category']].append(p)

    print("\nSummary by category:")
    for category, items in by_category.items():
        total_stock = sum(i['stock_quantity'] for i in items)
        avg_price = sum(i['price_usd'] for i in items) / len(items)
        print(f"  {category}: {len(items)} product(s), avg price ${avg_price:.2f}, total stock {total_stock}")

if __name__ == "__main__":
    products = load_products('products.csv')
    summarize(products)
