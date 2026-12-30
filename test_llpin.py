from llpin_validator import validate_llpin

llpin = input("Enter LLPIN: ")

is_valid, message = validate_llpin(llpin)

if is_valid:
    print("Valid LLPIN")
else:
    print("Invalid LLPIN")
    print("Reason:", message)