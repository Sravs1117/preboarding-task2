import json

# Read JSON file
with open("data.json", "r") as file:
    data = json.load(file)

# Filter condition (age > 20)
filtered_data = [person for person in data if person["age"] > 20]

# Print result
print("Filtered Data:")
for person in filtered_data:
    print(person)
    