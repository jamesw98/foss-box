import Config
import Utils

"""
Tracks one fencer's weapon across loop iterations so a touch that hits the
opponent's bell guard can't score just because the tip stays depressed a few
ms longer than the guard contact lasts.

Rules for a scoring touch:
  - The tip must be continuously depressed for TOUCH_MIN_CONTACT_MS.
  - If the opponent's guard is seen grounded at any point during the press
    (or within GROUND_PRE_WINDOW_MS before it started), the whole press is
    void, and stays void until the tip has been released for GROUND_REARM_MS.
"""
class TouchTracker:
    def __init__(self, weapon, opp_bell):
        self.weapon = weapon
        self.opp_bell = opp_bell
        self.down_since = None
        self.up_since = None
        self.void = False
        self.last_ground = None
        self.last_sample = None

    def sample(self, now):
        # Read the bell on both sides of the weapon read, so a guard contact
        # that ends between the two pin reads is still seen.
        grounded = self.opp_bell()
        down = self.weapon()
        grounded = self.opp_bell() or grounded

        # If we haven't been sampled for a while (display redraw, ILLUM_TIME,
        # self-deny window, ...) we don't know what happened in between, so
        # make the current press prove its contact time again.
        if self.last_sample is not None and Utils.ticks_diff(now, self.last_sample) > Config.TOUCH_STALE_MS:
            self.down_since = now if down else None
            self.up_since = None if down else now
        self.last_sample = now

        if grounded:
            self.last_ground = now

        if down:
            self.up_since = None
            if self.down_since is None:
                self.down_since = now
                if self.last_ground is not None and Utils.ticks_diff(now, self.last_ground) <= Config.GROUND_PRE_WINDOW_MS:
                    self.void = True
            if grounded:
                self.void = True
        else:
            # Contact has to be continuous, so any release restarts the contact timer.
            self.down_since = None
            if self.up_since is None:
                self.up_since = now
            if self.void and Utils.ticks_diff(now, self.up_since) >= Config.GROUND_REARM_MS:
                self.void = False

        return grounded

    """
    True if the current press counts as a touch.
    """
    def valid(self, now):
        return (self.down_since is not None
                and not self.void
                and Utils.ticks_diff(now, self.down_since) >= Config.TOUCH_MIN_CONTACT_MS)
