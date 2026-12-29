def check_duplicates(invoice_numbers):
    seen = set()
    duplicates = []

    for number in invoice_numbers:
        if number in seen:
            duplicates.append(number)
        else:
            seen.add(number)

    return duplicates


invoices = ["INV101", "INV102", "INV103", "INV101"]

result = check_duplicates(invoices)

if result:
    print("Duplicate invoices found:", result)
else:
    print("No duplicate invoices found")
