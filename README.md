# UDL – [First Name] – [Roll Number] – Python

A Python assignment exploring byte-level data encoding and real-time multithreaded monitoring — concepts commonly used in embedded systems, Bluetooth sensors, and serial communication.

---

## The Problem

Most hardware sensors output values larger than 255, but a single byte can only hold 0–255. So a reading like `2850` has to be **split into two bytes** before transmission and **reassembled** on the receiving end. This project implements that split-and-reconstruct logic, then builds a live simulation around it.

---

## Files

| File | What it does |
|---|---|
| `encode_decode.py` | `encode()` and `decode()` functions + 10-value test loop |
| `monitor.py` | Two-thread real-time sensor simulation |

---

## Part 1 — encode\_decode.py

### How it works

```
value = 2850
binary = 0000 1011 0010 0010
          ^^^^^^^^ ^^^^^^^^
            high     low
```

- **encode(value)** — splits an integer (0–4095) into two bytes using bitwise operators:
  - `high = value >> 8` → shifts the upper bits down
  - `low = value & 0xFF` → masks only the lower 8 bits
- **decode(high, low)** — reconstructs the original:
  - `value = (high << 8) | low` → shifts high back up and OR-combines

### Run

```bash
python encode_decode.py
```

### Sample output

```
Original: 2850 → High: 11, Low: 34 → Decoded: 2850 ✓
Original: 134  → High: 0,  Low: 134 → Decoded: 134 ✓
...
```

---

## Part 2 — monitor.py

### How it works

Two threads run simultaneously:

**Thread 1 — Sensor**
- Generates a random value (0–4095) every 100ms
- Encodes it and pushes `(high, low)` into a `queue.Queue`

**Thread 2 — Monitor**
- Reads and decodes values from the queue
- Tracks the last 10 readings using `collections.deque(maxlen=10)` — it automatically drops the oldest value when full
- Prints a warning if the running average goes above 3000 or below 500

After 20 seconds, both threads are stopped cleanly via a `threading.Event`.

### Run

```bash
python monitor.py
```

### Sample output

```
WARNING: Running avg = 3142.0 - too high!
WARNING: Running avg = 423.5 - too low!

Total values received: 198
Overall average: 2041.3
Threshold warnings: 14
```

---

## Concepts Used

- Bitwise operators (`>>`, `<<`, `&`, `|`)
- Python `threading` and `threading.Event` for clean shutdown
- `queue.Queue` for thread-safe communication
- `collections.deque(maxlen=10)` for a sliding window average

---

## Setup

No external libraries needed — uses Python standard library only.

```bash
# Clone the repo
git clone https://github.com/yourusername/UDL-FirstName-RollNumber-Python.git
cd UDL-FirstName-RollNumber-Python

# Run Part 1
python encode_decode.py

# Run Part 2
python monitor.py
```

> Python 3.10+ recommended.
