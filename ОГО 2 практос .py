from abc import ABC, abstractmethod
import pickle
import os

class Person(ABC):
    def __init__(self, name):
        self._name = name
    
    @abstractmethod
    def get_role(self):
        pass

class User(Person):
    def __init__(self, name):
        super().__init__(name)
        self._borrowed_books = []
    
    def get_role(self):
        return "User"

class Librarian(Person):
    def get_role(self):
        return "Librarian"

class Book:
    def __init__(self, title, author, status="available"):
        self._title = title
        self._author = author
        self._status = status 
    
    def get_info(self):
        return f"{self._title} | {self._author} | {self._status}"
    
    def is_available(self):
        return self._status == "available"
    
    def borrow(self):
        if self.is_available():
            self._status = "borrowed"
            return True
        return False
    
    def return_book(self):
        self._status = "available"

class Library:
    def __init__(self):
        self._books = []
        self._users = []
        self._data_file = "library_data.pkl"
    
    def load_data(self):
        try:
            if os.path.exists(self._data_file):
                with open(self._data_file, "rb") as f:
                    file_start = f.tell()
                    raw_preview = f.read(50) 
                    print(f"Сырые данные из файла (первые 50 байт): {raw_preview}")

                    f.seek(0)
                    data = pickle.load(f)
                    
                    self._books = data.get('books', [])
                    self._users = data.get('users', [])
                
                print("Данные успешно загружены!")
                
                if self._books:
                    print(f"   Загружено книг: {len(self._books)}")
                if self._users:
                    print(f"   Загружено пользователей: {len(self._users)}")
                    
                print(f"Адрес объекта Library в памяти: {id(self)}")
            else:
                print("Файл с данными не найден. Создана новая библиотека.")
        except Exception as e:
            print(f"Ошибка при загрузке данных: {e}")
            print("Создана новая библиотека.")
    
    def save_data(self):
        try:
            data = {
                'books': self._books,
                'users': self._users
            }

            with open(self._data_file, "wb") as f:
                pickle.dump(data, f)
            print("Данные успешно сохранены!")
            
            file_size = os.path.getsize(self._data_file)
            print(f"Размер файла: {file_size} байт")
            print(f"Сохранено объектов: Books: {len(self._books)}, Users: {len(self._users)}")
            
        except Exception as e:
            print(f"Ошибка при сохранении данных: {e}")
    
    def add_book(self, title, author):
        new_book = Book(title, author)
        self._books.append(new_book)
        print(f"Книга добавлена: {new_book.get_info()}")
        self.save_data()
    
    def remove_book(self, title):
        removed = False
        for book in self._books[:]:  
            if book._title == title:
                self._books.remove(book)
                removed = True
                print(f"Книга удалена: {title}")
        
        if removed:
            self.save_data()
        else:
            print(f"Книга '{title}' не найдена")
    
    def register_user(self, name):
        self._users.append(User(name))
        print(f"Пользователь зарегистрирован: {name}")
        self.save_data()
    
    def show_users(self):
        print("\nСписок пользователей:")
        if not self._users:
            print("   Пользователей нет.")
        for u in self._users:
            print(f"   • {u._name} (взято книг: {len(u._borrowed_books)})")
    
    def show_books(self):
        print("\nСписок всех книг:")
        if not self._books:
            print("   Книг нет.")
        for b in self._books:
            print(f"   • {b.get_info()}")
    
    def show_available_books(self):
        print("\nДоступные книги:")
        found = False
        for b in self._books:
            if b.is_available():
                print(f"   • {b.get_info()}")
                found = True
        if not found:
            print("   Нет доступных книг.")
    
    def borrow_book(self, user, title):
        for b in self._books:
            if b._title == title:
                if b.borrow():
                    user._borrowed_books.append(title)
                    print(f"Книга '{title}' выдана пользователю {user._name}")
                    self.save_data()
                else:
                    print(f"Книга '{title}' уже выдана!")
                return
        print(f"Книга '{title}' не найдена.")
    
    def return_book(self, user, title):
        for b in self._books:
            if b._title == title:
                b.return_book()
                if title in user._borrowed_books:
                    user._borrowed_books.remove(title)
                print(f"Книга '{title}' возвращена в библиотеку")
                self.save_data()
                return
        print(f"Книга '{title}' не найдена.")
    
    def show_user_books(self, user):
        print(f"\nКниги, взятые пользователем {user._name}:")
        if not user._borrowed_books:
            print("   Пользователь не взял ни одной книги.")
        for book in user._borrowed_books:
            print(f"   • {book}")

if __name__ == "__main__":
    print("БИБЛИОТЕЧНАЯ СИСТЕМА ")
    
    library = Library()
    library.load_data()

    print("ДЕМОНСТРАЦИЯ РАБОТЫ PICKLE:")

    library.save_data()

    print("\nПовторная загрузка для проверки:")
    library2 = Library()
    library2.load_data()

    print(f"\nАдрес первого объекта Library: {id(library)}")
    print(f"Адрес второго объекта Library: {id(library2)}")
    print(f"Это разные объекты? {library is not library2}")
    print("МЕНЮ ПРОГРАММЫ")

 
    while True:
        print("БИБЛИОТЕЧНАЯ СИСТЕМА")
        print("1 - Войти как библиотекарь")
        print("2 - Войти как пользователь")
        print("0 - Выход")
        
        role = input("Выберите роль: ")
        
        if role == "1":
            print("\n Меню библиотекаря ")
            print("1 - Добавить книгу")
            print("2 - Удалить книгу")
            print("3 - Зарегистрировать пользователя")
            print("4 - Показать всех пользователей")
            print("5 - Показать все книги")
            print("6 - Вернуться в главное меню")
            
            choice = input("Выбор: ")
            
            if choice == "1":
                t = input("Название книги: ")
                a = input("Автор книги: ")
                library.add_book(t, a)
            elif choice == "2":
                t = input("Название книги для удаления: ")
                library.remove_book(t)
            elif choice == "3":
                name = input("Имя пользователя: ")
                library.register_user(name)
            elif choice == "4":
                library.show_users()
            elif choice == "5":
                library.show_books()
            elif choice == "6":
                continue
            else:
                print("Неверный ввод!")
        
        elif role == "2":
            name = input("\nВведите ваше имя: ")
            current_user = None
            
            for u in library._users:
                if u._name == name:
                    current_user = u
                    break
            
            if not current_user:
                print("Пользователь не найден! Зарегистрируйтесь у библиотекаря.")
                continue
            
            print(f"\n Добро пожаловать, {name}! ")
            print("1 - Посмотреть доступные книги")
            print("2 - Взять книгу")
            print("3 - Вернуть книгу")
            print("4 - Посмотреть мои книги")
            print("5 - Вернуться в главное меню")
            
            choice = input("Выбор: ")
            
            if choice == "1":
                library.show_available_books()
            elif choice == "2":
                t = input("Какую книгу взять: ")
                library.borrow_book(current_user, t)
            elif choice == "3":
                t = input("Какую книгу вернуть: ")
                library.return_book(current_user, t)
            elif choice == "4":
                library.show_user_books(current_user)
            elif choice == "5":
                continue
            else:
                print("Неверный ввод!")
        
        elif role == "0":
            library.save_data()
            print("Данные сохранены. До свидания!")
            break
        
        else:
            print("Неверный ввод!")

        input("\nНажмите Enter для продолжения...")