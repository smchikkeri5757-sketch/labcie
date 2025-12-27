from students import student_details

def test_students_details():
    expected_output = (
        "student USN:01FE24BCA268\n"
        "student Name:Sahana\n"
        "student div:E\n"
        "student age:18\n"
    )
    assert student_details("01FE24BCA268", "Sahana", "E", 18) == expected_output 