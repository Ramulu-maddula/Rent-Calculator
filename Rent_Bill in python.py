# Calculate bachelors Room rent pay using Python

rent = int(input("Enter Room Rent Fees: "))

Electricity_bill =int(input("Enter electricity bill: "))

Food_amount = int(input("Enter total food amount: "))

Persons = int(input("enter number of persons: "))



total_amount = (rent + Electricity_bill + Food_amount)//Persons

print(f"Per Head to pay amount is: {total_amount}")

