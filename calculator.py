def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        raise ValueError("Nie można dzielić przez zero!")
    return a / b

print("Wynik dodawania:", add(5, 3))
print("Wynik odejmowania:", subtract(10, 4))
print("Wynik mnożenia:", multiply(6, 8))
print("Wynik dzielenia:", divide(20, 5))

print("Witaj w prostym kalkulatorze!")
print("Wybierz operację: (1-4)")
print("1. Dodawanie")
print("2. Odejmowanie")
print("3. Mnożenie")
print("4. Dzielenie")

choice = input("Wprowadź numer operacji (1/2/3/4): ")
a = float(input("Wprowadź pierwszą liczbę: "))
b = float(input("Wprowadź drugą liczbę: "))

if choice == '1':
    print("Wynik:", add(a, b))
elif choice == '2':
    print("Wynik:", subtract(a, b))
elif choice == '3':
    print("Wynik:", multiply(a, b))
elif choice == '4':
    try:
        print("Wynik:", divide(a, b))
    except ValueError as e:
        print("Błąd:", e)
else:
    print("Nieprawidłowy wybór operacji.")