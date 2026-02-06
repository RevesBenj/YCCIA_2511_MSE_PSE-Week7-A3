#Singleton is in KeeperMeta.__call__()

class KeeperMeta(type):
    _holders = {}

    def __call__(cls, *args, **kwargs):
        # Singleton pattern :
        # - this part make sure only ONE instance of Keeper exists.
        # - first time call Keeper() it create, next time it reuse same one.
        #
        #  Advantage:
        # - all bots saved in one shared manager only.
        # - no double manager, no confusion where data is.
        # - everyone look at same data, same truth.
        #
        # Disadvantage:
        # - data stay alive all the time, hard to reset when testing.
        # - code looks like normal object, but actually reuse old one (can confuse).
        # - if Keeper do too many jobs, it become too powerful and messy.
        if cls not in cls._holders:
            instance = super().__call__(*args, **kwargs)
            cls._holders[cls] = instance
        return cls._holders[cls]

class Keeper(metaclass=KeeperMeta):
    def __init__(self):
        self.units = []  # list of bot units (Helper, Friend, etc)

    def add_unit(self, unit):
        self.units.append(unit)
        # simple manager behavior
