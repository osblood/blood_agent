#!/usr/bin/env python3
"""Opens the screens of blood_agent with the real service, in a window that is not on the display.
run.sh calls it when hnav is installed, at three moments: while a question waits, when a coder made a change, and when
an employee follows a person. Needs `hnav` and ../blood_lib. Pictures: target/screen_*.png
    screen_test.py FOLDER_OF_THE_REPO question | change | shadow"""
import os, re, sys, time
from pathlib import Path

HERE = Path(sys.argv[1] if len(sys.argv) > 1 else ".").resolve()
PART = sys.argv[2] if len(sys.argv) > 2 else "question"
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
            sys.exit(f"{what} is not in\n" + "\n".join(l for l in told.splitlines() if " group " not in l))
        def gone(what):
            for _ in range(50):
                if not re.search(what, ui("ui_elements")): return
                time.sleep(0.2)
            sys.exit(f"{what} is still there")
        def down(what):  # turns the wheel until it is in view, and not only in the page
            for _ in range(20):
                m = re.search(what + r'.* at -?\d+,(-?\d+)', ui("ui_elements"), re.M)
                if m and 40 < int(m[1]) < 760: return
                ui("ui_scroll", dy=300)
                time.sleep(0.3)
            sys.exit(f"{what} does not come into view")
        def press(button): ui("ui_click", on=wait(rf'^(\w+)\s+button "{button}"(?! \[disabled)')[1])
        def write(field, text):
            ui("ui_click", on=wait(rf'^(\w+)\s+text field "{field}[^"]*"')[1])
            ui("ui_type", text=text)
        def picture(n): (HERE / f"target/screen_{n}.png").write_bytes(ui.picture("ui_screenshot"))

        def question():
            wait(r"The bridge is open")
            wait(r'button "Yes, do exactly this"')
            picture("you")
            press("Change"); wait(r'button "Yes, with my changes"'); press("Do not change it"); wait(r'button "Yes, do exactly this"')
            # From the question to all that led to it, with what the gate said.
            press("How it came to this"); wait("It waits for a yes"); wait("Save it as"); wait(r'text "model"')
            picture("task")
            press("Work"); wait(r'button "Open"'); wait("Save it as"); picture("work")
            press("Staff"); wait("test_Wim"); picture("staff")
            # Two employees at least: whoever is first, it has a name, skills and rights.
            press("Open"); wait("What it may call"); wait("observe|propose"); picture("employee"); down("What it remembers"); picture("employee_below")
            press("Log"); wait("hire: test_Wim"); picture("log")
            press("Talk"); press("With whom"); ui("ui_click", on=wait(r'^(\w+)\s+\w+ "test_Wim"')[1])
            write("What do my documents", f"Write a document with the one sentence: The tunnel is open. Save it as {os.path.expanduser('~/hero/var/blood_agent/test_talk.docx')}")
            # It asks in the conversation itself, and goes on after the answer.
            press("Send"); wait(r'text "You"'); wait("The tunnel is open.*\\n(.*\\n)*.*Yes, do exactly this", 60); picture("asks"); press("No"); wait(r'text "(Answer|Note)"', 60)
            press("New conversation"); press("test_Wim"); ui("ui_click", on=wait(r'^(\w+)\s+\w+ "test_Mira"')[1])
            write("What do my documents", "What does your own file say that a Hero is? One sentence.")
            # Another conversation in the meantime shows nothing of this one, and after coming back it goes on.
            press("Send"); wait(r'text "It works on it"'); press("Write a document[^\"]*"); gone('text "It works on it"'); press("What does your[^\"]*")
            wait(r'text "Answer".*\n(.*\n)*?.*text "[^"]*Hero', 60); gone('text "It works on it"'); wait(r'button "Delete"'); picture("talk")
            # Another model for this conversation, and what answers now is on the screen.
            press("Model, now \\w+"); ui("ui_click", on=wait(r'^(\w+)\s+\w+ "haiku"')[1]); press("Use this model"); wait("Model, now haiku"); picture("model")
            press("How it came to this"); wait(r'text "Asked"')
        def change():
            press("Changes"); press("Open"); wait("Proof: all good on this commit"); wait("sum_test.sh"); picture("change"); down(r"\$1 \+ \$2|\$\(\(")
            picture("change_below")
        def shadow():
            press("Shadowing"); press("Open"); wait("Same or better"); wait(r'text "test_Post"'); down("You did"); down("It would have done"); picture("shadow")

        ui("ui_start", window=NAME, command=[os.path.expanduser("~/hero/bin/hnav"), "--app", os.environ.get("HAPP", str(HERE / "services/blood_agent/happs2/agent")), "--debug", NAME])
        try: {"question": question, "change": change, "shadow": shadow}[PART]()
        finally: ui("ui_stop", window=NAME)


main()
