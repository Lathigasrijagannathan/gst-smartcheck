def calculate_gst(amount,gst_rate):
    gst = amount * gst_rate/ 100
    total = amount + gst
    return gst, total
amount = float(input("Enter invoice amount:"))
gst_rate = float(input("Enter GST rate:"))
gst, total = calculate_gst(amount, gst_rate)
print("GST Amount:", gst)
print("Total Amount:" , total)
