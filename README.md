<div align="center">

# 📅 Month Calendar

**Prints any month, finds the weekday of any date and counts days, without the calendar module.**

<a href="https://github.com/fifthdivisionghost/month-calendar/actions/workflows/tests.yml"><img alt="Test status" src="https://github.com/fifthdivisionghost/month-calendar/actions/workflows/tests.yml/badge.svg"></a>
<img alt="python: 3.8+" src="https://img.shields.io/badge/python-3.8%2B-818cf8?style=flat-square">
<img alt="dependencies: none" src="https://img.shields.io/badge/dependencies-none-818cf8?style=flat-square">

<img src="assets/demo.svg" alt="Month Calendar running in a terminal">

</div>

## ✨ Features

- Aligned month view, starting on Monday
- Weekday for any date from year 1 onwards
- Leap years worked out by rule and checked against Python's own calendar

## 🚀 Quick start

```bash
git clone https://github.com/fifthdivisionghost/month-calendar.git
cd month-calendar
python3 main.py
```

Needs Python 3.8 or newer. There is nothing to install.

## 🧩 Python concepts used

`for loops` · `range with a step` · `Tuples` · `% and //` · `String alignment`

## 📁 Project layout

| File | What it holds |
| --- | --- |
| [`main.py`](main.py) | Menus, prompts and printing |
| [`month.py`](month.py) | The logic, with no input or printing |
| [`test_month.py`](test_month.py) | Unit tests |

## 🧪 Tests

```bash
python3 -m unittest
```

The same tests run on GitHub for Python 3.8 and 3.13 after every push.
