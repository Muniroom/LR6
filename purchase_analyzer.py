import csv
from typing import List, Dict, Any

def read_purchases(path: str) -> List[Dict[str, Any]]:
    purchases = []
    with open(path, 'r', encoding='utf-8') as f:
        for line in f:
            parts = line.strip().split(';')
            if len(parts) < 5:
                continue  # недостаточно полей
            date, category, name, price_str, qty_str = parts[0], parts[1], parts[2], parts[3], parts[4]

            # Пропускаем строки с пустой ценой или количеством
            if price_str == '' or qty_str == '':
                continue

            try:
                price = float(price_str)
                qty = float(qty_str)
            except ValueError:
                continue  # нечисловые значения

            if price < 0 or qty < 0:
                continue  # отрицательные значения

            purchases.append({
                'date': date,
                'category': category,
                'name': name,
                'price': price,
                'qty': qty,
                'total': price * qty
            })
    return purchases


def count_errors(path: str) -> int:
    total_lines = 0
    valid_lines = 0
    with open(path, 'r', encoding='utf-8') as f:
        for line in f:
            total_lines += 1
            parts = line.strip().split(';')
            if len(parts) < 5:
                continue
            _, _, _, price_str, qty_str = parts[0], parts[1], parts[2], parts[3], parts[4]
            if price_str == '' or qty_str == '':
                continue
            try:
                price = float(price_str)
                qty = float(qty_str)
            except ValueError:
                continue
            if price < 0 or qty < 0:
                continue
            valid_lines += 1
    return total_lines - valid_lines


def total_spent(purchases: List[Dict[str, Any]]) -> float:
    return round(sum(p['total'] for p in purchases), 2)


def spent_by_category(purchases: List[Dict[str, Any]]) -> Dict[str, float]:
    result = {}
    for p in purchases:
        cat = p['category']
        result[cat] = result.get(cat, 0.0) + p['total']
    return {k: round(v, 2) for k, v in result.items()}


def top_n_expensive(purchases: List[Dict[str, Any]], n: int = 3) -> List[Dict[str, Any]]:
    sorted_p = sorted(purchases, key=lambda x: x['total'], reverse=True)
    return sorted_p[:n]


def write_report(purchases: List[Dict[str, Any]], errors: int, out_path: str) -> None:
    total = total_spent(purchases)
    by_cat = spent_by_category(purchases)
    top3 = top_n_expensive(purchases, 3)

    with open(out_path, 'w', encoding='utf-8') as f:
        f.write("=== Purchase Analysis Report ===\n\n")
        f.write(f"Valid purchases: {len(purchases)}\n")
        f.write(f"Invalid / skipped lines: {errors}\n")
        f.write(f"Total spent: {total:.2f}\n\n")

        f.write("Spent by category:\n")
        for cat, amount in sorted(by_cat.items()):
            f.write(f"  {cat}: {amount:.2f}\n")
        f.write("\n")

        f.write("Top 3 most expensive purchases:\n")
        for i, p in enumerate(top3, 1):
            f.write(f"  {i}. {p['name']} ({p['category']}) - {p['total']:.2f}\n")