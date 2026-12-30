def validate_llpin(llpin):

    llpin = llpin.strip().upper()

    if not llpin:
        return False, "LLPIN cannot be empty"

    if len(llpin) != 8:
        return False, "LLPIN must contain exactly 8 characters"

    if not llpin[:3].isalpha():
        return False, "First 3 characters must be letters"

    if llpin[3] != "-":
        return False, "Missing hyphen"

    if not llpin[4:].isdigit():
        return False, "Last 4 characters must be digits"

    return True, "LLPIN format is correct"