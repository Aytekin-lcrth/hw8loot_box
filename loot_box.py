import random
def open_box():
    gold = random.randint(20, 100)
    item = random.choice(["Potion", "Scroll", "Gem", "Ak-47", "Golden Desert Eagle"])
    return gold, item
if __name__ == "__main__":
    print("Test:", open_box())