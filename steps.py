steps = [
    ["Name", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday"],
    ["Me", 4500, 5200, 4800, 5000, 5300],
    ["Lia", 4000, 4100, 3900, 4200, 4600],
    ["Jake", 6000, 5800, 5900, 6100, 6200]
]

def change_steps():
    global steps
    person = input("Who's steps would you like to change?\n").strip()
    day = input("On what day?\n").strip()
    new_steps_input = input("What is the new step value?\n").strip()
    try:
        new_steps = int(new_steps_input)
    except ValueError:
        print("Input is not a valid integer.")
        gui()
    person_row = None
    for row in steps[1:]:
        if row[0].lower() == person.lower():
            person_row = row
            break
    if not person_row:
        print(f"No data found for '{person}'.")
        gui()
    day_index = None
    for i, d in enumerate(steps[0][1:], start=1):
        if d.lower() == day.lower():
            day_index = i
            break
    if day_index is None:
        print(f"No data found for day '{day}'.")
        gui()
    person_row[day_index] = new_steps
    print(f"Updated {person_row[0]}'s steps on {steps[0][day_index]} to {new_steps}.")
    gui()

def max_steps():
    category = input("Day or person?\n").strip()
    days = steps[0][1:]
    if category.lower() == "person":
        person = input("Enter the name of the person: ").strip()
        for row in steps[1:]:
            if row[0].lower() == person.lower():
                step_counts = row[1:]
                max_count = max(step_counts)
                day_index = step_counts.index(max_count)
                day = days[day_index]
                print(f"{row[0]}'s highest step count is {max_count} on {day}.")
                gui()
        print(f"No data found for '{person}'.")
        gui()
    elif category.lower() == "day":
        day = input("Enter the day: ").strip()
        day_index = None
        for i, d in enumerate(steps[0][1:], start=1):
            if d.lower() == day.lower():
                day_index = i
                break
        if day_index is None:
            print(f"No data found for '{day}'.")
            gui()
        max_count = 0
        person_name = ""
        for row in steps[1:]:
            if row[day_index] > max_count:
                max_count = row[day_index]
                person_name = row[0]
        print(f"The highest step count on {steps[0][day_index]} is {max_count} by {person_name}.")
        gui()
    else:
        print("Category must be either 'person' or 'day'.")
        gui()

def min_steps():
    category = input("Day or person?\n").strip()
    days = steps[0][1:]
    if category.lower() == "person":
        person = input("Enter the name of the person: ").strip()
        for row in steps[1:]:
            if row[0].lower() == person.lower():
                step_counts = row[1:]
                min_count = min(step_counts)
                day_index = step_counts.index(min_count)
                day = days[day_index]
                print(f"{row[0]}'s lowest step count is {min_count} on {day}.")
                gui()
        print(f"No data found for '{person}'.")
        gui()
    elif category.lower() == "day":
        day = input("Enter the day: ").strip()
        day_index = None
        for i, d in enumerate(steps[0][1:], start=1):
            if d.lower() == day.lower():
                day_index = i
                break
        if day_index is None:
            print(f"No data found for '{day}'.")
            gui()
        min_count = float('inf')
        person_name = ""
        for row in steps[1:]:
            if row[day_index] < min_count:
                min_count = row[day_index]
                person_name = row[0]
        print(f"The lowest step count on {steps[0][day_index]} is {min_count} by {person_name}.")
        gui()
    else:
        print("Category must be either 'person' or 'day'.")
        gui()

def average():
    category = input("Day or person?\n").strip()
    days = steps[0][1:]
    if category.lower() == "person":
        person = input("Enter the name of the person: ").strip()
        for row in steps[1:]:
            if row[0].lower() == person.lower():
                step_counts = row[1:]
                avg = sum(step_counts)/len(step_counts)
                print(f"{row[0]}'s average step count is {avg:.2f}.")
                gui()
        print(f"No data found for '{person}'.")
        gui()
    elif category.lower() == "day":
        day = input("Enter the day: ").strip()
        day_index = None
        for i, d in enumerate(steps[0][1:], start=1):
            if d.lower() == day.lower():
                day_index = i
                break
        if day_index is None:
            print(f"No data found for '{day}'.")
            gui()
        total = sum(row[day_index] for row in steps[1:])
        avg = total/len(steps[1:])
        print(f"The average step count on {steps[0][day_index]} is {avg:.2f}.")
        gui()
    else:
        print("Category must be either 'person' or 'day'.")
        gui()

def stepsday():
    days = steps[0][1:]
    totals = []
    for col_index in range(1,len(steps[0])):
        total = sum(row[col_index] for row in steps[1:])
        totals.append(total)
    for day, total in zip(days, totals):
        print(f"Total steps on {day}: {total}")
    max_total = max(totals)
    max_index = totals.index(max_total)
    best_day = days[max_index]
    print(f"The most active day is {best_day} with {max_total} total steps.")
    gui()

def printsteps():
    col_widths = [max(len(str(row[i])) for row in steps) for i in range(len(steps[0]))]
    for row in steps:
        for i, item in enumerate(row):
            if i==0:
                print(f"{str(item):<{col_widths[i]}}", end="  ")
            else:
                print(f"{item:>{col_widths[i]}}", end="  ")
        print()

def gui():
    printsteps()
    print("What would you like to do with the steps table?")
    print("[1] Change a step value")
    print("[2] Get the maximum steps of a specific person or day")
    print("[3] Get the minimum steps of a specific person or day")
    print("[4] Get the average steps of a specific person or day")
    print("[5] Get the total steps per day and most active day")
    print("[6] Exit")
    choice = input("Please enter 1, 2, 3, 4, or 5.\n").strip()
    if choice=="1":
        change_steps()
    elif choice=="2":
        max_steps()
    elif choice=="3":
        min_steps()
    elif choice=="4":
        average()
    elif choice=="5":
        stepsday()
    elif choice=="6":
        exit()

gui()
