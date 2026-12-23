"""Reports."""
import os

from environmental_analytics import (LOW_RATE, common_waste, low_recycling_areas,
                                     top_areas, with_data)
from waste_mgmt import FOLDER, run_menu

REPORT_FILE = os.path.join(FOLDER, 'environmental_report.txt')


def area_totals(data):
    areas = {}
    for record in data:
        area = areas.setdefault(record['area'], {'collected': 0, 'pending': 0, 'recycled': 0})
        area['collected'] += record['collected']
        area['pending'] += record['quantity'] - record['collected']
        area['recycled'] += record['recycled']
    return areas


def show_loaded(data):
    print(f"Loaded {len(data)} record(s).")


def show_area_report(data):
    areas = area_totals(data)
    width = max([25] + [len(name) + 1 for name in areas])
    print(f"\n{'Area':<{width}}{'Collected':>10}{'Pending':>10}{'Recycled':>10}")
    for name, t in areas.items():
        print(f"{name:<{width}}{t['collected']:>10.2f}{t['pending']:>10.2f}{t['recycled']:>10.2f}")


def save_environment_report(data):
    areas = area_totals(data)
    collected = sum(t['collected'] for t in areas.values())
    pending = sum(t['pending'] for t in areas.values())
    recycled = sum(t['recycled'] for t in areas.values())
    rate = recycled / collected * 100 if collected > 0 else 0
    pending_areas = [name for name, t in areas.items() if t['pending'] > 0]
    low = low_recycling_areas(data)

    lines = [
        "GREENCITY ENVIRONMENTAL PERFORMANCE REPORT",
        f"Total collected: {collected:.2f} kg",
        f"Total pending: {pending:.2f} kg",
        f"Total recycled: {recycled:.2f} kg",
        f"Recycling rate: {rate:.2f}%",
        f"Most common waste category: {common_waste(data)}",
        "Top waste-generating areas:",
    ]
    for name, total in top_areas(data):
        lines.append(f"  {name}: {total:.2f} kg")
    lines.append(f"Areas below {LOW_RATE}% recycling: {', '.join(low) or 'None'}")
    lines.append(f"Areas with pending pickup: {', '.join(pending_areas) or 'None'}")

    report = "\n".join(lines)
    print("\n" + report)
    with open(REPORT_FILE, 'w') as f:
        f.write(report + "\n")
    print("\nReport saved to", REPORT_FILE)


def main():
    run_menu("REPORTS AND DATA MANAGEMENT", [
        ("Load previous records", with_data(show_loaded)),
        ("Area-wise waste report", with_data(show_area_report)),
        ("Environmental performance report", with_data(save_environment_report)),
    ])


if __name__ == '__main__':
    main()
