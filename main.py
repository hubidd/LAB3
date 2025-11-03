from library import Library

def main():

    library = Library()
    print("BIBLIOTEKA")

    while True:
        print("\nOpcje:")
        print("1. Dodaj książkę")
        print("2. Lista książek")
        print("3. Wypożycz książkę")
        print("4. Oddaj książkę")
        print("5. Koniec")

        choice = input("\nWybierz opcję od 1 do 5: ")

        if choice == "1":
            title = input("Podaj tytuł: ")
            author = input("Podaj autora: ")
            year = input("Podaj rok: ")
            if year.isdigit():
                result = library.add_book(title, author, year)
                print (result)
            else:
                print ("Przy roku musi byc podana liczba")
        elif choice == "2":
            print(library.list_books())

        elif choice == "3":
            title = input("Podaj tytuł książki do wypożyczenia: ")
            result = library.borrow_book(title)
            print(result)

        elif choice == "4":
            title = input("Podaj tytuł książki do zwrócenia: ")
            result = library.return_book(title)
            print(result)

        elif choice == "5":
            print("Dziękujemy za skorzystanie z systemu biblioteki!")
            break
        else:
            print("Nieprawidłowy wybór. Spróbuj ponownie.")

if __name__ == "__main__":
    main()

