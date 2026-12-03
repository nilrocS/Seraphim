# Seraphim

A lightweight widget launcher like PowerToys and floating widget suite built with **CustomTkinter** (`customtkinter`) in Python. It opens with a quick-search bar at the top of the screen and lets you launch a quick notes widget, a clock/timer widget, and a live theme settings panel.

## Features

- **Animated Top Search Bar (`root`):** Expands smoothly on launch, stays topmost, and dispatches utility commands on `Enter`.
- **Settings / Theme Switcher (`setting`):** Live-updates accent colors (`White`, `Orange`, `Red`, `Cyan`) across the launcher and redraws the settings frame in real time (with dark `#001030` text on `White` for contrast).
- **Seraph-Notes (`snotes`):** Floating borderless notes panel with a `+` button to add checklist/note rows, multi-line `Enter` expansion in textboxes, and checkbox clearing/removal.
- **Clock & Timer (`clock`):** Floating borderless digital clock showing day (`DAY`), time (`HH:MM` with blinking colon), and `AM/PM`, plus a `Tab`-switchable countdown timer with mouse-wheel adjustments, `Enter` start, `Space` pause/resume, and red urgency highlights under 15 / 10 units.

## Requirements

- **OS:** Windows (uses Windows window attributes such as `-transparentcolor`, `overrideredirect`, and `<MouseWheel>` `event.delta`).
- **Python:** Python 3.x with `customtkinter` installed:

  pip install customtkinter

- **Optional Fonts:** The script references `Copperplate Gothic Light`, `Anurati`, `Digit Tech 9`, `Blackbones DEMO`, and `Lucida Calligraphy`. If any font isn't installed on the system, Tkinter falls back automatically to available system fonts.

## How to Run

Save your script (for example, `seraphim.py`) and run it from a terminal:

  python seraphim.py

## How to Operate

### 1. Launcher Commands

Type one of the following keywords into **Search Utilities** and press `Enter` (you can also type multiple words separated by spaces):

- `snotes` — Opens **Seraph-Notes** floating notes/checklist window
- `clock` — Opens **Clock & Timer** floating widget
- `setting` or `config` — Opens **Settings Menu** (`SE TTI NGS`) for theme colors

### 2. Controls & Keybinds

- **Main Search Bar**
  - `Enter` — Run typed utility commands (`snotes`, `clock`, `setting`, `config`) and clear the input box.
  - `Esc` — Play the closing animation and exit the app.

- **Settings Menu (`setting` / `config`)**
  - **Border color dropdown** — Pick `White`, `Orange`, `Red`, or `Cyan` to update the active theme color and redraw the launcher and settings frame.

- **Seraph-Notes (`snotes`)**
  - `+` button — Add a new row with a checkbox and text box.
  - `Enter` (inside a text box) — Increase the text box height for additional lines.
  - **Checkbox** — Clear the text box, reset its height to `35`, uncheck after a brief pause, and remove extra rows (`ct > 1`).
  - `Esc` — Close the `Seraph-Notes` window.

- **Clock & Timer (`clock`)**
  - `Tab` — Switch between the **Clock** view and the **Timer** (`T I ME R`) view.
  - **Mouse Wheel** over the **left** or **right** timer readout (when not running) — Scroll down (`delta < 0`) to increase or scroll up (`delta > 0`) to decrease the two counter values (note: in the current code, the left counter acts as the minute-style unit and the right counter acts as the second-style unit during countdown).
  - `Enter` (on the timer view) — Start the countdown (locks wheel/start bindings while running; shifts border/text to red below `15` and `10`, and resets when finished).
  - `Space` (on the timer view) — Pause or resume an active countdown.
  - `Esc` — Close the `Clock & Timer` window.

## Notes on Current Behavior

- Theme changes made in **Settings Menu** apply in memory during the current session and aren't saved to a config file yet.
- The **Clock & Timer** widget starts on the clock view (`fr`) and switches to `stwh` on `Tab`.# Seraphim
