"""Recycling transactions."""
from waste_mgmt import (RECYCLABLE_TYPES, ask_choice, ask_date, ask_quantity, load_records,
                        load_recycling, load_transactions, run_menu, save_recycling,
                        save_transactions, show, total_by,
                        transaction_problem)


def recyclable_records():
    """Collected records whose waste type can be recycled."""
    return [record for record in load_records()
            if record['waste_type'] in RECYCLABLE_TYPES and record['status'] == 'Collected']


def update_recycling_file():
    """Create recycling.json if needed and refresh its list of recyclable records."""
    data = load_recycling()
    data['recyclable'] = recyclable_records()
    save_recycling(data)


def show_transactions(transactions):
    layout = "{:<16} {:<10} {:<10} {:<14} {}"
    print(layout.format('Transaction ID', 'Record ID', 'Material', 'Quantity (kg)', 'Date'))
    for t in transactions:
        print(layout.format(t['transaction_id'], t['record_id'], t['material'],
                            t['quantity_recycled'], t['date']))


def save_if_valid(transactions, message):
    problem = transaction_problem(load_records(), transactions)
    if problem:
        print("Not saved:", problem)
        return
    save_transactions(transactions)
    print(message)


def record_recycling():
    records = recyclable_records()
    if not records:
        print("No collected recyclable waste yet.")
        return
    show(records)
    record_id = input("Record ID that was recycled: ").strip().upper()
    for record in records:
        if record['record_id'] == record_id:
            transactions = load_transactions()
            transaction_id = f"R{len(transactions) + 1:03d}"
            transactions.append({
                'transaction_id': transaction_id,
                'record_id': record_id,
                'material': record['waste_type'],
                'quantity_recycled': ask_quantity("Quantity recycled (kg): "),
                'date': ask_date("Recycling date (DD-MM-YYYY): "),
            })
            save_if_valid(transactions, f"Transaction {transaction_id} saved.")
            return
    print("Record not found.")


def classify_waste():
    records = recyclable_records()
    totals = total_by(records, 'waste_type')
    for waste_type in RECYCLABLE_TYPES:
        print(f"\nWaste Type: {waste_type} (Total: {totals.get(waste_type, 0):.2f} kg)")
        show([record for record in records if record['waste_type'] == waste_type])


def show_recyclable_quantity():
    total = sum(record['quantity'] for record in recyclable_records())
    print(f"Total recyclable waste quantity: {total:.2f} kg")


def update_transaction():
    transactions = load_transactions()
    if not transactions:
        print("No recycling transactions yet.")
        return
    show_transactions(transactions)
    transaction_id = input("Enter Transaction ID to update: ").strip().upper()
    for t in transactions:
        if t['transaction_id'] == transaction_id:
            print("What do you want to change?")
            choice = ask_choice(["Quantity", "Date"])
            if not choice:
                return
            if choice == 1:
                t['quantity_recycled'] = ask_quantity("Quantity recycled (kg): ")
            else:
                t['date'] = ask_date("Recycling date (DD-MM-YYYY): ")
            save_if_valid(transactions, "Transaction updated.")
            return
    print("Transaction not found.")


def show_max_area():
    totals = total_by(load_records(), 'area')
    if not totals:
        print("No records found.")
        return
    highest = max(totals.values())
    for area, total in totals.items():
        if total == highest:
            print(f"Area generating maximum waste: {area} ({total:.2f} kg)")


def show_recycling_percentage():
    collected = sum(record['quantity'] for record in load_records()
                    if record['status'] == 'Collected')
    if collected <= 0:
        print("No collected waste yet.")
        return
    recycled = sum(t['quantity_recycled'] for t in load_transactions())
    print(f"Recycling percentage: {recycled / collected * 100:.2f}%")


def main():
    update_recycling_file()
    run_menu("RECYCLING MANAGEMENT", [
        ("Record recyclable materials", record_recycling),
        ("Classify waste", classify_waste),
        ("Recyclable quantity", show_recyclable_quantity),
        ("Update recycling records", update_transaction),
        ("Maximum waste areas", show_max_area),
        ("Recycling percentage", show_recycling_percentage),
    ])


if __name__ == '__main__':
    main()
