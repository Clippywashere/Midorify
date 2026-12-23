import csv

print('''
1. Record recyclable materials.
2. Classify waste as Plastic, Paper, Metal, Glass, or Organic.
3. Calculate recyclable waste quantity.
4. Update recycling records.
5. Identify areas generating maximum waste.
6. Calculate recycling percentage.
''')

FILE_NAME = "Midori_records.csv"


# Load records from CSV
def load_records():
    records = []

    file = open(FILE_NAME, "r", newline="")
    reader = csv.DictReader(file)

    for row in reader:
        row["Quantity"] = float(row["Quantity"])
        records.append(row)

    file.close()

    print("Records loaded successfully!")
    return records


# 1. Record recyclable materials
def recyclable_waste():
    records = load_records()
    recyclable_records = []

    for record in records:
        if record["Waste Type"] in ["Plastic", "Paper", "Metal", "Glass"]:
            recyclable_records.append(record)

    fp = open("recyclable_records.csv", "w", newline="")

    fieldnames = ["Waste Type", "Quantity"]
    writer = csv.DictWriter(fp, fieldnames=fieldnames)

    writer.writeheader()

    for record in recyclable_records:
        writer.writerow({
            "Waste Type": record["Waste Type"],
            "Quantity": record["Quantity"]
        })

    fp.close()

    return recyclable_records


# 2. Classify waste
def classify_waste():
    recyclable_records = load_records()

    Plastic_records = []
    organic_records = []
    Paper_records = []
    Metal_records = []
    Glass_records = []

    for record in recyclable_records:

        if record["Waste Type"] == "Plastic":
            Plastic_records.append(record)

        elif record["Waste Type"] == "Organic":
            organic_records.append(record)

        elif record["Waste Type"] == "Paper":
            Paper_records.append(record)

        elif record["Waste Type"] == "Metal":
            Metal_records.append(record)

        elif record["Waste Type"] == "Glass":
            Glass_records.append(record)

    print("Plastic Records:", Plastic_records)
    print("Organic Records:", organic_records)
    print("Paper Records:", Paper_records)
    print("Metal Records:", Metal_records)
    print("Glass Records:", Glass_records)


# 3. Calculate recyclable waste quantity
def calculate_recyclable_quantity():
    recyclable_records = recyclable_waste()

    total_quantity = sum(
        record["Quantity"] for record in recyclable_records
    )

    print("Total recyclable waste quantity:", total_quantity, "kg")


# 4. Update recycling records
def update_recycling_records():
    records = load_records()

    record_id = input("Enter Record ID to update: ")

    found = False

    for record in records:

        if record["Record ID"] == record_id:

            print("1. Update Waste Type")
            print("2. Update Quantity")

            choice = int(input("Enter your choice: "))

            if choice == 1:
                waste_type = input("Enter new waste type: ").capitalize()

                if waste_type in ["Plastic", "Paper", "Metal", "Glass", "Organic"]:
                    record["Waste Type"] = waste_type
                else:
                    print("Invalid waste type!")
                    return

            elif choice == 2:
                quantity = float(input("Enter new quantity: "))

                if quantity <= 0:
                    print("Invalid quantity!")
                    return

                record["Quantity"] = quantity

            else:
                print("Invalid choice!")
                return

            found = True
            break

    if found:
        with open(FILE_NAME, "w", newline="") as file:

            fieldnames = records[0].keys()

            writer = csv.DictWriter(file, fieldnames=fieldnames)
            writer.writeheader()
            writer.writerows(records)

        print("Recycling records updated successfully!")

    else:
        print("Record ID not found!")


# 5. Identify areas generating maximum waste
def identify_max_waste_area():
    records = load_records()
    area_waste = {}

    for record in records:

        area = record.get("Area Name", "Unknown")
        quantity = record["Quantity"]

        if area in area_waste:
            area_waste[area] += quantity

        else:
            area_waste[area] = quantity

    if not area_waste:
        print("No waste records found!")
        return

    max_quantity = max(area_waste.values())

    for area, quantity in area_waste.items():

        if quantity == max_quantity:
            print("Area generating maximum waste:", area,
                  "with quantity", quantity, "kg")


# 6. Calculate recycling percentage
def calculate_recycling_percentage():
    records = load_records()

    total_quantity = sum(record["Quantity"] for record in records)

    recyclable_records = recyclable_waste()

    recyclable_quantity = sum(
        record["Quantity"] for record in recyclable_records
    )

    if total_quantity > 0:

        recycling_percentage = (
            recyclable_quantity / total_quantity
        ) * 100

        print(f"Recycling percentage: {recycling_percentage:.2f}%")

    else:
        print("No waste records found!")


# MAIN PROGRAM
choice = int(input("Enter your choice (1-6): "))

if choice == 1:
    print(recyclable_waste())

elif choice == 2:
    classify_waste()

elif choice == 3:
    calculate_recyclable_quantity()

elif choice == 4:
    update_recycling_records()

elif choice == 5:
    identify_max_waste_area()

elif choice == 6:
    calculate_recycling_percentage()

else:
    print("Invalid choice!")
