def validate_gstin(gstin):
    import re
    pattern = r"^[0-9]{2}[A-Z]{5}[0-9]{4}[A-Z][1-9A-Z]Z[0-9A-Z]$"
    return bool(re.match(pattern, gstin))


def calculate_gst(amount, rate):
    gst = amount * rate / 100
    return gst, amount + gst


def check_duplicates(numbers):
    return list(set(
        n for n in numbers if numbers.count(n) > 1
    ))


print("===== GST SMARTCHECK =====")
print("1. Validate GSTIN")
print("2. Calculate GST")
print("3. Check Duplicate Invoices")

choice = input("Choose option: ")

if choice == "1":
    gstin = input("Enter GSTIN: ")
    print("Valid" if validate_gstin(gstin) else "Invalid")

elif choice == "2":
    amount = float(input("Enter amount: "))
    rate = float(input("Enter GST rate: "))
    gst, total = calculate_gst(amount, rate)
    print("GST:", gst)
    print("Total:", total)

elif choice == "3":
    numbers = input("Enter invoice numbers separated by comma: ")
    result = check_duplicates(numbers.split(","))
    print("Duplicates:", result)

else:
    print("Invalid option")
