"""
GPIO Pin Config
Update these to match whatever GPIO pins you're using
"""
WEAPON_LEFT_PIN = 21
WEAPON_RIGHT_PIN = 19
BELL_LEFT_PIN = 27
BELL_RIGHT_PIN = 26
BUZZER_PIN = 17

"""
Bluetooth Config
"""
# Bluetooth box ID. The box will appear as "FossBox_<id>" in the PWA Bluetooth menu. This can *technically* be anything
# but, it will appear on the box in the bottom right corner until a BT connection is made, so don't make it too long.
# This is only used the first time the box boots; after that the ID saved in runtime_config.json on the box is used.
# Set RT_CONF_OVERWRITE to True to replace the saved ID with this one.
BLUETOOTH_ID = "237"
# Should BT be enabled? I would not recommend disabling this.
BLUETOOTH_ENABLED = True
# Should we log debug messages?
BLUETOOTH_DEBUG = False
# Should we display the ID of the box on the box until a ref connects? Useful if you have multiple in the same room.
BT_ID_ENABLED = True

"""
Bout related config
"""
# How many periods should there be?
MAX_PERIODS = 1
# How long should the buzzer sound to signal the end of a period?
PERIOD_OVER_BUZZER_SECONDS = 1
# What message should be displayed at the end of the bout?
END_OF_BOUT_MSG = "End of bout!"
# How long should we wait at the end of a bout before starting the next one?
END_OF_BOUT_DELAY_SECONDS = 10
# Should we play a confetti animation at the end of a self-reffed bout?
CONFETTI_ENABLED = True
# Base number of confetti particles to animate.
CONFETTI_BASE_COUNT = 12
# Multiplier applied to CONFETTI_BASE_COUNT to get the final particle count. Turn up for a denser
# celebration, down for a sparser one.
CONFETTI_MULTIPLIER = 1
# How long should the period break be in seconds?
PERIOD_BREAK = 60
# Clock start time, in seconds.
CLOCK_SECONDS = 180

"""
Self reffing config
"""
# How long the fencers have to deny a touch in self reffing mode.
SELF_DENY_DELAY = 3000
# How tall should the self deny timer countdown bar be in pixels?
SELF_DENY_COUNTDOWN_HEIGHT = 1
# How long a fencer must hold their weapon down after self-denying before the bout pauses, in ms.
SELF_DENY_HOLD_PAUSE_DELAY = 1000
# How tall should the self deny hold pause count up bar be in pixels?
SELF_DENY_HOLD_PAUSE_HEIGHT = 1
# What color should the self deny hold pause count up bar be?
SELF_DENY_HOLD_PAUSE_COLOR = (0, 255, 0)
# How should we indicate that a fencer is ready in self reffing mode?
SELF_REF_READY = 'ready'
# What should the fencers fence to during self reffing?
SELF_REF_SCORE_MAX = 5
# Presets to cycle through on the splash screen, as (max_score, max_periods) pairs.
SELF_REF_PRESETS = [(5, 1), (10, 2), (15, 3)]
# Should the passivity countdown timer be shown during self reffing bouts?
PASSIVITY_TIMER_ENABLED = True
# How long a fencer has before a passivity warning is shown, in seconds. Mirrors epee's 1-minute
# passivity rule, but for now only shows a "P-Card" warning -- no penalty is applied yet.
PASSIVITY_TIMER_SECONDS = 60
# What text should be shown during the passivity warning window?
PASSIVITY_CARD_TEXT = "P-Card"
# The minimum number of "flashes" for priority
PRIORITY_LOWER_BOUND = 5
# The maximum number of "flashes" for priority
PRIORITY_UPPER_BOUND = 15
# How long should the priority period be?
PRIORITY_SECONDS = 60

"""
General config
"""
# How long the lights stay illuminated after a touch.
ILLUM_TIME = 2
# Double lockout time, default is 1/25 of a second/40ms. Don't mess with this unless you're trying some wacky fencing.
DOUBLE_LOCKOUT = 40
# How long (ms) a tip must be continuously depressed to count as a touch. Filters contact bounce/noise.
TOUCH_MIN_CONTACT_MS = 3
# A press that starts within this many ms after the opponent's guard was grounded is treated as
# a guard hit (covers the guard contact coming just before the tip closes).
GROUND_PRE_WINDOW_MS = 10
# Once a press is voided by a guard hit, the tip must be released for this long (ms) before it
# can score again, so the tip staying down after sliding off the guard doesn't count.
GROUND_REARM_MS = 10
# If the pins haven't been sampled for this long (ms), a held tip has to prove its contact time again.
TOUCH_STALE_MS = 50
# Side padding for the score, in pixels.
SIDE_PADDING = 5
# Top padding for the score, in pixels.
TOP_PADDING = 3
# Should the clock be enabled?
CLOCK_ENABLED = True
# Should the scores be enabled?
SCORE_ENABLED = True
# Should we display the bootup splash screen?
SPLASH_ENABLED = True
# How long should we display the splash screen in seconds?
SPLASH_DURATION = 3
# How tall should the splash screen countdown bar be in pixels?
SPLASH_COUNTDOWN_HEIGHT = 1
# Minimum delay in ms between preset cycles on the splash screen, to debounce a held touch.
SPLASH_CYCLE_DELAY = 400
# Danger! Should we overwrite the runtime config (GPIO pins and BT ID) with the values in this file?
RT_CONF_OVERWRITE = False

"""
Color Config
"""
BLACK = (0, 0, 0)
LEFT_COLOR = (255, 0, 0)
RIGHT_COLOR = (0, 255, 0)
SCORE_COLOR = (255, 255, 255)
TIMER_COLOR = (255, 255, 255)
GROUND_COLOR = (255, 100, 0)
BT_CONNECTED_COLOR = (0, 80, 255)
UNLIT_PIP_COLOR = (80, 80, 80)
LIT_PIP_COLOR = (255, 100, 0)
# Colors confetti particles are randomly drawn from. Reuses colors already in
# use elsewhere so it doesn't grow the display's color palette.
CONFETTI_COLORS = [LEFT_COLOR, RIGHT_COLOR, GROUND_COLOR, BT_CONNECTED_COLOR]

"""
:)
"""
EASTER_EGG_QUOTES = [
    "Fire!\nWalk with me!",
    "Damn fine\ncup of\ncoffee!",
    "There was a\nfish, in the\npercolator!",
    "The owls are\nnot what\nthey seem.",
    "I told them\nto fix their\nhearts or\ndie.",
    "It is\nhappening\nagain.",
    "That gum you\nlike is\ncoming back\nin style.",
    "When you see\nme again,\nit won't be\nme.",
    "Harry, you're\nall right.",
    "My log saw\nsomething\nthat night.",
    "Harry, is\nthat bag\nsmiling?"
]

VERSION = "v1.1.12"
