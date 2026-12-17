import os

file_name = os.path.join(os.path.dirname(os.path.abspath(__file__)), "books.txt")
books = []


def load_books():
    try:
        with open(file_name, "r", encoding="utf-8") as file:
            for line in file:
                if line.strip() != "":
                    data = line.strip().split(";")
                    book = [int(data[0]), data[1], data[2], int(data[3]),
                            int(data[4]), int(data[5])]
                    books.append(book)
    except FileNotFoundError:
        pass


def save_books():
    with open(file_name, "w", encoding="utf-8") as file:
        for book in books:
            file.write(f"{book[0]};{book[1]};{book[2]};{book[3]};{book[4]};{book[5]}\n")


def read_number(message, minimum, maximum=None):
    while True:
        try:
            number = int(input(message))
            if number >= minimum and (maximum is None or number <= maximum):
                return number
        except ValueError:
            pass
        print("Введите допустимое число.")


def read_text(message):
    while True:
        text = input(message).strip()
        if text != "" and ";" not in text:
            return text
        print("Введите непустой текст без символа ;")


def show_book(book):
    print(f"ID: {book[0]} | Название: {book[1]} | Автор: {book[2]} | Год: {book[3]} | Всего: {book[4]} | Выдано: {book[5]} | Свободно: {book[4] - book[5]}")


def show_all():
    if len(books) == 0:
        print("Каталог пуст.")
    else:
        for book in books:
            show_book(book)


def find_by_id():
    if len(books) == 0:
        print("Каталог пуст.")
        return None

    book_id = read_number("Введите ID книги: ", 1)
    for book in books:
        if book[0] == book_id:
            return book
    print("Книга не найдена.")
    return None


def add_book():
    book_id = 1
    for book in books:
        if book[0] >= book_id:
            book_id = book[0] + 1

    title = read_text("Название: ")
    author = read_text("Автор: ")
    year = read_number("Год: ", 1)
    total = read_number("Всего экземпляров: ", 0)
    issued = read_number("Выдано экземпляров: ", 0, total)
    books.append([book_id, title, author, year, total, issued])
    save_books()
    print("Книга добавлена.")


def search_books():
    fragment = read_text("Введите фрагмент названия или автора: ").lower()
    found = False
    for book in books:
        if fragment in book[1].lower() or fragment in book[2].lower():
            show_book(book)
            found = True
    if not found:
        print("Книги не найдены.")


def edit_book():
    book = find_by_id()
    if book is not None:
        show_book(book)
        book[1] = read_text("Новое название: ")
        book[2] = read_text("Новый автор: ")
        book[3] = read_number("Новый год: ", 1)
        book[4] = read_number("Всего экземпляров: ", 0)
        book[5] = read_number("Выдано экземпляров: ", 0, book[4])
        save_books()
        print("Книга изменена.")


def delete_book():
    book = find_by_id()
    if book is not None:
        books.remove(book)
        save_books()
        print("Книга удалена.")


def issue_books():
    book = find_by_id()
    if book is not None:
        free = book[4] - book[5]
        if free == 0:
            print("Свободных экземпляров нет.")
        else:
            print("Свободно:", free)
            count = read_number("Сколько экземпляров выдать: ", 1, free)
            book[5] = book[5] + count
            save_books()
            print("Экземпляры выданы.")


def return_books():
    book = find_by_id()
    if book is not None:
        if book[5] == 0:
            print("Выданных экземпляров нет.")
        else:
            print("Выдано:", book[5])
            count = read_number("Сколько экземпляров вернуть: ", 1, book[5])
            book[5] = book[5] - count
            save_books()
            print("Возврат принят.")


def statistics():
    total = 0
    issued = 0
    for book in books:
        total = total + book[4]
        issued = issued + book[5]

    print("Наименований:", len(books))
    print("Всего экземпляров:", total)
    print("Выдано:", issued)
    print("Свободно:", total - issued)


load_books()

while True:
    print("\nБиблиотека")
    print("1. Показать все книги")
    print("2. Добавить книгу")
    print("3. Найти по фрагменту названия или автора")
    print("4. Изменить книгу")
    print("5. Удалить книгу")
    print("6. Выдать экземпляры")
    print("7. Принять возврат")
    print("8. Статистика")
    print("0. Выход")

    choice = input("Выберите пункт меню: ")

    if choice == "1":
        show_all()
    elif choice == "2":
        add_book()
    elif choice == "3":
        search_books()
    elif choice == "4":
        edit_book()
    elif choice == "5":
        delete_book()
    elif choice == "6":
        issue_books()
    elif choice == "7":
        return_books()
    elif choice == "8":
        statistics()
    elif choice == "0":
        save_books()
        print("Работа завершена.")
        break
    else:
        print("Неверный пункт меню.")
