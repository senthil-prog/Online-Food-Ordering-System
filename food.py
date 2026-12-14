class FoodItem:
    def __init__(self, food_id, name, category, price):
        self.food_id = food_id
        self.name = name
        self.category = category
        self.price = price

    def display(self):
        print(
            f"{self.food_id}. {self.name} | "
            f"{self.category} | Rs.{self.price}"
        )