#Factory is in Maker.produce()
from abc import ABC, abstractmethod

class Unit(ABC):
    def __init__(self, id):
        self.id = id

    @abstractmethod
    def action(self):
        pass
        # (Extra pattern) Polymorphism / "Strategy-like" idea:
        # - we define "action()" as rule/contract only, not the real work.
        # - real behavior come from child class (Helper/Friend).
        #
        # Advantage:
        # - main code can call unit.action() without caring what type it is.
        # - easy add new bot type later (like Guard, Cleaner, etc).
        #
        # Disadvantage:
        # - more classes to understand (some people feel "too many files").
        # - for very small app, can feel overkill.

class Helper(Unit):
    def action(self):
        print(f"{self.id} is assisting humans")
        # action() is different behavior here

class Friend(Unit):
    def action(self):
        print(f"{self.id} is keeping company")
        # action() is different behavior here

class Maker:
    @staticmethod
    def produce(unit_type, id):
        # Factory pattern (simple factory / factory method style):
        # - instead of main doing: Helper(id) or Friend(id) everywhere,
        #   main just say "Maker.produce(type, id)".
        #
        # Advantage:
        # - object creation in 1 place only (clean + consistent).
        # - main code become simple, less "if else" scattered.
        #
        # Disadvantage:
        # - if you add many bot types, this if/elif becomes long.
        # - you must modify Maker when new type added (not 100% open-closed).
        if unit_type == "helper":
            return Helper(id)
        elif unit_type == "friend":
            return Friend(id)
        else:
            raise ValueError("Unknown type")
            # good: fail fast if user input wrong
