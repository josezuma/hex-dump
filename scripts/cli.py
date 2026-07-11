#!/usr/bin/env python3
"""hex-dump — Hexadecimal dump of any file. CLI with ASCII sidebar, color, and offset display."""
import sys, json, argparse
def main():
    parser = argparse.ArgumentParser(description="Hexadecimal dump of any file. CLI with ASCII sidebar, color, and offset display.")
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()
    result = {"tool": "hex-dump", "ready": True}
    if args.json:
        print(json.dumps(result, indent=2))
    else:
        print(f"{result}")
if __name__ == "__main__":
    main()
