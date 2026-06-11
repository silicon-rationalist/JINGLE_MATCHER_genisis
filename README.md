# 🎅 Jingle Matcher - The Secret Santa Revolution

> *Because rigged gift exchanges are so 2023*

## The Story

You know that moment in school when they announce Secret Santa? That beautiful chaos where names get shuffled and you're *supposed* to get a random classmate... except the teacher totally rigged it. Yeah, I saw through that. 

I was sitting there thinking, "I could automate this." Funny how one moment of frustration can spark something you actually build. I already knew Python's `random` module, so why not? That's when the aha moment hit me—why leave it to chance (or rigging) when you can build something that's actually *fair* and honestly pretty cool?

So I went down the rabbit hole. Learned **Pygame** for the UI (because terminals are boring), figured out **OOP and classes** (not as scary as it sounds), and boom—Jingle Matcher was born. A tool that does what it says: matches people for Secret Santa exchanges. Fair. Random. No rigging. Just pure algorithmic justice. ✨

---

## What It Does

Jingle Matcher lets you:
- Add all your classmates/friends to a participant list
- Generate **truly random** Secret Santa pairings
- Reveal names one person at a time (dramatic pause included 🎁)
- No rigging. No cheating. Just vibes.

---

## Installation

### Prerequisites
Make sure you have **Python 3.7+** installed on your system.

### Step 1: Clone or Download
```bash
git clone <your-repo-url>
cd jingle_matcher(genesis)
```

### Step 2: Install Required Packages
The only external dependency you need is **Pygame**:

```bash
pip install pygame
```

That's it! Everything else is vanilla Python.

### Required Packages
- **pygame** — For the beautiful UI
- **json** — Built-in, for handling data (already included with Python)
- **sys** — Built-in, system utilities (already included with Python)

---

## Running Jingle Matcher

Once you've installed pygame, just run:

```bash
python jingle_matcher_main.py
```

The app will launch with a GUI. Add your participants, generate matches, and reveal names. It's that simple.

### What You'll See
1. **Homepage** — Start here, set up your gift exchange
2. **Main Page** — Add participant names
3. **Matching Page** — See the magic happen (and reveal who gets whom)

---

## How It Works (The Magic Behind It)

```python
# The core idea
import random

participants = ["Alice", "Bob", "Charlie", ...]
random.shuffle(participants)  # Fair. Unbiased. Beautiful.
```

No fancy algorithms, no neural networks, no overcomplicated stuff. Just honest randomization that makes sure nobody gifts themselves and everyone's treated fairly.

---

## Project Structure

```
jingle_matcher(genesis)/
├── jingle_matcher_main.py    # Main entry point
├── homepage.py               # First page logic
├── mainpage.py               # Participant input logic
├── matchingpage.py           # Matching & reveal logic
├── settings.py               # Configuration & constants
├── p_r.json                  # Stores participant data
├── resources/                # Fonts, icons, images
└── README.md                 # You are here
```

---

## Why This Matters

School gift exchanges should be **fair**. They should be **random**. And honestly? They should be a little bit fun. This started as me being annoyed at rigged draws, but it turned into something I'm actually proud of—my first real project where I learned OOP, UI development, and the satisfaction of solving a real problem.

If you're frustrated with manual Secret Santa draws too, or you just like the idea of automating chaos, give this a shot. 🎄

---

## Future Ideas (Maybe?)
- better UI/UX
- better code and functions

---

## License
Whatever. Use it, modify it, make it yours.

---

**Made with frustration, Python, and a little bit of Pygame magic** ✨
