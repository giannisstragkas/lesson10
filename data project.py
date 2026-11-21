students_list = [
    {
    "id": 1001,
    "name": "Bart",
    "surname": "Simpson",
    "Fathers_name": "Homer",
    "age": 10,
    "class": 4,
    "id_number": "AN123949"
    },
    {
        "id": 1002,
        "name": "Lisa",
        "surname": "Papadopoulou",
        "Fathers_name": "Andreas",
        "age": 11,
        "class": 5,
        "id_number": "AE243949"
    },
    {
        "id": 1003,
        "name": "George",
        "surname": "Diamantoopoulos",
        "Fathers_name": "Dimitris",
        "age": 9,
        "class": 2,
        "id_number": "AM390484"
    }
]

while True:
    # BLACK BOX
    print("1) Create Pupil")
    print("2) Print")
    print("3) Update Pupil")
    print("4) Create Pupil")
    print("5) Exit\n")
    choice = int(input("Choose an action from 1 to 5: "))
    # BLACK BOX

    if choice == 1:
        print("NEW STUDENT: \n")
        while True:
            name = input("Give name: ").capitalize()
            surname = input("Give surname: ").capitalize()
            fathers_name = input("Give fathers name: ").capitalize()
            if name == students_list[0]['name'] and surname == students_list[0]['surname'] and fathers_name == students_list[0]['Fathers_name']:
                print("You can't use same data from a previous one")
            elif name == students_list[1]['name'] and surname == students_list[1]['surname'] and fathers_name == students_list[1]['Fathers_name']:
                print("You can't use same data from a previous one")
            elif name == students_list[2]['name'] and surname == students_list[2]['surname'] and fathers_name == students_list[2]['Fathers_name']:
                print("You can't use same data from a previous one")
            else:
                break
        while True:
            age = input("Give age: ")
            if not age.isdigit():
                print("Only an integer")
            else:
                break
        while True:
            class1 = input("Give class: ")
            if not class1.isdigit():
                print("Only an integer")
            else:
                break
        id_number = input("Give id number: ")
        print()
        pupil1 = dict()
        pupil1['name'] = name
        pupil1["surname"] = surname
        pupil1["Fathers_name"] = fathers_name
        pupil1["age"] = age
        pupil1["class"] = class1
        pupil1["id_number"] = id_number.upper()
        students_list.append(pupil1)

        print("NEW STUDENT: ")
        print(f"Name: {pupil1['name']}")
        print(f"Surname: {pupil1['surname']}")
        print(f"Father's_name: {pupil1['Fathers_name']}")
        print(f"Age: {pupil1['age']}")
        print(f"Class: {pupil1['class']}")
        print(f"Id_number: {pupil1['id_number']}")


    elif choice == 2:
        pass
    elif choice == 3:
        pass
    elif choice == 4:
        pass
    elif choice == 5:
        print("You left the program. Bye!")
        break
    print()