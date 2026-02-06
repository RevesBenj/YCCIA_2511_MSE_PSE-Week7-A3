
from core import Keeper
from botfactory import Maker
from tracker import Screen, Record

manager = Keeper()
#  Singleton usage here:
# - even if later you do Keeper() again somewhere, you still get same manager.

screen = Screen()
record = Record()
#  Observer-style objects:
# - they are "listeners" for messages, different output behavior.

unit1 = Maker.produce("helper", "AlphaBot")
unit2 = Maker.produce("friend", "BetaBot")
# Factory usage here:
# - main no need to know Helper/Friend class directly.
# - just request by type string.

manager.add_unit(unit1)
manager.add_unit(unit2)

for unit in manager.units:
    unit.action()
    #  Polymorphism:
    # - same call unit.action()
    # - but actual result depends on real class (Helper vs Friend)

    screen.notice(f"{unit.id} completed an action")
    record.notice(f"{unit.id} completed an action")
    #  Observer-style notification:
    # - same message sent to 2 watchers
    # - downside: still manual calls (not auto subscribe list)
