import json
import os

FILE_NAME = "students.json"

if os.path.exists(FILE_NAME):
    with open(FILE_NAME, 'r') as f:
        students = json.load(f)
else:
    students = {}

def add_student():
    name = input("Student che nav: ")
    marathi = int(input("Marathi marks: "))
    english = int(input("English marks: "))
    maths = int(input("Maths marks: "))
    total = marathi + english + maths
    percentage = total / 3
    students[name] = {
        "marathi": marathi,
        "english": english,
        "maths": maths,
        "total": total,
        "percentage": round(percentage, 2)
    }
    print(f"✅ {name} add zala!")

def view_all():
    if not students:
        print("❌ Ek pan student nahi")
        return
    print("\n--- All Students ---")
    for name, data in students.items():
        print(f"{name} | Total: {data['total']} | Percentage: {data['percentage']}%")

def find_topper():
    if not students:
        print("❌ Ek pan student nahi")
        return
    topper = max(students, key=lambda x: students[x]['percentage'])
    print(f"🏆 Topper: {topper} with {students[topper]['percentage']}%")

def fail_list():
    failed = [name for name, data in students.items() if data['percentage'] < 35]
    if not failed:
        print("✅ Koni fail nahi. Sab changle!")
    else:
        print("❌ Fail Students:", ", ".join(failed))

def save_data():
    with open(FILE_NAME, 'w') as f:
        json.dump(students, f, indent=2)
    print("💾 Data save zala.")

while True:
    print("\n--- Student Marks Manager ---")
    print("1. Add Student")
    print("2. View All Students")
    print("3. Find Topper")
    print("4. Show Fail List")
    print("5. Save & Exit")

    choice = input("Choice taka: ")

    if choice == "1":
        add_student()
    elif choice == "2":
        view_all()
    elif choice == "3":
        find_topper()
    elif choice == "4":
        fail_list()
    elif choice == "5":
        save_data()
        break
    else:
        print("Wrong choice bhava, 1 te 5 madhla number tak")
