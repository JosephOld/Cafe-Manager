from menu import Dish, Dessert, MainCourse, Appetizer
from order import Order


Cheesecake = Dessert("Oreo", 100, "cheese, milk", 20)
Pizza = MainCourse("Margaritta", 300, "chesse and tomatoes", "fastfood")

print(Pizza.get_info())
print(Cheesecake.get_info())

list_order = Order()

list_order.add_dish(Pizza)
list_order.add_dish(Cheesecake)

print("Цена заказа: ", list_order.claculate_total())

list_order.remove_dish(Pizza)

list_order.list_dishes()