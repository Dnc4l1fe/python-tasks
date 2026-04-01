class Dog:
    def __init__(self, name=None, breed=None, age=None):
        self.name = name
        self.breed = breed
        self.age = age

    def __str__(self):
        return f"Dog(name={self.name}, breed={self.breed}, age={self.age})"

    def __repr__(self):
        return self.__str__()


if __name__ == "__main__":
    # Создание объекта со всеми атрибутами
    dog1 = Dog(name="Коржик", breed="Корги", age=3)
    print(dog1)

    # Создание объекта с частичными атрибутами
    dog2 = Dog(name="Лаки", breed="Такса")
    print(dog2)

    # Создание объекта без атрибутов
    dog3 = Dog()
    print(dog3)

    # Изменение значений атрибутов
    dog3.name = "Рекс"
    dog3.breed = "Овчарка"
    dog3.age = 5
    print(dog3)

    # Просмотр значений атрибутов
    print(f"Кличка: {dog3.name}")
    print(f"Порода: {dog3.breed}")
    print(f"Возраст: {dog3.age}")
