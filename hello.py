"""A short introduction card printed to the screen."""

from datetime import date

# --- Your details ---------------------------------------------------------
name = "RAM KARTHIK SUBRAMANIAN"
about = "I am a new programmer excited to learn how software is built."
learning_goals = [
    "How to write clean, readable Python code",
    "How version control with Git works",
    "To learn new things",
    "How to build webapplication"
]

# --- Dates ----------------------------------------------------------------
today = date.today()
deadline = date(2026, 12, 5)          # 5 December 2026
days_left = (deadline - today).days


# --- Draw the card --------------------------------------------------------
def line(char="-", width=60):
    return char * width


def card(title, rows):
    print(line("*"))
    print(title.center(60))
    print(line("*"))
    for label, value in rows:
        print(f"{label:<16}: {value}")
    print(line("*"))


card(
    "INTRODUCTION CARD",
    [
        ("Name", name),
        ("About me", about),
    ],
)

print("Three things I want to learn:")
for number, goal in enumerate(learning_goals, start=1):
    print(f"  {number}. {goal}")

print(line())
print(f"Today's date is     : {today.strftime('%d %B %Y')}")
print(f"Days until 5 Dec 2026: {days_left}")
print(line("*"))
