from datetime import datetime


def validate_cin(cin):

    cin = cin.strip().upper()

    if not cin:
        return False, "CIN cannot be empty"

    if len(cin) != 21:
        return False, "CIN must contain exactly 21 characters"

    # Check listing status
    if cin[0] not in ["L", "U"]:
        return False, "Invalid listing status"

    # Check industry code
    if not cin[1:6].isdigit():
        return False, "Invalid industry code"

    # Check state code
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

    current_year = datetime.now().year

    if int(year) > current_year or int(year) < 1850:
        return False, "Invalid incorporation year"

    # Check company type
    valid_types = [
    "GOI", "SGC", "PLC", "PTC",
    "OPC", "FLC", "FTC", "ULL", "ULT",
    "GAP", "GAT", "NPL"
]

    if cin[12:15] not in valid_types:
        return False, "Invalid company type"

    # Check registration number
    if not cin[15:21].isdigit():
        return False, "Invalid registration number"

    return True, "CIN format is correct"