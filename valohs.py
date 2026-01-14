table = [
    ["Rank", "Headshot Percentage"],
    ["Iron", 13.2],
    ["Bronze", 16.0],
    ["Silver", 18.9],
    ["Gold", 21.3],
    ["Platinum", 23.3],
    ["Diamond", 25.0],
    ["Ascendant", 26.7],
    ["Immortal", 28.5],
    ["Radiant", 29.6]
]
print("2D Array: Valorant Headshot Percentages by Rank\n")
for row in table:
    print("{:<10} {:<20}".format(row[0], row[1]))
print("What operation would you like to perform?")
print("[1] Get headshot percentage for a specific rank")
print("[2] Get average, minimum, or maximum headshot percentage across all ranks")
print("[3] Change headshot percentage for a specific rank")
print("[4] Exit Program")
choice = str(input("Please enter 1, 2, 3, or 4: "))
if choice == "1":
    rank = str(input("Enter the rank you want the headshot percentage for: "))
    found = False
    for row in table:
        if row[0].lower() == rank.lower():
            print(f"The headshot percentage for {row[0]} is {row[1]}%")
            found = True
            break
    if not found:
        print("Rank not found.")
        
elif choice == "2":
    operation = str(input("Enter 'average', 'minimum', or 'maximum': ")).lower()
    percentages = [row[1] for row in table[1:]]
    if operation == "average":
        avg = sum(percentages) / len(percentages)
        print(f"The average headshot percentage across all ranks is {avg:.2f}%")
    elif operation == "minimum":
        minimum = min(percentages)
        print(f"The minimum headshot percentage across all ranks is {minimum:.2f}%")
    elif operation == "maximum":
        maximum = max(percentages)
        print(f"The maximum headshot percentage across all ranks is {maximum:.2f}%")
    else:
        print("Invalid operation.")
        
elif choice == "3":
    rank = str(input("Enter the rank you want to change the headshot percentage for: "))
    found = False
    for row in table:
        if row[0].lower() == rank.lower():
            new_percentage = float(input(f"Enter the new headshot percentage for {row[0]}: "))
            row[1] = new_percentage
            print(f"The headshot percentage for {row[0]} has been updated to {row[1]}%")
            found = True
            break
    if not found:
        print("Rank not found.")
        
elif choice == "4":
    exit()
    
else:
    print("Invalid choice. Please try again.")
    
