name = input("Enter your name:")
age = int(input("Enter your age: "))
if age >= 18:
  print(f"Hello {name} you are allowed to vote! ")

  print(f"\nPrinting your name three times: ")
  for i in range(3):
    print(f"{i + 1}. {name}")