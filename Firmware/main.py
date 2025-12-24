import board

from kmk.kmk_keyboard import KMKKeyboard
from kmk.scanners.keypad import KeysScanner
from kmk.keys import KC
from kmk.modules.macros import Press, Release, Tap, Macros

keyboard = KMKKeyboard()

macros = Macros()
keyboard.modules.append(macros)

# GPIO1–GPIO4
PINS = [
    board.GP1,
    board.GP2,
    board.GP3,
    board.GP4,
]

keyboard.matrix = KeysScanner(
    pins=PINS,
    value_when_pressed=False,  # correct for pull-ups
)

macros.macros = [
    # Macro 0: "Hello world"
    [
        Tap(KC.H), Tap(KC.E), Tap(KC.L), Tap(KC.L), Tap(KC.O),
        Tap(KC.SPACE),
        Tap(KC.W), Tap(KC.O), Tap(KC.R), Tap(KC.L), Tap(KC.D),
    ],

    # Macro 1: Cmd + S (macOS)
    [
        Press(KC.LCMD),
        Tap(KC.S),
        Release(KC.LCMD),
    ],
]

keyboard.keymap = [
    [
        KC.A,         # GPIO1
        KC.DELETE,    # GPIO2
        KC.MACRO(0),  # GPIO3
        KC.MACRO(1),  # GPIO4
    ]
]

if __name__ == '__main__':
    keyboard.go()
