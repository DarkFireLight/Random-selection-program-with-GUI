# Random-selection-program-with-GUI

> A small Python/Tkinter desktop app that picks 4 random, unique candidates from a plain-text list — no setup, no dependencies, just a window and a button.

[![License: GPL v3](https://img.shields.io/badge/License-GPLv3-blue.svg)](./LICENSE)
[![Python](https://img.shields.io/badge/Python-3.8+-green.svg)](https://www.python.org/)
[![Tkinter](https://img.shields.io/badge/GUI-Tkinter-orange.svg)](https://docs.python.org/3/library/tkinter.html)

**What problem does it solve?** When you need to choose a few people (or things) at random from a list and you don't want to do it by hand — picking by hand is slow and easy to rig. The app loads a `Candidatos.txt` file, counts the entries, and when you click **Seleccionar candidatos** it draws 4 distinct names and shows them in the window. No installs beyond Python itself.

---

## Table of contents

- [Demo](#demo)
- [Features](#features)
- [How it works](#how-it-works)
- [Requirements](#requirements)
- [Installation](#installation)
- [Usage](#usage)
- [Project structure](#project-structure)
- [Limitations](#limitations)
- [Contributing](#contributing)
- [License](#license)

---

## Demo

> *[Placeholder: add a screenshot of the window — the header, the participant count, the button and the four "Nombre del elegido" rows. One PNG is enough to make this repo instantly understandable.]*

---

## Features

- **One-click random draw** — press **Seleccionar candidatos** and 4 candidates appear, each in its own result row.
- **No duplicates** — the selection loop keeps drawing until it has 4 names that are not already picked, so the same name can never appear twice in one draw.
- **Plain-text input** — the candidate list is just `Candidatos.txt`, one name per line, no format or header. Edit it in any text editor.
- **Participant count** — the window shows how many candidates were loaded from the file.
- **Zero dependencies** — uses only the Python standard library (`tkinter`, `random`), so there is nothing to `pip install`.

---

## How it works

```
┌──────────────────┐        ┌──────────────────────────────┐        ┌──────────────────┐
│  Candidatos.txt  │ ─────▶ │   Proyecto de selección     │ ─────▶ │   Window        │
│  (one name / line)│        │   al azar.py (Tkinter GUI)  │        │  (4 winners)    │
└──────────────────┘        └──────────────────────────────┘        └──────────────────┘
                                   │
        1. reads every line of Candidatos.txt at startup and counts them
        2. on click, draws random indices in [0, count-1], skipping repeats
        3. writes the 4 selected names into StringVar labels (LineaResultado rows)
```

1. At startup the script opens `Candidatos.txt` (in the same folder as the script) and stores every line as a candidate.
2. When you click the button, `elegir_candidatos()` draws random indices with `random.randint(0, count - 1)` and discards any index whose name was already selected.
3. Once 4 unique names are collected, they are pushed into four `tk.StringVar` labels rendered as `LineaResultado` rows under the "Candidatos seleccionados" frame.

---

## Requirements

- **Python** 3.1+ with **Tkinter** included
- A display — the app is a desktop GUI, so it does not run headless

> [!NOTE]
> Tkinter usually ships with CPython on Linux and Windows. On some Linux distros it is a separate package (e.g. `python3-tk` on Debian/Ubuntu) — if the window doesn't open, install that package and try again. On macOS, Homebrew's Python includes Tkinter.

---

## Installation

```bash
# 1) Clone the repository
git clone https://github.com/DarkFireLight/Random-selection-program-with-GUI.git
cd Random-selection-program-with-GUI

# 2) Run it — there are no dependencies to install
python3 "Proyecto de selección al azar.py"
```

The window opens at a fixed 1024×768 size (it cannot be resized) and shows the number of registered participants. Press **Ctrl+C** in the terminal to quit.

---

## Usage

1. **Edit the list.** Open `Candidatos.txt` in any text editor and write one name per line, e.g.:

   ```text
   Lex Luthor
   Freezer
   Joker
   Thanos
   ```

2. **Run the program** (see Installation above) from the same folder as `Candidatos.txt`.

3. **Click `Seleccionar candidatos`.** The four chosen names appear in the "Candidatos seleccionados" panel, one per row.

> [!TIP]
> Clicking the button again performs a brand-new draw — the previous four names are simply replaced.

> **[Placeholder]: add a real screenshot or a 10-second GIF of a draw here. For a GUI app, that is worth more than any paragraph.]**

---

## Project structure

| File | Description |
|------|-------------|
| `Proyecto de selección al azar.py` | The whole app: the `LineaResultado` result-row class, the draw logic, and the Tkinter window. |
| `Candidatos.txt` | The candidate pool — one name per line (22 entries in the shipped example). |
| `LICENSE` | GPL-3.0 license. |

---

## Limitations

> [!WARNING]
> **Keep at least 4 candidates.** The draw loop picks 4 unique names with no upper bound on retries — with fewer than 4 entries in `Candidatos.txt` it will loop forever. Add a guard or a minimum-size check before running it with a short list.

- **`Candidatos.txt` must sit next to the script.** The file is opened with a relative path, so running the script from another directory will fail with `FileNotFoundError`.
- **Names keep their trailing newline.** Lines are read with `readlines()` without stripping, so each stored name ends with `\n` — harmless for display, but it means the same name written twice with different spacing is treated as two different candidates.
- **Fixed number of winners.** The draw always selects 4 (`i_TOTAL_ELEGIDOS = 4`). Change that constant if you need a different count.
- **Fixed window size.** The 1024×768 window is not resizable.

---

## Contributing

1. Fork the repo.
2. Create a new branch for your change: `git checkout -b my-change`
3. Run the app locally and test a draw with your own `Candidatos.txt`.
4. Commit with a clear message: `git commit -m "describe the change"`
5. `git push origin my-change` and open a **pull request**.

**Bug reports:** use [Issues](https://github.com/DarkFireLight/Random-selection-program-with-GUI/issues).

> [!NOTE]
> There are no tests yet. If you add them, document how to run them here (e.g. `pytest`).

---

## License

Distributed under the **GPL-3.0** license. See [LICENSE](./LICENSE).

---

## Author

**David Padilla** — Costa Rica 🇨🇷

**email**: jesusdavid.lk@gmail.com
