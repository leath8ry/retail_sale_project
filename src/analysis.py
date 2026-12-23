import os
import numpy as np
import matplotlib.pyplot as plt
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


def save_answers(rows):
    rows_count = count_rows(rows)
    total_revenue = get_total_revenue(rows)
    avg_check = get_average_check(rows)

    by_category = get_totals_by_category(rows)
    top_cat, top_cat_sum = get_top_category(by_category)

    by_month = get_totals_by_month(rows)
    best_month = max(by_month, key=by_month.get)

    female_revenue = get_revenue_by_gender(rows, "Female")
    male_revenue = get_revenue_by_gender(rows, "Male")

    avg_net_revenue = get_average_net_revenue(rows)

    lines = [
        f"Строк в файле: {rows_count}",
        f"Общая выручка: {total_revenue:.2f}",
        f"Средний чек: {avg_check:.2f}",
        f"Самая доходная категория: {top_cat} ({top_cat_sum:.2f})",
        f"Лучший месяц по выручке: {best_month} ({by_month[best_month]:.2f})",
        f"Выручка по группе Female: {female_revenue:.2f}",
        f"Выручка по группе Male: {male_revenue:.2f}",
        f"Средняя выручка без НДС 20% (расчётное поле): {avg_net_revenue:.2f}",
        "",
        "Выручка по месяцам:",
    ]

    for month, value in by_month.items():
        lines.append(f"  {month}: {value:.2f}")

    report_text = "\n".join(lines)
    print(report_text)

    os.makedirs("results", exist_ok=True)
    with open("results/answers.txt", mode="w", encoding="utf-8") as file:
        file.write(report_text + "\n")


def run_numpy_block(rows):
    print("\n--- NumPy ---")
    values = np.array([row["Total Amount"] for row in rows])
    print("Форма массива values:", values.shape)
    print("Среднее и максимум:", values.mean(), values.max())

    above_average = values[values > values.mean()]
    print("Покупок выше среднего:", len(above_average))

    table = np.array([[row["Age"], row["Total Amount"]] for row in rows])
    print("Форма таблицы table:", table.shape)
    print("Первые 3 строки и 2 столбца:")
    print(table[:3, :2])


def build_charts(rows):
    os.makedirs("charts", exist_ok=True)

    # 1. Линейный график: выручка по месяцам
    by_month = get_totals_by_month(rows)
    months = list(by_month.keys())
    month_values = list(by_month.values())

    fig, ax = plt.subplots(figsize=(9, 4.5))
    ax.plot(months, month_values, marker="o")
    ax.set_title("Динамика выручки по месяцам")
    ax.set_xlabel("Месяц")
    ax.set_ylabel("Выручка")
    ax.grid(True, linestyle="--", alpha=0.4)
    plt.xticks(rotation=45)
    fig.savefig("charts/by_month.png", dpi=160, bbox_inches="tight")
    plt.close(fig)

    # 2. Столбчатая диаграмма: выручка по категориям (ось Y от нуля)
    by_category = get_totals_by_category(rows)
    categories = list(by_category.keys())
    cat_values = list(by_category.values())

    fig, ax = plt.subplots(figsize=(7, 4.5))
    ax.bar(categories, cat_values)
    ax.set_ylim(bottom=0)
    ax.set_title("Выручка по категориям товаров")
    ax.set_xlabel("Категория")
    ax.set_ylabel("Выручка")
    fig.savefig("charts/by_category.png", dpi=160, bbox_inches="tight")
    plt.close(fig)

    ages = [row["Age"] for row in rows]

    fig, ax = plt.subplots(figsize=(7, 4.5))
    ax.hist(ages, bins=15, edgecolor="black")
    ax.set_title("Распределение возраста покупателей")
    ax.set_xlabel("Возраст, лет")
    ax.set_ylabel("Количество покупок")
    fig.savefig("charts/age_hist.png", dpi=160, bbox_inches="tight")
    plt.close(fig)


    amounts = [row["Total Amount"] for row in rows]

    fig, ax = plt.subplots(figsize=(7, 4.5))
    ax.scatter(ages, amounts, alpha=0.5)
    ax.set_title("Зависимость суммы покупки от возраста")
    ax.set_xlabel("Возраст, лет")
    ax.set_ylabel("Сумма покупки")
    fig.savefig("charts/age_vs_amount.png", dpi=160, bbox_inches="tight")
    plt.close(fig)

    print("\nВсе 4 графика сохранены в папку charts/")


def main():
    rows = load_rows("data/source.csv")
    save_answers(rows)
    run_numpy_block(rows)
    build_charts(rows)

if __name__ == "__main__":
    main()