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


def get_totals_by_month(rows):
    totals = {}
    for row in rows:
        month = row["Date"][:7]
        totals[month] = totals.get(month, 0.0) + row["Total Amount"]
    return dict(sorted(totals.items()))


def get_revenue_by_gender(rows, gender):
    total = 0.0
    for row in rows:
        if row["Gender"] == gender:
            total += row["Total Amount"]
    return total


def calc_net_revenue(row):
    # Расчётный показатель, которого нет в CSV: выручка без условного НДС 20%
    return row["Total Amount"] / 1.2


def get_average_net_revenue(rows):
    total = 0.0
    for row in rows:
        total += calc_net_revenue(row)
    return total / len(rows)