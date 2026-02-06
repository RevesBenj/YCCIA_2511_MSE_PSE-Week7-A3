#Observer-style is in Watcher/Screen/Record.notice()

class Watcher:
    def notice(self, msg):
        pass
        # Observer pattern (light / simplified):
        # - Watcher is like "listener" interface (must have notice()).
        #
        # Advantage:
        # - you can add more watcher later (EmailWatcher, FileLogger, etc)
        # - main just call notice(msg), watcher decide how to show/store.
        #
        # Disadvantage:
        # - in THIS code, there is no real "Subject" that auto-notify list.
        #   (main manually calls screen.notice and record.notice)
        # - so pattern benefit is partial only, not full observer automation.

class Screen(Watcher):
    def notice(self, msg):
        print(f"[Screen] {msg}")  # show message to user screen

class Record(Watcher):
    def notice(self, msg):
        print(f"[Record] {msg}")  # pretend to record/log (but only print now)
