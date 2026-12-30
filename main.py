import csv
from validator import validate_cin
from cin_parser import extract_cin_details
from llpin_validator import validate_llpin

print("CIN & LLPIN Bulk Validator")
print("Enter one identifier per line.")
print("Type DONE when finished.\n")

identifiers = []

while True:
    identifier = input("Enter CIN/LLPIN: ").strip().upper()

    if identifier == "DONE":
        break

    if identifier:
        identifiers.append(identifier)

print("\n========== VALIDATION RESULTS ==========")
results = []

for identifier in identifiers:

    print(f"\nIdentifier: {identifier}")
    result = {
    "Identifier": identifier,
    "Type": "",
    "Status": "",
    "Reason": ""
}

    if len(identifier) == 21:

        is_valid, message = validate_cin(identifier)

        if is_valid:
            print("Status: Valid CIN")
            result["Type"] = "CIN"
            result["Status"] = "Valid"

            details = extract_cin_details(identifier)

            for key, value in details.items():
                print(f"{key}: {value}")
        else:
            print("Status: Invalid CIN")
            print("Reason:", message)
            result["Type"] = "CIN"
            result["Status"] = "Invalid"
            result["Reason"] = message

    elif len(identifier) == 8:

        is_valid, message = validate_llpin(identifier)

        if is_valid:
            print("Status: Valid LLPIN")
            result["Type"] = "LLPIN"
            result["Status"] = "Valid"

        else:
            print("Status: Invalid LLPIN")
            print("Reason:", message)
            result["Type"] = "LLPIN"
            result["Status"] = "Invalid"
            result["Reason"] = message

    else:
        print("Status: Invalid Identifier")
        print("Reason: Incorrect identifier length")

        result["Type"] = "Unknown"
        result["Status"] = "Invalid"
        result["Reason"] = "Incorrect identifier length"

    results.append(result)


with open("validation_results.csv", "w", newline="", encoding="utf-8") as file:

    writer = csv.DictWriter(
        file,
        fieldnames=["Identifier", "Type", "Status", "Reason"]
    )

    writer.writeheader()
    writer.writerows(results)

print("\nCSV file created successfully!")
print("\n========== END OF RESULTS ==========")
print("Total identifiers:", len(identifiers))