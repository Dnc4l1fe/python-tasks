orders = [
    (101, "Python для начинающих"),
    (101, "Алгоритмы и структуры данных"),
    (102, "Чистый код"),
    (101, "Python для начинающих"),
    (103, "Искусство программирования"),
    (102, "Python для начинающих"),
    (103, "Чистый код"),
    (101, "Грокаем алгоритмы"),
    (102, "Грокаем алгоритмы"),
    (103, "Алгоритмы и структуры данных"),
    (102, "Чистый код"),
    (104, "Python для начинающих")
]

# Создаём словарь user_books.
user_books = {}
for user_id, book in orders:
    if user_id not in user_books:
        user_books[user_id] = set()
    user_books[user_id].add(book)

print("Словарь user_books:")
for user_id, books in user_books.items():
    print(f"{user_id}: {books}")

# Находим пользователя, который купил больше всего уникальных книг.
max_books_count = 0
user_with_most_books = None

for user_id, books in user_books.items():
    books_count = len(books)
    if books_count > max_books_count:
        max_books_count = books_count
        user_with_most_books = user_id

print(f"Пользователь с наибольшим числом уникальных книг: user_id = {user_with_most_books}")
print(f"Количество уникальных книг: {max_books_count}")
