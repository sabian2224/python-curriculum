car_type = "Diesel"
emission_level = 25
day = "Weekend"

if car_type == "Electric":
    print("Entry Allowed")
elif car_type == "Hybrid":
    if emission_level < 50:
        print("Entry Allowed")
    else:
        print("Entry Denied")
elif car_type == "Diesel":
    if  day == "Weekend" and emission_level < 30:
        print("Entry Allowed")
    else:
        print("Entry Denied")
else:
    print("Something went wrong...")