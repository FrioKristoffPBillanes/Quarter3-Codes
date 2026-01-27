students = {}

number = int(input("How many students are there?\n"))

for i in range(0, number):
    stnum = int(i+1)
    name = str(input(f"What is the name of Student {stnum}?\n")).capitalize()
    age = int(input(f"What is the age of Student {stnum}?\n"))
    fav_subj = str(input(f"What is the favourite subject of Student {stnum}?\n")).capitalize()
    students[f"student{stnum}"] = {"name": name, "age": age, "fav_subj": fav_subj, "stnum": stnum}
    
print("\nStudent Records:")
for student in students.values():
    print(f"Student Number {student['stnum']}")
    print(f"Name: {student['name']}")
    print(f"Age: {student['age']}")
    print(f"Favourite Subject: {student['fav_subj']}")
    print("-" * 30)