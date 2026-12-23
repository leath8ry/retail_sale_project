# Анализ розничных продаж (Retail Sales Dataset)

Итоговый проект по анализу табличных данных без использования `pandas` и ML.

## Исследовательский вопрос
Какие категории товаров и месяцы приносят наибольшую выручку, и различаются ли траты женщин и мужчин?

## Источник данных
Открытый датасет розничных продаж с Kaggle (`retail_sales_dataset.csv`), сохранённый в `data/source.csv`.
- **Размер:** 1000 строк, 9 столбцов, пропусков нет.
- **Основные поля:** `Transaction ID`, `Date`, `Customer ID`, `Gender`, `Age`, `Product Category`, `Quantity`, `Price per Unit`, `Total Amount`.

## Структура проекта
- `data/source.csv` — исходный CSV-файл.
- `src/load_data.py` — чтение CSV через стандартный модуль `csv` и приведение типов.
- `src/analysis.py` — расчёт показателей, сохранение отчёта, блок NumPy и построение 4 графиков Matplotlib.
- `results/answers.txt` — текстовые результаты расчётов.
- `charts/` — 4 графика (`by_month.png`, `by_category.png`, `age_hist.png`, `age_vs_amount.png`).
- `dashboard/` — ссылка на дашборд (`LINK.txt`) и его скриншот (`dashboard.png`).
- `report.md` — итоговый аналитический отчёт с выводами.

## Как запустить проект
```bash
pip install numpy matplotlib
python3 src/analysis.py