import csv
import os

BASE = os.path.dirname(os.path.abspath(__file__))
SRC = BASE if os.path.basename(BASE) == 'src' else os.path.join(BASE, 'src')
FOLDER = os.path.join(SRC, 'data')
FILE = os.path.join(FOLDER, 'midori_records.csv')
HEADER = ['Record ID', 'Area Name', 'Waste Type', 'Quantity (kg)', 'Collection Date', 'Status']


def load_records():
    if not os.path.exists(FILE):
        return []
    with open(FILE, 'r', newline='') as f:
        reader = csv.reader(f)
        next(reader, None)  # skip header
        return list(reader)


def save_records(rows):
    with open(FILE, 'w', newline='') as f:
        writer = csv.writer(f)
        writer.writerow(HEADER)
        writer.writerows(rows)


def show(rows):
    if not rows:
        print("No records found.")
        return
    for row in [HEADER] + rows:
        print("{:<10} {:<20} {:<15} {:<14} {:<16} {}".format(*row))


def input_status():
    while True:
        status = input("Status (Collected/Pending): ").strip().title()
        if status in ('Collected', 'Pending'):
            return status
        print("Please enter Collected or Pending.")


def Record_ADD():
    rows = load_records()
    n = int(input("Enter number of records: "))
    for i in range(n):
        print(f"\nRecord {i + 1}")
        record_id = input("Record ID: ").strip()
        while any(row[0] == record_id for row in rows):
            record_id = input("ID already exists. Enter another: ").strip()
        area = input("Area Name: ").strip()
        waste = input("Waste Type: ").strip().title()
        quantity = float(input("Quantity (kg): "))
        date = input("Collection Date (DD-MM-YYYY): ").strip()
        status = input_status()
        rows.append([record_id, area, waste, quantity, date, status])
    save_records(rows)
    print("Records added.")


def Record_DISPLAY():
    show(load_records())


def Record_SEARCH():
    choice = int(input("Search by: 1 for Record ID, 2 for Area: "))
    if choice == 1:
        column = 0
    elif choice == 2:
        column = 1
    else:
        print("Invalid choice.")
        return
    value = input("Enter value to search: ").strip().lower()
    show([row for row in load_records() if row[column].lower() == value])


def Record_UPDATE():
    rows = load_records()
    record_id = input("Enter Record ID to update: ").strip()
    for row in rows:
        if row[0] == record_id:
            print("Press Enter to keep the current value.")
            for i in range(1, len(HEADER)):
                new = input(f"{HEADER[i]} [{row[i]}]: ").strip()
                if not new:
                    continue
                if i == 3:
                    new = float(new)
                elif i == 5:
                    new = new.title()
                    if new not in ('Collected', 'Pending'):
                        print("Invalid status, keeping the old one.")
                        continue
                elif i == 2:
                    new = new.title()
                row[i] = new
            save_records(rows)
            print("Record updated.")
            return
    print("Record not found.")


def Record_PENDING():
    pending = [row for row in load_records() if row[5] == 'Pending']
    if not pending:
        print("No pending collections.")
        return
    print("Areas with pending collection:")
    for area in sorted({row[1] for row in pending}):
        print("-", area)
    print()
    show(pending)


def Record_TYPEWISE():
    groups = {}
    for row in load_records():
        groups.setdefault(row[2], []).append(row)
    if not groups:
        print("No records found.")
        return
    for waste, rows in groups.items():
        total = sum(float(row[3]) for row in rows)
        print(f"\nWaste Type: {waste} (Total: {total} kg)")
        show(rows)


while True:
    print("\n1. Add  2. Display  3. Search  4. Update  "
          "5. Pending areas  6. Type-wise details  7. Exit")
    try:
        match int(input("Enter choice: ")):
            case 1:
                Record_ADD()
            case 2:
                Record_DISPLAY()
            case 3:
                Record_SEARCH()
            case 4:
                Record_UPDATE()
            case 5:
                Record_PENDING()
            case 6:
                Record_TYPEWISE()
            case 7:
                break
            case _:
                print("Invalid choice.")
    except ValueError:
        print("Invalid number entered. Please try again.")


