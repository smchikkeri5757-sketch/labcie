def students_details(USN, name, div, age):
    result = (
        f"student USN:{USN}\n"
        f"student Name:{name}\n"
        f"student Div:{div}\n"
        f"student Age:{age}\n"
    )
    return result

if __name__ == "__main__":
    USN = "01FE24BA268"
    name = "Sahana"
    div = "E"
    age = "18"
    print(students_details(USN, name, div, age))