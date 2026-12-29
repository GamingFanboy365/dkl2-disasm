"""The recorded input of the title screen demo.

demo.json  steps with start frame, length and buttons
demo.txt   the same as a table

The recording is a list of (buttons, frames) pairs at 04:7F54, played by 00:38b3.
"""
from .common import save_json

DESCRIPTION = "demo input as timed button lists"

START, END = 0x7F54, 0x7F98         # bank $04. The list has no end mark; what follows is not input.
LEVEL = 0x16                        # set by 05:6185, Rickety Race
BUTTONS = ("A", "B", "Select", "Start", "Right", "Left", "Up", "Down")  # bit 0 first


def extract(rom, out):
    data = rom.bytes(0x04, START, END - START)
    steps, frame = [], 0
    for i in range(0, len(data), 2):
        held = [name for bit, name in enumerate(BUTTONS) if data[i] >> bit & 1]
        steps.append({"address": f"04:{START + i:04x}", "frame": frame, "frames": data[i + 1], "buttons": held})
        frame += data[i + 1]
    save_json({"level": LEVEL, "total_frames": frame, "steps": steps}, out / "demo.json")
    lines = ["frame  length  buttons"]
    lines += [f"{s['frame']:5}  {s['frames']:6}  {' + '.join(s['buttons']) or '-'}" for s in steps]
    (out / "demo.txt").write_text("\n".join(lines) + "\n", encoding="utf-8")
    return 2
