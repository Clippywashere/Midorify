"""Environmental analysis."""
from waste_mgmt import (RECYCLABLE_TYPES, load_records, load_transactions, run_menu,
                        total_by)

LOW_RATE = 30  # recycling rate target (%)


def load_data():
    """Return the records with the collected and recycled quantity of each."""
    recycled = total_by(load_transactions(), 'record_id', 'quantity_recycled')
    records = load_records()
    for record in records:
        record['collected'] = record['quantity'] if record['status'] == 'Collected' else 0
        record['recycled'] = recycled.get(record['record_id'], 0)
    return records


def top_areas(data):
    """The three areas with the most waste."""
    totals = total_by(data, 'area')
    return [(area, totals[area]) for area in sorted(totals, key=totals.get, reverse=True)[:3]]


def common_waste(data):
    totals = total_by(data, 'waste_type')
    return max(totals, key=totals.get)


def low_recycling_areas(data):
    """Areas that recycled less than the target share of their collected recyclable waste."""
    recyclable = [record for record in data if record['waste_type'] in RECYCLABLE_TYPES]
    collected = total_by(recyclable, 'area', 'collected')
    recycled = total_by(recyclable, 'area', 'recycled')
    return [area for area, total in collected.items()
            if total > 0 and recycled[area] / total * 100 < LOW_RATE]


def show_top_areas(data):
    print("Top 3 areas with highest waste generation:")
    for area, total in top_areas(data):
        print(f"Area: {area}, Waste: {total:.2f} kg")


def show_total_collected(data):
    print(f"Total waste collected: {sum(r['collected'] for r in data):.2f} kg")


def show_common_category(data):
    print(f"The most common waste category is: {common_waste(data)}")


def show_average_per_area(data):
    totals = total_by(data, 'area')
    print(f"The average waste generated per area is: {sum(totals.values()) / len(totals):.2f} kg")


def show_recyclable_split(data):
    recyclable = sum(r['quantity'] for r in data if r['waste_type'] in RECYCLABLE_TYPES)
    other = sum(r['quantity'] for r in data if r['waste_type'] not in RECYCLABLE_TYPES)
    print(f"Total recyclable waste: {recyclable:.2f} kg")
    print(f"Total non-recyclable waste: {other:.2f} kg")


def show_low_areas(data):
    areas = low_recycling_areas(data)
    if not areas:
        print("No areas with low recycling rates found.")
        return
    print("Areas with low recycling rates:")
    for area in areas:
        print(area)


def with_data(action):
    """Turn a function that needs data into a menu option."""
    def option():
        data = load_data()
        if data:
            action(data)
        else:
            print("No records found.")
    return option


def main():
    run_menu("ENVIRONMENTAL ANALYSIS", [
        ("Top 3 areas with highest waste generation", with_data(show_top_areas)),
        ("Total waste collected", with_data(show_total_collected)),
        ("Most common waste category", with_data(show_common_category)),
        ("Average waste generated per area", with_data(show_average_per_area)),
        ("Total recyclable vs non-recyclable waste", with_data(show_recyclable_split)),
        ("Areas with low recycling rates", with_data(show_low_areas)),
    ])


if __name__ == '__main__':
    main()
