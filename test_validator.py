from validator import validate_cin

cin = "X72900KA2020PTC134567"

result = validate_cin(cin)

print("Valid CIN" if result[0] else "Invalid CIN")