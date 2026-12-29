import re
def validate_gstin(gstin):
    pattern = r"^[0-9]{2}[A-Z]{5}[0-9]{4}[A-Z][1-9A-Z]Z[0-9A-Z]$"
    if re.match(pattern, gstin):
        return "GSTIN format is valid"
    return "Invalid GSTIN format"
gstin = input("Enter GSTIN: ")
print(Validate_gstin(gstin))
