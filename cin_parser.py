def extract_cin_details(cin):

    cin = cin.strip().upper()

    state_names = {
        "AN": "Andaman and Nicobar Islands",
        "AP": "Andhra Pradesh",
        "AR": "Arunachal Pradesh",
        "AS": "Assam",
        "BR": "Bihar",
        "CH": "Chandigarh",
        "CG": "Chhattisgarh",
        "DD": "Daman and Diu",
        "DL": "Delhi",
        "GA": "Goa",
        "GJ": "Gujarat",
        "HR": "Haryana",
        "HP": "Himachal Pradesh",
        "JH": "Jharkhand",
        "JK": "Jammu and Kashmir",
        "KA": "Karnataka",
        "KL": "Kerala",
        "LA": "Ladakh",
        "LD": "Lakshadweep",
        "MH": "Maharashtra",
        "ML": "Meghalaya",
        "MN": "Manipur",
        "MP": "Madhya Pradesh",
        "MZ": "Mizoram",
        "NL": "Nagaland",
        "OD": "Odisha",
        "PB": "Punjab",
        "PY": "Puducherry",
        "RJ": "Rajasthan",
        "SK": "Sikkim",
        "TN": "Tamil Nadu",
        "TS": "Telangana",
        "TR": "Tripura",
        "UP": "Uttar Pradesh",
        "UK": "Uttarakhand",
        "WB": "West Bengal"
    }

    state_code = cin[6:8]

    company_types = {
        "PTC": "Private Company",
        "PLC": "Public Company",
        "OPC": "One Person Company",
        "GOI": "Government of India",
        "SGC": "State Government Company",
        "FLC": "Foreign Company",
        "FTC": "Foreign Company",
        "ULL": "Unlimited Liability Company",
        "ULT": "Unlimited Liability Company",
        "GAP": "Guarantee Company",
        "GAT": "Guarantee Company",
        "NPL": "Not-for-Profit Company"
    }

    details = {
        "listing_status": "Listed" if cin[0] == "L" else "Unlisted",
        "industry_code": cin[1:6],
        "state_code": state_code,
        "state_name": state_names.get(state_code, "Unknown"),
        "incorporation_year": cin[8:12],
        "company_type": company_types.get(cin[12:15], "Other"),
        "registration_number": cin[15:21]
    }

    return details