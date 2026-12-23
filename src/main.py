path_choice = int(input("Enter choice. 1 for Waste Collecton Mgmt, 2 for Recycling Mgmt, 3 Environmental Analysis, 4 for Reports and Data Mgmt: "))

match path_choice:
    case 1:
        import waste_mgmt
    case 2:
        import recycle
    case 3:
        import environmental_analytics
    case 4:
        import reports_and_data_mgmt