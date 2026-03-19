from phonebook import (
    create_table,
    insert_from_csv,
    insert_from_console,
    update_first_name,
    update_phone,
    show_all,
    search_name,
    search_prefix,
    delete_name,
    delete_phone
)


while True:
    print("\nPHONEBOOK MENU")
    print("1 - Create table")
    print("2 - Insert from CSV")
    print("3 - Insert from console")
    print("4 - Update first name")
    print("5 - Update phone")
    print("6 - Show all contacts")
    print("7 - Search by name")
    print("8 - Search by phone prefix")
    print("9 - Delete by name")
    print("10 - Delete by phone")
    print("0 - Exit")

    choice = input("Choose option: ")

    if choice == "1":
        create_table()
    elif choice == "2":
        insert_from_csv()
    elif choice == "3":
        insert_from_console()
    elif choice == "4":
        update_first_name()
    elif choice == "5":
        update_phone()
    elif choice == "6":
        show_all_contacts()
    elif choice == "7":
        search_by_name()
    elif choice == "8":
        search_by_phone_prefix()
    elif choice == "9":
        delete_by_name()
    elif choice == "10":
        delete_by_phone()
    elif choice == "0":
        print("Goodbye")
        break
    else:
        print("Wrong choice")