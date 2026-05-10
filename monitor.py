import random
import queue
import threading
import time
from collections import deque

from encode_decode import encode, decode

HIGH_THRESHOLD = 3000
LOW_THRESHOLD = 500


def sensor(q, stop_event):

    while not stop_event.is_set():
        value = random.randint(0, 4095)
        high, low = encode(value)
        q.put((high, low))
        time.sleep(0.1)


def monitor(q, stop_event, stats):

    window = deque(maxlen=10)  # auto-drops oldest when full
    total = 0
    total_sum = 0
    warnings = 0

    while not stop_event.is_set() or not q.empty():
        try:
            high, low = q.get(timeout=0.15)
        except queue.Empty:
            continue

        value = decode(high, low)
        total += 1
        total_sum += value
        window.append(value)

        if len(window) == 10:
            avg = sum(window) / 10

            if avg > HIGH_THRESHOLD:
                warnings += 1
                print(f"WARNING: Running avg = {avg:.1f} - too high!")
            elif avg < LOW_THRESHOLD:
                warnings += 1
                print(f"WARNING: Running avg = {avg:.1f} - too low!")

    stats["total"] = total
    stats["average"] = total_sum / total if total else 0
    stats["warnings"] = warnings


if __name__ == "__main__":

    while True:
        try:
            duration = int(input("How many seconds should the monitor run? (5-60): "))
            if 5 <= duration <= 60:
                break
            else:
                print("Please enter a value between 5 and 60.")
        except ValueError:
            print("Invalid input. Enter a whole number.")

    print(f"\nStarting monitor for {duration} seconds...")
    print("Sensor is generating random values every 100ms.")
    print("-" * 45)

    data_queue = queue.Queue()
    stop_event = threading.Event()
    stats = {}

    t1 = threading.Thread(target=sensor, args=(data_queue, stop_event), daemon=True)
    t2 = threading.Thread(
        target=monitor, args=(data_queue, stop_event, stats), daemon=True
    )

    t1.start()
    t2.start()

    time.sleep(duration)
    stop_event.set()

    t1.join()
    t2.join()

    print("-" * 45)
    print(f"Total values received: {stats['total']}")
    print(f"Overall average: {stats['average']:.1f}")
    print(f"Threshold warnings: {stats['warnings']}")
