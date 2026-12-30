from validator import validate_cin

cin = ""

result = validate_cin(cin)

print("Valid CIN" if result[0] else result[1])