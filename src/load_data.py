import csv


def load_rows(filepath):
    rows = []
    with open(filepath, mode="r", encoding="utf-8", newline="") as file:
        reader = csv.DictReader(file)
        for row in reader:
            row["Transaction ID"] = int(row["Transaction ID"])
            row["Age"] = int(row["Age"])
            row["Quantity"] = int(row["Quantity"])
            row["Price per Unit"] = float(row["Price per Unit"])
            row["Total Amount"] = float(row["Total Amount"])
            rows.append(row)
    return rows


if __name__ == "__main__":
    data = load_rows("data/source.csv")
    print("Прочитано строк:", len(data))
    print("Первая строка:", data[0])