print("=== Curreny Conveter ===")

print("Choose a conversion: ")
print("1. USD to ZAR")
print("2. EUR to ZAR")
print("3. GBP tO ZAR")

choice = input("Enter option (1, 2, or 3): ")
amount = float(input("Enter amount to convert: "))

usd_to_zar = 18.20
eur_to_zar = 19.80
gbp_to_zar = 22.50

if choice == "1" :
    result = amount * usd_to_zar
    print(f"{amount} USD = {result: .2f} ZAR")

elif choice == "2" :
    result = amount * eur_to_zar
    print(f"{amount} EUR = {result: .2f} ZAR")  

elif choice == "3" :
    result = amount * gbp_to_zar
    print(f"{amount} GBP = {result: .2f} ZAR") 

else:
    print("Invalid option selected.")        