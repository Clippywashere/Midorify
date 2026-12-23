

import csv
csv_file = 'Midori_records.csv'
with open(csv_file, 'r') as file:
    reader = csv.DictReader(file)
    data = list(reader)

for i in range(len(data)):
    if data[i]['category'] == 'Plastic' or data[i]['category'] == 'Paper' or data[i]['category'] == 'Metal' or data[i]['category'] == 'Glass' or data[i]['category'] == 'Organic':
        data[i]['recyclable'] = 'Yes'
    else:
        i['recyclable'] = 'No'
         

def top_thr(data):
#sorting wrt waste generated
    sorted_data = sorted(data, key=lambda x: int(x['waste']),reverse=True)
    return sorted_data[:3]


def common_waste(data):
    dict_of_catgories = {}
        for i in data:
            if i['category'] in dict_of_catgories:
                dict_of_catgories[i['category']] += int(i['waste'])
            else:
                dict_of_catgories[i['category']] = int(i['waste'])
    most_common_category = max(dict_of_catgories, key=dict_of_catgories.get)
    return most_common_category


def average_waste(data):
    total_waste = sum(int(i['waste']) for i in data)
    average = total_waste / len(set(x['area'] for x in data if x['area']))
    return average


def recyclable_vs_non_recyclable(data):
    recyclable_waste = sum(int(i['waste']) for i in data if i['recyclable'] == 'Yes')
    non_recyclable_waste = sum(int(i['waste']) for i in data if i['recyclable'] == 'No')
    return recyclable_waste, non_recyclable_waste

def low_recycling_areas(data):
    recycling_rates = {}
    for i in data:
        area = i['area']
        if area not in recycling_rates:
            recycling_rates[area] = {'recyclable': 0, 'total': 0}
        recycling_rates[area]['total'] += int(i['waste'])
        if i['recyclable'] == 'Yes':
            recycling_rates[area]['recyclable'] += int(i['waste'])
    
    low_recycling_areas = []
    for area, rates in recycling_rates.items():
        if rates['total'] > 0:
            recycling_rate = rates['recyclable'] / rates['total']
            if recycling_rate < 0.5:  # if low recycling rate is less than 50%
                low_recycling_areas.append(area)
    
    return low_recycling_areas

count=0
while count==0:
    print("1. Top 3 areas with highest waste generation")
    print("2. Most common waste category")
    print("3. Average waste generated per area")
    print("4. Total recyclable vs non-recyclable waste")
    print("5. Areas with low recycling rates")
    print("6. Exit")

    choice = input("Enter your choice (1-6): ")

    if choice == '1':
        top_areas = top_thr(data)
        print("Top 3 areas with highest waste generation:")
        for area in top_areas:
            print(f"Area: {area['area']}, Waste: {area['waste']}")
    elif choice == '2':
        common_category = common_waste(data)
        print(f"The most common waste category is: {common_category}")
    elif choice == '3':
        avg_waste = average_waste(data)
        print(f"The average waste generated per area is: {avg_waste:.2f}")
    elif choice == '4':
        recyclable, non_recyclable = recyclable_vs_non_recyclable(data)
        print(f"Total recyclable waste: {recyclable}")
        print(f"Total non-recyclable waste: {non_recyclable}")
    elif choice == '5':
        low_recycling = low_recycling_areas(data)
        if low_recycling:
            print("Areas with low recycling rates:")
            for area in low_recycling:
                print(area)
        else:
            print("No areas with low recycling rates found.")
    elif choice == '6':
        count=1
        print("Exiting the program.")
    else:
        print("Invalid choice. Please try again.")
    







