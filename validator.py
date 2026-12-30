def validate_cin(cin):

    # Step 1: Remove unnecessary spaces
    cin = cin.strip().upper()

    # Step 2: Check whether input is empty
    if not cin:
        return False, "CIN cannot be empty"

    # Step 3: Check CIN length
    if len(cin) != 21:
        return False, "CIN must contain exactly 21 characters"

    # Step 4: Check listing status
    if cin[0] not in ["L", "U"]:
        return False, "Invalid listing status"
    # Step 5: Check industry code
    if not cin[1:6].isdigit():
        return False, "Invalid industry code"
    # Step 6: Check state code
    valid_states = [
        "AN", "AP", "AR", "AS", "BR", "CH", "CG",
        "DD", "DL", "GA", "GJ", "HR", "HP", "JH",
        "JK", "KA", "KL", "LA", "LD", "MH", "ML",
        "MN", "MP", "MZ", "NL", "OD", "PB", "PY",
        "RJ", "SK", "TN", "TS", "TR", "UP", "UK",
        "WB"
    ]

    if cin[6:8] not in valid_states:
        return False, "Invalid state code"
        # Check incorporation year
    year = cin[8:12]

    if not year.isdigit():
        return False, "Invalid incorporation year"

    if int(year) > 2026 or int(year) < 1850:
        return False, "Invalid incorporation year"
        # Check company type
    valid_types = ["PTC", "PLC", "OPC"]

    if cin[12:15] not in valid_types:
        return False, "Invalid company type"
        # Check registration numbers
    if not cin[15:21].isdigit():
        return False, "Invalid registration number"
    
    

    return True, "CIN format is correct"