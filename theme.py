"""The colors: three greys for plain words and one color for each job. tests/test_visible.py checks that they can be told
apart, also by people with a color weakness. Change one here and the whole screen follows."""

SCALE = {
    # grounds: the page, what was opened, your message and the chosen row; and the changed lines of a file
    "base": "272822", "opened": "3e3d32", "band": "49483e", "add_bg": "31381d", "remove_bg": "421d2d",
    # plain words: text, what is beside it, a hint
    "text": "f8f8f2", "soft": "d0d0c6", "hint": "75715e",
    # one color for each job
    "error": "f92672",    # it failed, it was removed
    "keyword": "f92672",  # words of the language
    "string": "e6db74",   # text in quotes, and what worked
    "add": "a6e22e",      # what was added
    "warn": "fd971f",     # running, waiting, a warning
    "shine": "ffffff",    # the light that moves over the word running
    "number": "ae81ff",   # numbers, counts and sizes
    "builtin": "fd971f",  # what is built in, the programs of the shell
    "tool": "a6e22e",     # the name of a tool or a function
    "input": "66d9ef",    # parameters, paths, names of files, code in a sentence
    "side": "75715e",     # remarks: comments, thoughts, time
    # lines, and the light that runs along the text box
    "border": "49483e", "glow4": "5e5d53", "glow3": "75715e", "glow2": "a59f85", "glow1": "d0d0c6",
}


# the 256 colors have no nearest one that stays readable or apart for these, so their number was picked by hand
TUNED = {"f92672": 197, "e6db74": 186, "a6e22e": 148, "fd971f": 208, "ae81ff": 141, "66d9ef": 81, "75715e": 242}

# the colors 16 to 255: the cube, then the greys
STEPS = (0, 95, 135, 175, 215, 255)
FIXED = [(r, g, b) for r in STEPS for g in STEPS for b in STEPS] + [(8 + 10 * i,) * 3 for i in range(24)]


def color(value):
    """Hex rrggbb -> ((red, green, blue), index in the 256 colors). A number written after the hex, as in older themes, is not read."""
    code = value.split()[0].lower()
    rgb = tuple(bytes.fromhex(code))
    near = min(range(240), key=lambda i: sum(w * (a - b) ** 2 for w, a, b in zip((3, 6, 1), rgb, FIXED[i])))
    return rgb, TUNED.get(code, 16 + near)


TABLE = {name: color(value) for name, value in SCALE.items()}


def theme():
    """name -> ((red, green, blue), index in the 256 colors)."""
    return TABLE
