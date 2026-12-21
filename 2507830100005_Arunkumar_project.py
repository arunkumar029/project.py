print("=================================================================")
print("        SMARTCAMPUS UTILITY & ACCESS PASS GENERATOR")
print("=================================================================")

# User Category
category = int(input("Select User Category (1: Student, 2: Faculty/Staff): "))

# Variables
base_fee = 0
discount = 0
parking_fee = 0
peak_surcharge = 0
electricity_bill = 0

# User ki information 

if category == 1:
    print("Student selected")

    sub_category = input("Enter Sub-Category (UG / PG): ")

    cgpa = float(input("Enter Student CGPA (0.0 - 10.0): "))

    # CGPA Validation
    if cgpa < 0 or cgpa > 10:
        print("[ERROR] CGPA must be between 0.0 and 10.0")
    else:

        # Base fee
        if sub_category == "UG" or sub_category == "ug":
            base_fee = 500
        elif sub_category == "PG" or sub_category == "pg":
            base_fee = 350
        else:
            print("[ERROR] Invalid student sub-category")

        # Merit Discount
        if cgpa >= 8.5:
            discount = base_fee * 20 / 100
        elif cgpa >= 7.5:
            discount = base_fee * 10 / 100
        else:
            discount = 0

elif category == 2:
    print("Faculty/Staff selected")

    sub_category = input("Enter Sub-Category (Resident / Visiting): ")

    years = int(input("Enter Years of Service: "))

    # Years validation
    if years < 0:
        print("[ERROR] Years of Service cannot be negative")
    else:

        # Base fee
        if sub_category == "Resident" or sub_category == "resident":
            base_fee = 800
        elif sub_category == "Visiting" or sub_category == "visiting":
            base_fee = 1200
        else:
            print("[ERROR] Invalid faculty sub-category")

        # Service Discount
        if years > 10:
            discount = base_fee * 15 / 100
        else:
            discount = 0

else:
    print("[ERROR] Invalid User Category")


# PARKING 

if category == 1 or category == 2:

    parking = int(input("Select Parking Permit (0: None, 2: Two-Wheeler, 4: Four-Wheeler): "))

    if parking == 0:
        parking_fee = 0

    elif parking == 2:
        parking_fee = 200

    elif parking == 4:
        parking_fee = 600

        # Student Four-Wheeler surcharge
        if category == 1:
            peak_surcharge = 150

    else:
        print("[ERROR] Invalid Parking Option")


# ELECTRICITY BILL 

if category == 1 or category == 2:

    units = float(
        input("Enter Monthly Electricity Consumption (in kWh): ")
    )

    if units < 0:
        print("[ERROR] Electricity units cannot be negative")

    else:

        if units <= 100:
            electricity_bill = (units * 3) + 50

        elif units <= 300:
            electricity_bill = (100 * 3) + ((units - 100) * 5) + 100

        elif units <= 500:
            electricity_bill = ((100 * 3)+ (200 * 5)+ ((units - 300) * 7.5) + 150)

        else:
            electricity_bill = ((100 * 3)+ (200 * 5)+ (200 * 7.5)+ ((units - 500) * 10)+ 250 )

# FINAL CALCULATION 

net_pass_fee = base_fee - discount
net_pass_parking = net_pass_fee + parking_fee + peak_surcharge
total_monthly_payable = net_pass_parking + electricity_bill

#  OUTPUT 

print()
print("=================================================================")
print("              CALCULATED INVOICE BREAKDOWN")
print("=================================================================")

print("Base Access Pass Fee       : ₹", format(base_fee, ".2f"))
print("Discount                   : -₹", format(discount, ".2f"))
print("Parking Fee                : ₹", format(parking_fee, ".2f"))
print("Peak Surcharge             : ₹", format(peak_surcharge, ".2f"))

print("=================================================================")

print("Net Pass & Parking Total   : ₹",format(net_pass_parking, ".2f"))
print("Electricity Bill           : ₹", format(electricity_bill, ".2f"))

print("=================================================================")

print("TOTAL MONTHLY PAYABLE      : ₹",format(total_monthly_payable, ".2f"))

print("=================================================================")
