class Dish:
  def __init__(self, name, price, ingredients):
    self.price = price
    self.name = name
    self.ingredients = ingredients

  def get_info(self):
    output = (
      f"Блюдо: {self.name}\n"
      f"Цена: {self.price}\n"
      f"Ингредиенты: {self.ingredients}\n"
    )
    return output

  def __str__(self):
    return f"Блюдо: {self.name}, Цена: {self.price}\n"   # строковый вид объекта

class Dessert(Dish):
  def __init__(self, name, price, ingredients, sugar):
    super().__init__(name, price, ingredients)
    self.sugar = sugar

  def get_info(self):
    base_info = super().get_info()
    return base_info + f"Количество сахара: {self.sugar}\n"

class MainCourse(Dish):
  def __init__(self, name, price, ingredients, type):
    super().__init__(name, price, ingredients)
    self.type = type

  def get_info(self):
     base_info = super().get_info()
     return base_info + f"Вид блюда: {self.type}\n"

class Appetizer(Dish):
  def __init__(self, name, price, ingredients, temperature):
    super().__init__(name, price, ingredients)
    self.temperature = temperature

  def get_info(self):
    base_info = super().get_info()
    return base_info + f"Вид закуски: {self.temperature}\n"





