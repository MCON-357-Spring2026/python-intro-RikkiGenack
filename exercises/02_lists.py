"""
TODO:
1. Create list of favorite foods
2. Print first and last
3. Add one item
4. Remove one item
5. Print all items with loop
6. List comprehension for the lengths of each food item -
 create a new list where each item is  the length of the corresponding food item in the original list.
"""
faveFoods = ["Ice cream", "Pizza", "Birthday Cake"]

print(faveFoods[0], faveFoods[2])

faveFoods.append("Gum")

faveFoods.remove("Pizza")

for food in faveFoods:
    print(food)

lengths = []
for food in faveFoods:
    lengths.append(len(food))