def extract_cin_details(cin):

    cin = cin.strip().upper()

    details = {
        "listing_status": "Listed" if cin[0] == "L" else "Unlisted",
        "industry_code": cin[1:6],
        "state_code": cin[6:8],
        "incorporation_year": cin[8:12],
        "company_type": cin[12:15],
        "registration_number": cin[15:21]
    }

    return details