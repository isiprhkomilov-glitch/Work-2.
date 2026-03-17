# Практическая работа №2 (Комилов Р.Х) 
import pickle
import os

class Book:
    def __init__(self, name, author):
        self.name = name
        self.author = author
        self.status = "доступна"
    
    def __str__(self):
        return f"Название: {self.name}, Автор: {self.author}, Статус: {self.status}"


class User:
    def __init__(self, name):
        self.name = name
        self.my_books = []  # тут взятые книги
    
    def show_books(self, books):
        print("Доступные книги")
        for book in books:
            if book.status == "доступна":
                print(f"- {book.name} | {book.author}")
    
    def take_book(self, book_name, books):
        for book in books:
            if book.name == book_name:
                if book.status == "доступна":
                    book.status = "выдана"
                    self.my_books.append(book)
                    print(f"Вы взяли книгу: {book_name}")
                    return
                else:
                    print("Книга уже выдана")
                    return
        print("Книга не найдена")
    
    def return_book(self, book_name):
        for book in self.my_books:
            if book.name == book_name:
                book.status = "доступна"
                self.my_books.remove(book)
                print(f"Вы вернули книгу: {book_name}")
                return
        print("У вас нет такой книги")
    
    def show_my_books(self):
        print(f"\nВаши книги ({self.name})")
        if self.my_books:
            for book in self.my_books:
                print(f"- {book.name} | {book.author}")
        else:
            print("У вас нет взятых книг")
    
    def __str__(self):
        return f"Пользователь: {self.name}"


class Librarian(User):  #тут сделал наследование
    def __init__(self, name):
        super().__init__(name)
    
    def add_book(self, name, author, books):
        new_book = Book(name, author)
        books.append(new_book)
        print(f"Книга добавлена: {name}")
    
    def delete_book(self, name, books):
        for book in books:
            if book.name == name:
                books.remove(book)
                print(f"Книга удалена: {name}")
                return
        print("Книга не найдена")
    
    def show_all_books(self, books):
        print("\nВсе книги")
        for book in books:
            status = "доступна" if book.status == "доступна" else "выдана"
            print(f"{status} {book.name} | {book.author}")
    
    def register_user(self, name, users):
        new_user = User(name)
        users.append(new_user)
        print(f"Пользователь зарегистрирован: {name}")
    
    def show_all_users(self, users):
        print("Все пользователи")
        for user in users:
            print(f"- {user.name}")


#pickle
def save_data(books, users):
    print("Сохранение данных")
    try:
        with open("library_data.pkl", "wb") as f:
            data = {
                'books': books,
                'users': users
            }
            pickle.dump(data, f)
        print("Данные успешно сохранены")
    except Exception as e:
        print(f"Ошибка при сохранении данных: {e}")

def load_data():
    print("Загрузка данных")
    books = []
    users = []
    
    try:
        if os.path.exists("library_data.pkl"):
            with open("library_data.pkl", "rb") as f:
                data = pickle.load(f)
                books = data.get('books', [])
                users = data.get('users', [])
            print("Данные успешно загружены")
        else:
            print("Файл с данными не найден. Будет создан новый.")
    except Exception as e:
        print(f"Ошибка при загрузке данных: {e}")
    
    return books, users


def main():
    books, users = load_data()
    
    while True:
        print("Библиотечная система")
        print("1 - Библиотекарь")
        print("2 - Пользователь")
        print("3 - Сохранить и выйти")
        print("4 - Выход без сохранения")
        
        choice = input("Выберите действие: ")
        
        if choice == "1":
            librarian = Librarian("Библиотекарь")
            
            while True:
                print("\nМеню библиотекаря")
                print("1 - Добавить книгу")
                print("2 - Удалить книгу")
                print("3 - Зарегистрировать пользователя")
                print("4 - Показать всех пользователей")
                print("5 - Показать все книги")
                print("6 - Сохранить данные")
                print("7 - Назад")
                
                choice2 = input("Выберите действие: ")
                
                if choice2 == "1":
                    name = input("Название книги: ")
                    author = input("Автор: ")
                    librarian.add_book(name, author, books)
                elif choice2 == "2":
                    name = input("Название книги для удаления: ")
                    librarian.delete_book(name, books)
                elif choice2 == "3":
                    name = input("Имя нового пользователя: ")
                    librarian.register_user(name, users)
                elif choice2 == "4":
                    librarian.show_all_users(users)
                elif choice2 == "5":
                    librarian.show_all_books(books)
                elif choice2 == "6":
                    save_data(books, users)
                elif choice2 == "7":
                    break
        
        elif choice == "2":
            if not users:
                print("Нет зарегистрированных пользователей")
                continue
            
            print("\nВыберите пользователя")
            for i, user in enumerate(users):
                print(f"{i+1}. {user.name}")
            
            try:
                num = int(input("Введите номер: "))
                if 1 <= num <= len(users):
                    current_user = users[num-1]
                else:
                    print("Неверный номер")
                    continue
            except ValueError:
                print("Ошибка ввода")
                continue
            
            while True:
                print(f"\nМеню пользователя ({current_user.name})")
                print("1 - Показать доступные книги")
                print("2 - Взять книгу")
                print("3 - Вернуть книгу")
                print("4 - Показать мои книги")
                print("5 - Назад")
                
                choice3 = input("Выберите действие: ")
                
                if choice3 == "1":
                    current_user.show_books(books)
                elif choice3 == "2":
                    current_user.show_books(books)
                    name = input("Название книги: ")
                    current_user.take_book(name, books)
                elif choice3 == "3":
                    current_user.show_my_books()
                    name = input("Название книги: ")
                    current_user.return_book(name)
                elif choice3 == "4":
                    current_user.show_my_books()
                elif choice3 == "5":
                    break
        
        elif choice == "3":
            save_data(books, users)
            print("Данные сохранены. До свидания!")
            break
        
        elif choice == "4":
            print("Выход без сохранения. До свидания!")
            break

if __name__ == "__main__":
    main()