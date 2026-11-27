import sys

def student_details(name, usn, college, city):
    return {
        "name": name,
        "usn": usn,
        "college": college,
        "city": city
    }

if __name__ == "__main__":
    name = sys.argv[1]
    usn = sys.argv[2]
    college = sys.argv[3]
    city = sys.argv[4]

    details = student_details(name, usn, college, city)

    print("Student Name:", details["name"])
    print("USN:", details["usn"])
    print("College:", details["college"])
    print("City:", details["city"])