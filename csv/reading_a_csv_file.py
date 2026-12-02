import csv
with open("C:\\Users\\daksh\\Downloads\\indian_street_food.csv", newline='') as file:
    reader = csv.reader(file, delimiter=' ')
    for row in reader:
        print(''.join(row))