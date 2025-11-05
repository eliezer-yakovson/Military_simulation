from moduls.unit import Unit
from moduls.Soldier import Soldier, Weapon
from moduls.StrikeOption import Tank, Drone


if __name__ == "__main__":
    # יצירת יחידה
    special_unit = Unit("Special Forces")

    # יצירת חיילים
    s1 = Soldier("John", "Sergeant")
    s2 = Soldier("Eli", "Corporal")

    # הוספת נשקים
    s1.add_weapon(Weapon("M16", 120))
    s2.add_weapon(Weapon("Uzi", 90))

    # הוספת חיילים ליחידה
    special_unit.add_soldier(s1)
    special_unit.add_soldier(s2)

    # הוספת אפשרויות תקיפה
    special_unit.add_strike_option(Tank("Heavy Tank", 10))
    special_unit.add_strike_option(Drone("Recon Drone", 4))

    # תדריך יחידה
    special_unit.briefing()

    # ביצוע תקיפות בלולאה
    special_unit.execute_strikes()


