from abc import ABC, abstractmethod
from moduls.Soldier import Soldier
from moduls.unit import Unit


class Mission(ABC):
    def __init__(self, mission_name, target):
        self.mission_name = mission_name
        self.target = target
    @abstractmethod
    def briefing(self):
        pass


class Mission_Agent(Mission):
    def __init__(self, mission_name, target, type_agent:Soldier):
        super().__init__(mission_name, target)
        self.type_agent = type_agent

    def briefing(self):
        print(f"\n📋 Mission: {self.mission_name}, Target: {self.target}")
        print(f"Assigned Agent: {self.type_agent.name}, Rank: {self.type_agent.rank}")
        self.type_agent.report()

class Mission_unit(Mission):
    def __init__(self, mission_name, target, unit: Unit):
        super().__init__(mission_name, target)
        self.unit = unit

    def briefing(self):
        print(f"\n📋 Mission: {self.mission_name}, Target: {self.target}")
        print(f"Assigned Unit: {self.unit.unit_name}")
        self.unit.briefing()

class MissionManager:
    def __init__(self):
        self.missions = []
    def add_mission(self, mission: Mission):
        self.missions.append(mission)

    def remove_mission(self, mission: Mission):
        self.missions.remove(mission)

    def mission_briefings(self):
        for mission in self.missions:
            mission.briefing()

