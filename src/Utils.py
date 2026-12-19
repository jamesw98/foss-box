import time
import json
import Config

try:
    import uos as uos
except ImportError:
    import os as uos

# MicroPython doesn't have enums apparently, sad!
Ref = 0
SelfRef = 1
DumbBox = 2

"""
Timing related methods.
"""
def format_clock(s):
   return "{:d}:{:02d}".format(s // 60, s % 60)

# Pick the tick implementation once at import instead of try/except on every
# call (raising AttributeError every call is slow on CircuitPython, and these
# are called constantly while sampling the weapons).
if hasattr(time, "ticks_ms"):
    # MicroPython (handles wraparound)
    ticks_ms = time.ticks_ms
    ticks_diff = time.ticks_diff
    ticks_add = time.ticks_add
else:
    try:
        # CircuitPython: integer ms ticks. time.monotonic() is a float and loses
        # ms precision after the board has been up for a while.
        import adafruit_ticks
        ticks_ms = adafruit_ticks.ticks_ms
        ticks_diff = adafruit_ticks.ticks_diff
        ticks_add = adafruit_ticks.ticks_add
    except ImportError:
        def ticks_ms():
            return int(time.monotonic() * 1000)

        def ticks_diff(new, old):
            return new - old

        def ticks_add(t, delta):
            return t + delta

"""
JSON realted methods.
"""
def json_load_runtime_config():
    if "runtime_config.json" in uos.listdir():
        with open("runtime_config.json", "rb") as f:
            return json.loads(f.read().decode("utf-8").strip())
    return {}

def json_save_runtime_config(config):
    with open("runtime_config.json", "w") as f:
        json.dump(config, f)

def json_mode_check():
    config = json_load_runtime_config()
    return config.get("mode", Ref)

def json_update_prop(prop_name, prop_val):
    config = json_load_runtime_config()
    config[prop_name] = prop_val
    json_save_runtime_config(config)

def config_check():
    updated = False
    config = json_load_runtime_config()
    if "weapon_left" not in config or Config.RT_CONF_OVERWRITE:
        config["weapon_left"] = Config.WEAPON_LEFT_PIN
        updated = True
    if "weapon_right" not in config or Config.RT_CONF_OVERWRITE:
        config["weapon_right"] = Config.WEAPON_RIGHT_PIN
        updated = True
    if "bell_left" not in config or Config.RT_CONF_OVERWRITE:
        config["bell_left"] = Config.BELL_LEFT_PIN
        updated = True
    if "bell_right" not in config or Config.RT_CONF_OVERWRITE:
        config["bell_right"] = Config.BELL_RIGHT_PIN
        updated = True
    if "buzzer" not in config or Config.RT_CONF_OVERWRITE:
        config["buzzer"] = Config.BUZZER_PIN
        updated = True
    if "bt_id" not in config or Config.RT_CONF_OVERWRITE:
        config["bt_id"] = Config.BLUETOOTH_ID
        updated = True

    # The BT ID saved on the box wins over Config.py, so pushing a shared Config.py
    # to multiple boxes doesn't give them all the same ID.
    Config.BLUETOOTH_ID = config["bt_id"]

    if updated:
        json_save_runtime_config(config)

    return config