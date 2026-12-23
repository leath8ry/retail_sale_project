import os
from load_data import load_rows


def count_rows(rows):
    return len(rows)


def get_total_revenue(rows):
    total = 0.0
    for row in rows:
        total += row["Total Amount"]
    return total


def get_average_check(rows):
    return get_total_revenue(rows) / len(rows)


def get_totals_by_category(rows):
    totals = {}
    for row in rows:
        category = row["Product Category"]
        totals[category] = totals.get(category, 0.0) + row["Total Amount"]
    return totals


def get_top_category(category_totals):
    best_category = max(category_totals, key=category_totals.get)
    return best_category, category_totals[best_category]