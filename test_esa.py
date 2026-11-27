from esa import student_details

def test_student_details():
    details = student_details("Manjunath", "01FE25BCA019", "KLE Tech", "Hubballi")

    assert details["name"] == "Manjunath"
    assert details["usn"] == "01FE25BCA019"
    assert details["college"] == "KLE Tech"
    assert details["city"] == "Hubballi"