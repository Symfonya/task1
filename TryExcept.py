try:
    print(int("hello"))
except ValueError:
    print("NELZYA")
try:
    age = int(input("age: "))
    print(2025 - age)
except ValueError:
    print("Vvedite korrektnoe chislo")


def exError():
    x = [15, 7, 43, 35, 89, 46]
    try:
        san = int(input("Vvedite chislo: "))

        print(x[san - 1])
    except IndexError:
        print("Vvedite chislo c 0 po 5! ")


exError()
