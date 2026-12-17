#!/usr/bin/env python3
"""Send test digits to the micro:bit LED matrix.

This is useful for testing the serial link and for taking photographs of the
LED matrix before the face-recognition pipeline is used.

Example:
    python host/send_digit.py --port COM3 --sequence 1 2 3 --delay 2
"""

from __future__ import annotations

import argparse
import time


def main() -> int:
    parser = argparse.ArgumentParser(description="Send digits to the micro:bit.")
    parser.add_argument("--port", required=True, help="micro:bit serial port, for example COM3.")
    parser.add_argument("--baud", type=int, default=115200)
    parser.add_argument("--sequence", nargs="+", default=["1", "2", "3"])
    parser.add_argument("--delay", type=float, default=2.0)
    args = parser.parse_args()

    sequence = [str(digit) for digit in args.sequence]
    invalid = [digit for digit in sequence if digit not in {"0", "1", "2", "3"}]
    if invalid:
        parser.error("Only 0, 1, 2 and 3 are accepted by the micro:bit receiver.")

    try:
        import serial
    except ImportError:
        print("pyserial is not installed. Run: pip install pyserial")
        return 1

    try:
        link = serial.Serial(args.port, args.baud, timeout=1)
    except Exception as exc:
        print(f"Cannot open {args.port}: {exc}")
        return 1

    try:
        time.sleep(2.0)
        for digit in sequence:
            link.write(f"{digit}\n".encode("ascii"))
            link.flush()
            print("Sent:", digit)
            time.sleep(args.delay)
    finally:
        link.close()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

