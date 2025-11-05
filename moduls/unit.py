from moduls.Soldier import Soldier
from moduls.StrikeOption import StrikeOption
from abc import ABC, abstractmethod

class Unit:  # יחידה
    def __init__(self, unit_name):
        self.unit_name = unit_name
        self.commander = None
        self.soldiers = []
        self.strike_options = []  # ←  רשימת אפשרויות תקיפה

    def add_soldier(self, soldier: Soldier):
        self.soldiers.append(soldier)

    def set_commander(self, commander: Soldier):
        self.commander = commander

    def add_strike_option(self, strike_option: StrikeOption):
        self.strike_options.append(strike_option)

    @abstractmethod
    def attack():
        pass

    def briefing(self):
        print(f"\n📋 Unit: {self.unit_name}")
        print("Commander:", self.commander.name if self.commander else "None")
        for soldier in self.soldiers:
            soldier.report()
        print("Strike Options:", [opt.option_name for opt in self.strike_options])

    def execute_strikes(self):
        print(f"\n🔥 Unit {self.unit_name} executing strike options:")
        for option in self.strike_options:
            option.strike()


class Infantry(Unit):
    def attack(self):
        print("Infantry unit attacking with small arms fire!")

class Tank(Unit,StrikeOption):
    def attack(self):
        print("Tank unit attacking with heavy artillery!")
    def strike(self):
        print("💥 Tank strike using heavy shells!")

class Sniper(Unit):
    def attack(self):
        print("Sniper unit attacking with precision shots!")


    