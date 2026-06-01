import ova_funktioner_och_moduler

def present_menu():
    print("\n--------------------------")
    print("Menu")
    print("--------------------------")
    print("1. print_greeting")
    print("2. eko")
    print("3. loop_five")
    print("4. last")
    print("5. cut_edges")
    print("6. increase")
    print("7. average")
    print("8. pretty_print")

    return int(input("\nVilken funktion vill du testa: "))


def main():

    user_selction = present_menu()

    match user_selction:
        case 1:
            print("Övning 2:1")
            ova_funktioner_och_moduler.print_greeting(input("Skriv ditt namn: "))

        case 2:
            print("Övning 2:2")
            input_string = input("Skriv vad som ska repeteras: ")
            number_repetitions = int(input("Hur många gånger ska det repeteras: "))
            ova_funktioner_och_moduler.eko(input_string, number_repetitions)

        case 3:
            print("Övning 2:3")
            ova_funktioner_och_moduler.loop_five()

        case 4:
            print("Övning 2:4")
            input_list = [2, 4, 6, 8]
            print(f"List sent to function last = {input_list}")
            print(ova_funktioner_och_moduler.last(input_list))

        case 5:
            print("Övning 2:5")
            input_list = [2, 4, 6, 8]
            print(f"List sent to function last = {input_list}")
            print(ova_funktioner_och_moduler.cut_edges(input_list))

        case 6:
            print("Övning 2:6")
            print(ova_funktioner_och_moduler.increase(int(input("Vilket tal vill du öka med 1: "))))

        case 7:
            print("Övning 2:7")
            tal_1 = input("Ange tal ett som argument till funktionen average: ")
            tal_2 = input("Ange tal två som argument till funktionen average: ")

            result = ova_funktioner_och_moduler.average(tal_1, tal_2)

            if result:
                print(result)
            else:
                print("\nDet var fel i input till funktionen.")

        case 8:
            print("Övning 2:8")
            input_list = ["a", "b", 3.14]
            print(f"\nList sent to function last = {input_list}")
            ova_funktioner_och_moduler.pretty_print(input_list)


if __name__ == "__main__":
    main()