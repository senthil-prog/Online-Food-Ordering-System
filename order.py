from food import FoodItem

class Menu:
    def __init__(self):
        self.food_items = [
            FoodItem(1, "Pizza", "Fast Food", 200),
            FoodItem(2, "Burger", "Fast Food", 120),
            FoodItem(3, "Dosa", "South Indian", 60),
            FoodItem(4, "Biryani", "Main Course", 180),
            FoodItem(5, "Sandwich", "Snacks", 90),
            FoodItem(6, "Ice Cream", "Dessert", 50)
        ]

    def display_menu(self):
        print("\n========== FOOD MENU ==========")
        for item in self.food_items:
            item.display()

    def get_food(self, food_id):
        for item in self.food_items:
            if item.food_id == food_id:
                return item

        return None
