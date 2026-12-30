from validator import validate_cin
from cin_parser import extract_cin_details

cin = input("Enter CIN: ")

is_valid, message = validate_cin(cin)

if is_valid:
    print("Valid CIN")

    details = extract_cin_details(cin)

    for key, value in details.items():
        print(f"{key}: {value}")

else:
    print("Invalid CIN")
    print("Reason:", message)