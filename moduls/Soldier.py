class Weapon:  # נשק
    total_weapons = 0
    def __init__(self, name, ammo):
        self.name = name
        self.ammo = ammo  # תחמושת
        Weapon.total_weapons += 1


class Soldier:  # חייל
    Id = 0
    def __init__(self, name, rank):
        self.name = name
        self.rank = rank
        self.weapons = []
        Soldier.Id += 1
        self.soldier_id = Soldier.Id

    def add_weapon(self, weapon: Weapon):
        self.weapons.append(weapon)

    def show_weapons(self):
        print(f"Soldier: {self.name}")
        for weapon in self.weapons:
            print(f"- Weapon: {weapon.name}, Ammo: {weapon.ammo}")

    def report(self):
        print(f"Soldier: {self.name}, Rank: {self.rank}, Total Weapons: {len(self.weapons)}")


