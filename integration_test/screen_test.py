#!/usr/bin/env python3
"""Opens the screen of blood_agent with the real service, in a window that is not on the display, while a question waits.
run.sh calls it when hnav is installed. Needs `hnav` and ../blood_lib. Pictures: target/screen_*.png"""
import os, re, sys, time
from pathlib import Path

HERE = Path(sys.argv[1] if len(sys.argv) > 1 else ".").resolve()
sys.path.insert(0, str(HERE.parent / "blood_lib/testing"))
from blood_ui import Ui

NAME = "test_blood_agent"


def main():
    with Ui() as ui:
        def wait(what, seconds=15):
            end = time.time() + seconds
            while time.time() < end:
                told = ui("ui_elements")
                m = re.search(what, told, re.M)
                if m: return m
                time.sleep(0.2)
            sys.exit(f"{what} is not in\n{told}")
        def picture(n): (HERE / f"target/screen_{n}.png").write_bytes(ui.picture("ui_screenshot"))
        ui("ui_start", window=NAME, command=[os.path.expanduser("~/hero/bin/hnav"), "--app", str(HERE / "services/blood_agent/happs2/agent"), "--debug", NAME])
        try:
            wait(r"The bridge is open")
            wait(r'button "Yes, do exactly this"')
            picture("you")
            for page, what in [("Staff", "test_Wim"), ("Work", "Save it as"), ("Log", "hire: test_Wim")]:
                ui("ui_click", on=wait(rf'^(\w+)\s+button "{page}"')[1])
                wait(what)
                picture(page.lower())
        finally: ui("ui_stop", window=NAME)


main()
