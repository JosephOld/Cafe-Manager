class Order:
  def __init__(self, order_list=[]):
    self.order_list = order_list

  def add_dish(self, dish):
    self.order_list.append(dish)

  def remove_dish(self, dish):
    self.order_list.remove(dish)

  def claculate_total(self):
    sum = 0
    for i in self.order_list:
      sum += i.price
    return sum

  def list_dishes(self):
    print(*self.order_list, sep="\n")  # распаковка списка