def student_details(name, usn, college, city):
    return {
        "name": name,
        "usn": usn,
        "college": college,
        "city": city
    }

if __name__ == "__main__":
    name = input("Enter student name: ")
    usn = input("Enter USN: ")
    college = input("Enter college name: ")
    city = input("Enter city: ")

    details = student_details(name, usn, college, city)

    print("Student Name:", details["name"])
    print("USN:", details["usn"])
    print("College:", details["college"])
    print("City:", details["city"])