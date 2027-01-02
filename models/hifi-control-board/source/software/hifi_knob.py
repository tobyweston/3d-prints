#!/usr/bin/env python3
"""Volume knob for the hifi control board. NOT YET TESTED on the real Pi.

Turn: volume up or down. Press: mute or unmute.
Hold for 3 seconds: shut the Pi down.
Uses the amplifier's own hardware volume, so it works with any music player
that leaves the volume to the sound card.
"""
import subprocess
from signal import pause

KNOB_LEFT, KNOB_RIGHT, KNOB_PRESS = 23, 24, 25   # GPIO numbers, not pin numbers
CARD, MIXER, STEP = "IQaudIODAC", "Digital", "2%"
HOLD_SECONDS = 3
SWAP = False   # set to True if turning right makes it quieter


def amixer(change):
    # Fails harmlessly while the ON button is pressed, because the button
    # also holds down the clock line that carries volume changes.
    subprocess.run(["amixer", "-q", "-M", "-c", CARD, "sset", MIXER, change],
                   check=False, timeout=5)


def turn(louder):
    amixer(STEP + ("+" if louder != SWAP else "-"))


class Press:
    """Tells a short press (mute) from a long one (shut down)."""
    held = False

    def down(self):
        self.held = False

    def hold(self):
        self.held = True
        subprocess.run(["systemctl", "poweroff"], check=False)

    def up(self):
        if not self.held:
            amixer("toggle")


def main():
    from gpiozero import Button, RotaryEncoder
    knob = RotaryEncoder(KNOB_LEFT, KNOB_RIGHT, max_steps=0)
    press = Button(KNOB_PRESS, pull_up=True, bounce_time=0.05,
                   hold_time=HOLD_SECONDS)
    action = Press()
    knob.when_rotated_clockwise = lambda: turn(True)
    knob.when_rotated_counter_clockwise = lambda: turn(False)
    press.when_pressed = action.down
    press.when_held = action.hold
    press.when_released = action.up
    pause()


if __name__ == "__main__":
    main()
