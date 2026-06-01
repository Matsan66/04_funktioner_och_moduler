####################
# Veckouppgift 4
####################

# 2. Öva på funktioner och moduler

# 1. Skriv en funktion som tar en sträng som parameter. När den anropas
# ska den skriva ut strängen och "är en fena på programmering".

def print_greeting(input_name):
    print(f"\n{input_name} är en fena på programmering")

" ---------------------------------------------------------------------------"

# 2a. Skriv en funktion med namnet "eko". När den anropas med en sträng
# ska den upprepa strängen, och skriva ut resultatet.
# 2b Lägg till en parameter "count", som avgör hur många ekon som ska skapas.

def eko(input_to_eko, count):
    for i in range(count):
        print(f"{input_to_eko}", end="")

" ---------------------------------------------------------------------------"

# 3. Koden ska sluta loopa efter 5 varv. Flytta den in i en funktion och justera
# den enligt kommentaren.

def loop_five():
    end = 5
    y = 1
    for x in range(1, 100):
        y *= 2
        if x == 5:
            break
    print(y)

" ---------------------------------------------------------------------------"

# 4. Skriv en funktion med namnet last. Den ska ta en lista som parameter och
# returnera det sista elementet i listan.

def last(in_list):
    return in_list[-1]

" ---------------------------------------------------------------------------"

# 5. Skriv en funktion med namnet cut_edges. Den ska ta en lista som parameter.
# När den anropas ska den returnera en ny lista, där den har tagit bort första och
# sista elementet.

def cut_edges(input_list):
    return input_list[1:-1]

" ---------------------------------------------------------------------------"

# 6. Lös felen i koden

def increase(x):
    x += 1
    return x

" ---------------------------------------------------------------------------"

# 7. Bygg en funktion med namnet average. Den ska ta parametrar: x och y.
# Båda ska vara tal. Funktionen ska returnera medelvärdet.

def average(x, y):

    try:
        float(x) # Ett tal i x
    except:
        return None # inget tal i x

    try:
        float(y) # Ett tal i y
    except:
        return None # inget tal i y

    return (float(x) + float(y)) / 2

" ---------------------------------------------------------------------------"

# 8. Gör en funktion som kan skriva ut innehållet i en lista lite snyggare.
# Först ska funktionen tala om ifall listan är tom, eller hur många element
# den har. Sedan ska funktionen skriva ut elementen i en punktlista.

def pretty_print(input_list):

    list_length = len(input_list)
    if list_length < 1:
        print("Listan är tom!")
    else:
        print(f"Listan har {list_length} element:")
        for i in range(list_length):
            print(f"{i + 1}. {input_list[i]}")

pretty_print([2, 6, 3, 3.14, "a"])







