from moduls.Soldier import Soldier

class Agent:
    def __init__(self, codename ,clearance_level):
        self.codename = codename
        self.clearance_level = clearance_level
        self.Soldier = None

    def assign_soldier(self, soldier: Soldier):
        self.Soldier = soldier
