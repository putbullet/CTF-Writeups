# 🧩 Side Quest 2: Word Travels Fast

| | |
|---|---|
| **Platform** | TryHackMe |
| **Event** | Advent of Cyber 2026 |
| **Category** | Reverse Engineering / Game Puzzle |
| **Difficulty** | 🔴 Challenging |
| **Time spent** | ~3 hours |
| **Status** | ✅ Completed |

---

## 📑 Table of Contents

1. [Introduction](#introduction)
2. [Inspecting the Challenge Video](#1-inspecting-the-challenge-video)
3. [Extracting the Hidden Data](#2-extracting-the-hidden-data)
4. [Reconstructing the ELF Executable](#3-reconstructing-the-elf-executable)
5. [Reverse-Engineering the Executable](#4-reverse-engineering-the-executable)
6. [Decoding the Game Map](#5-decoding-the-game-map)
7. [Understanding the Objective](#6-understanding-the-objective)
8. [Building a Python Solver](#7-building-a-python-solver)
9. [Automating the Game](#8-automating-the-game)
10. [Final Board and Flag](#9-final-board-and-flag)
11. [Screenshot](#screenshot)
12. [Conclusion](#conclusion)

---

## Introduction

This side quest initially looked like a simple video-based challenge, but the actual objective was hidden inside the MP4 file.

The challenge involved:

- Extracting hidden data from the video
- Reconstructing an ELF executable
- Reverse-engineering the resulting program
- Solving an embedded Sokoban-style puzzle

> 💡 Rather than attempting to solve the game entirely by hand, I eventually wrote a Python solver to decode the map, calculate a valid sequence of moves, and automate the gameplay.

---

## 1. Inspecting the Challenge Video

I started by examining the downloaded video:

```bash
file challengeTHM.mp4
```

The file was a standard MP4 video. However, the poem provided by the challenge hinted that the interesting data was hidden in the file structure rather than in the visible video itself.

**The poem contained several clues:**

- *"films become fangs when the first bytes you bend"*
- *"Strike the head from the reel"*
- *"sixty-four runes overwrite"*
- *"the elf beneath wakes"*

> 🔑 These lines suggested that the first 64 bytes of the video needed to be replaced with a hidden ELF header.

I inspected the MP4 structure and identified its atoms:

```text
4:ftyp
36:moov
36453:free
36461:mdat
9845899:free
```

> 🔍 The final `free` atom was particularly interesting because it contained additional data after the actual video content.

---

## 2. Extracting the Hidden Data

I extracted the payload of the final MP4 atom using `dd`:

```bash
dd if=challengeTHM.mp4 \
   of=hidden.txt \
   bs=1 \
   skip=9845903 \
   count=7479 \
   status=none
```

```bash
cat hidden.txt
```

The output contained the poem, a long hexadecimal sequence, and additional binary data.

The hexadecimal sequence began with:

```text
7f454c4602010100000000000000000002003e0001000000163ed60000000000de3d960000000000000000000000000000000000400038000100000000000000
```

> 🚩 The first four bytes, `7f 45 4c 46`, correspond to the **ELF magic signature** — confirming that the challenge was hiding an ELF header inside the extracted data.

---

## 3. Reconstructing the ELF Executable

The next step was to rebuild the executable by replacing the first 64 bytes of the original MP4 with the recovered ELF header.

```python
from pathlib import Path

video = Path("challengeTHM.mp4").read_bytes()
hidden = Path("hidden.txt").read_bytes()

start = hidden.index(b"7f454c46")
end = hidden.index(b"\n", start)

header = bytes.fromhex(hidden[start:end].decode())

rebuilt = header + video[64:]

Path("yeti_rebuilt").write_bytes(rebuilt)
```

```bash
file yeti_rebuilt
```

**Output:**

```text
ELF 64-bit LSB executable, x86-64,
statically linked, no section header
```

> ✅ This was the hidden game executable.

I also inspected its ELF metadata:

```bash
readelf -h yeti_rebuilt
readelf -l yeti_rebuilt
```

| Property | Value |
|---|---|
| Entry point | `0xd63e16` |
| Section headers | None (stripped) |

> ⚠️ The executable had no section headers, which made conventional static analysis less straightforward.

---

## 4. Reverse-Engineering the Executable

Since the binary did not contain normal section headers, I used tools such as `objdump` to inspect specific address ranges.

```bash
objdump -D -b binary -m i386:x86-64 \
  --adjust-vma=0x400000 \
  --start-address=0xd64168 \
  --stop-address=0xd646e1 \
  -M intel \
  yeti_rebuilt
```

By examining the disassembly, I identified the main game logic. The program contained:

- 🗺️ A map representation stored in an encoded data table
- 🧍 A player position
- 📦 Four movable crates
- 🎯 A collection of destination tiles
- ⚙️ Movement handling and collision checks
- ↩️ Undo and reset functionality

I also found that the game accepted keyboard input through the terminal.

**Available controls:**

| Key(s) | Action |
|---|---|
| ↑ ↓ ← → / WASD | Move |
| U / Z | Undo |
| R | Reset |
| Q | Quit |

> 📦 The movement logic confirmed that this was a **Sokoban-style puzzle**: the player could push crates, but could not pull them.

---

## 5. Decoding the Game Map

One of the most important discoveries was that the game map was stored in an encoded table.

I wrote a Python snippet to decode the map using the XOR transformation:

```python
from pathlib import Path

data = Path("yeti_rebuilt").read_bytes()

table_offset = 0xd65176 - 0x400000
width, height = 76, 28

table = data[table_offset:table_offset + width * height]

for y in range(height):
    row = ""

    for x in range(width):
        value = ((11 * x + 29 * y + 55) & 0xff)
        value ^= table[y * width + x]

        row += chr(value) if 32 <= value <= 126 else "."

    print(row)
```

> 🏆 This revealed the actual game board — a major breakthrough, since I no longer needed to guess the positions of the crates or the destination tiles.

### Decoded Objects

| Object | Coordinates |
|---|---|
| 🧍 Player `@` | `(37, 10)` |

**Crates:**

| Crate | Position |
|---|---|
| `a` | `(41, 8)` |
| `b` | `(34, 8)` |
| `c` | `(36, 8)` |
| `d` | `(38, 8)` |

**Destination tiles:**

| Tile | Position |
|---|---|
| `B` | `(34, 6)` |
| `C` | `(35, 6)` |
| `D` | `(36, 6)` |
| `F` | `(38, 6)` |
| `G` | `(39, 6)` |
| `H` | `(40, 6)` |
| `I` | `(41, 6)` |
| `J` | `(42, 6)` |

---

## 6. Understanding the Objective

When launching the game, its instructions explained the objective:

```text
To get the flag, push crates A B C D onto letter tiles.
Their final positions must ascend from left to right.
```

> 🎯 **Key condition:** the crates had to finish in ascending alphabetical order from left to right:
>
> - A must be left of B
> - B must be left of C
> - C must be left of D

The game also provided an example of a possible flag arrangement:

```text
ACB  FCHDJ
```

> This made it clear that the final arrangement of letters on the board was important.

---

## 7. Building a Python Solver

Solving the puzzle manually was becoming increasingly difficult. There were multiple crates, walls, narrow passages, and restrictions on how crates could be pushed. A single incorrect push could make the puzzle significantly harder or even unsolvable without resetting.

I therefore used a coding agent to help develop a solver in:

```text
solver/solve.py
```

**The solver implemented:**

- 🗺️ Map decoding
- 📍 Player and crate coordinate extraction
- 🔎 Reachability analysis using BFS
- 📦 Push-based state exploration
- 🚫 Dead-corner detection
- 🧩 Solution reconstruction
- ▶️ Move-by-move simulation
- ✅ Final-position verification

> 💡 Instead of searching through every individual player movement, the solver focused on possible crate pushes — greatly reducing the search space.

I first ran the solver in offline mode:

```bash
python3 solver/solve.py --solve-only
```

**Result:**

```text
Solved in 16.090s: 275 moves
```

| | Value |
|---|---|
| Final player position | `(41, 7)` |

**Final crate positions:**

| Crate | Final position | Destination |
|---|---|---|
| A | `(36, 6)` | → D |
| B | `(38, 6)` | → F |
| C | `(41, 6)` | → I |
| D | `(42, 6)` | → J |

> ✅ The solution was also simulated independently to verify that every move was valid and that no crate passed through a wall or another crate.

---

## 8. Automating the Game

After obtaining the move sequence, I attempted to execute it automatically through a pseudo-terminal (PTY).

My first attempt failed because the script's screen parser could not correctly identify the player and crates.

```text
Failed to detect player/crates on initial screen:
None, {}
```

> ⚠️ The problem was not with the solution itself — it was with the way the automation tried to recognize the rendered game objects.

I updated the automation to use the already-decoded initial coordinates as the authoritative starting state, instead of depending on the fragile screen parser.

**The updated script then:**

1. Launched the game.
2. Captured the initial terminal screen.
3. Verified the initial board against the decoded map.
4. Sent the 275 moves in chunks.
5. Checked that the game process remained alive.
6. Captured the final rendered board.
7. Compared the observed crate positions with the expected coordinates.

The execution completed successfully:

```text
[PTY] Sent 275/275 moves in 9 chunks
alive_after_moves=True

[PTY] Confirmed live game board matches expected final coordinates
```

---

## 9. Final Board and Flag

The final rendered board contained:

```text
BCA BGHCD
```

The four crates were successfully placed on their destination tiles:

| Crate | Destination |
|---|---|
| A | D |
| B | F |
| C | I |
| D | J |

> ✅ The final crate positions satisfied the left-to-right ordering condition.

The resulting board arrangement gave the flag:

```text
BCA-BGHCD
```

> ℹ️ The game itself did not require pressing Enter to submit the solution. The flag had to be entered in the corresponding TryHackMe answer field.

---

## Screenshot

The following screenshot shows the terminal after the automated solution completed and the final board was verified.

![Final solved game terminal](ransommit.png)

---

## Conclusion

This challenge was a good exercise in combining several reverse-engineering techniques.

What initially appeared to be a video challenge turned out to involve:

- 🎞️ MP4 atom inspection and hidden-data extraction
- 🧬 ELF header reconstruction
- 🔬 Static analysis of a stripped executable
- ⚙️ Assembly inspection with `objdump`
- 🔐 XOR-based map decoding
- 📦 Sokoban mechanics analysis
- 🔎 Breadth-first search and state-space exploration
- 🐍 Python automation through a pseudo-terminal

> 💡 The most challenging part was not simply finding a valid sequence of moves. It was understanding how the game was structured, extracting its internal map, correctly interpreting its objective, and verifying the solution against the actual running executable.

### 🚩 Final flag: `BCA-BGHCD`

---

*Writeup by Soulaimane (putbullet) – Advent of Cyber 2026.*
