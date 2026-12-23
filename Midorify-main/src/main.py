import environmental_analytics
import recycle
import reports_and_data_mgmt
import waste_mgmt
from waste_mgmt import run_menu


def main():
    run_menu("MIDORIFY MAIN MENU", [
        ("Waste Collection Mgmt", waste_mgmt.main),
        ("Recycling Mgmt", recycle.main),
        ("Environmental Analysis", environmental_analytics.main),
        ("Reports and Data Mgmt", reports_and_data_mgmt.main),
    ], last="Exit")


if __name__ == '__main__':
    main()
