####################
# Veckouppgift 4
####################

# 1 Läsa och förstå kod
# Skriv ner vad du tror kommer skrivas ut. Skriv sedan in koden i din IDE, exakt som den står,
# och kör den. Fick du samma resultat som du trodde? Om inte, varför?

# 1a. Vad skrivs ut?
# Svar = test
print("\nUppgift 1:1a")
print("---------------")


def foo(t):
    print("test")


foo("Hej")

# -------------------------------------------------

# 1b. Vad skrivs ut?
# Svar = 3 5
print("\nUppgift 1:1b")


def fun(x, y):
    return x * y


print(3, 5)

# -------------------------------------------------

# 1c. Vad skrivs ut?
# Svar = 15
print("\nUppgift 1:1c")


def fun(x, y):
    return x * y


print(fun(3, 5))

# -------------------------------------------------

# 1d. Vad skrivs ut?
# Svar = 25
print("\nUppgift 1:1d")


def fun2(i):
    return 5 * i


x = 2
y = 3
a = fun2(x) + fun2(y)
print(a)

# -------------------------------------------------

# 1e. Vad skrivs ut?
# Svar = 7
print("\nUppgift 1:1e")
a = 5


def fun3(a):
    a += 1


a += 2
print(a)

# -------------------------------------------------

# 1f. Vad skrivs ut?
# Svar = 18
print("\nUppgift 1:1f")


def foo(i):
    return 2 * i * i


def goo(x, y):
    return x(y)


a = goo(foo, 3);
print(a)

# -------------------------------------------------

# 1g.   Funktionen "isinstance" kan kontrollera en variabels datatyp.
#       Vad gör funktionen is_number?
print("\nUppgift 1:1g")
# Går det att förbättra koden?
#
# # Svar:
# Funktionen kontrollerar om argumentet är ett nummer (int och därefter om det är en float). Om något
# kriteria är sant returneras True.
#
# Om man bara vill veta om det imatade talet är en int eller en float kan man använda
# nedanstående oneliner (bortkommenterat). Om man vill veta om det är en int eller en float
#   kan man välja det längre alternativet.

"""
def is_number(x):

    return isinstance(x, (int, float))

print(is_number(5.5))
print(is_number(42))

"""


def is_number(x):
    if isinstance(x, int):
        return 1
    elif isinstance(x, float):
        return 2
    else:
        return None


input_argument_list = [5.5, 42, "Kalle"]

for i in range(len(input_argument_list)):

    input_argument = input_argument_list[i]

    if input_argument:
        if is_number(input_argument_list[i]) == 1:
            print("The number is an int")
        elif is_number(input_argument_list[i]) == 2:
            print("The number is a float")
        else:
            print("Invalid number")

# -------------------------------------------------

# 1h.
# Svar = Funktionen tar en lista med ord som argument och sparar alla ord som är mellan 5 och 7 bokstäver
#       i en ny lista. Den nya listan returneras av funktionen.
# I exemplet : how's", 'going', 'coding
print("\nUppgift 1:1h:1")


def average_words(strings):
    found = []
    for item in strings:
        if 4 < len(item) < 8:
            found.append(item)
    return found


new_list = average_words(["sup", "how's", "it", "going", "reflecting", "on", "programs", "and", "coding"])
print(new_list)

# -------------------------------------------------

# 1i. En uppgift i tre delar:
"""
Lista ut vad som är funktionens syfte, baserad på namn och sammanhang.
Lista ut vad som ska vara det förväntade resultatet för de tre testlistorna.
Rätta felen, så funktionen gör det den ska.
"""
# Svar =
# 1.    Funktinen tar en lista med nummer som argument. Den går igenom samtliga
#       nummer i listan och sparar det lägsta i variabeln counter.
# 2.    -11, 0, 0

print("\nUppgift 1:1i")


def find_min(numbers):
    if len(numbers) < 1:
        print("Parameterlistan är tom. Försök igen.")
    else:
        counter = numbers[0]
        for item in numbers:
            if item < counter:
                counter = item
        return counter


def main():
    print(f"The smallest item is: {find_min([10, 3, -4, -11])}")
    print(f"The smallest item is: {find_min([])}")
    print(f"The smallest item is: {find_min([100])}")


if __name__ == "__main__":
    main()