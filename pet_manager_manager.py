import json
import csv
pets_file = "pets.json"

def load_pets():
    """Load pet data from the JSON file"""
    try:
        with open(pets_file, "r") as file:
            return json.load(file)
    except FileNotFoundError:
        return []

def save_pets(pets):
    """Save pet data to the JSON file"""
    with open(pets_file, "w") as file:
        json.dump(pets, file, indent=4)

def add_pet():
    """Add a new pet"""
    pets = load_pets()

    name = input("Enter pet name:")
    species = input("Enter pet species:")

    try:
        age = int(input("Enter pet age:"))
    except ValueError:
        print("Age must be a number.")
        return

    pet = {"name": name, "species": species, "age": age}
    pets.append(pet)
    save_pets(pets)
    print("Pet added successfully!")

def view_pets():
    """Display all pets"""
    pets = load_pets()

    if not pets:
        print("No pets found!")
        return

    for pet in pets:
        print(f"\nName: {pet['name']},")
        print(f"Species: {pet['species']},")
        print(f"Age: {pet['age']}")
def add_medications():
    """Add medication information for a pet."""
    pet_name = input("Enter pet name:")
    medicine = input("Enter medicine name:")
    dose = input("Enter dose:")
    time = input("Enter medication time:")
    with open("medications.csv", "a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([pet_name, medicine, dose, time])
    print("Medication added successfully!")

def view_medications():
    """Display all medication records."""
    try:
        with open("medications.csv", "r") as file:
            reader = csv.reader(file)
            print("\nMedication records:")
            for row in reader:
                if len(row) == 4:
                    print(f"Pet: {row[0]}")
                    print(f"Medicine: {row[1]}")
                    print(f"Dose: {row[2]}")
                    print(f"Time: {row[3]}")
                    print("-" *20)
    except FileNotFoundError:
        print("No medication records found!")

def search_pet():
    """Search for a pet by name."""
    pets = load_pets()
    name = input("Enter pet name to search:")
    for pet in pets:
        if pet["name"].lower() == name.lower():
            print(f"\nName: {pet['name']},")
            print(f"Species: {pet['species']},")
            print(f"Age: {pet['age']}")
            return
    print("Pet not found!")

def delete_pet():
    """Delete a pet from the system"""
    pets = load_pets()
    name = input ("Enter the name of the pet to delete:")
    for pe in pets:
        if pet["name"].lower() == name.lower():
            pets.remove(pet)
            save_pets(pets)
            print("Pet deleted successfully!")
            return
    print("Pet not found!")


def main():
    """Main menu"""
    while True:
        print("\nPet Care Manager")
        print("1. Add pet")
        print("2. View pets")
        print("3. Search pet")
        print("4. Delete pet")
        print("5. Add medication")
        print("6. View medications")
        print("7. Exit")

        try:
            choice = int(input("Enter your choice:"))
        except ValueError:
            print("Please enter a valid number.")
            continue

        if choice == 1:
            add_pet()
        elif choice == 2:
            view_pets()
        elif choice == 3:
            search_pet()
        elif choice == 4:
            delete_pet()
        elif choice == 5:
            add_medications()
        elif choice == 6:
            view_medications()
        elif choice == 7:
            print("Goodbye!")
            break
        else:
            print("Invalid option.")

main()
