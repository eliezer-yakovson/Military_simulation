class StrikeOption:  # אפשרות תקיפה
    def __init__(self, option_name, ammo):
        self.option_name = option_name
        self.ammo = ammo  # תחמושת

    def strike(self):
        print(f"Executing strike option: {self.option_name} with ammo: {self.ammo}")





class Drone(StrikeOption):
    def strike(self):
        print("🛩️ Drone strike using precision missiles!")

