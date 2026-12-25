"""전자저울 기록을 읽는다. 한 줄 형식: ST,GS,  ,   1.234  g"""
import sys


def parse_line(line):
    """한 줄을 {"stable": 안정 여부, "grams": 무게}로 바꾼다."""
    parts = [p.strip() for p in line.split(",")]
    if len(parts) != 4 or parts[0] not in ("ST", "US"):
        raise ValueError(f"저울 형식이 아님: {line!r}")
    number, unit = parts[3].rsplit(maxsplit=1)
    if unit != "g":
        raise ValueError(f"단위가 g이 아님: {line!r}")
    return {"stable": parts[0] == "ST", "grams": float(number.replace(" ", ""))}


def read_file(path):
    with open(path, encoding="utf-8") as f:
        return [parse_line(line) for line in f if line.strip()]


def main():
    for r in read_file(sys.argv[1]):
        print(f"{r['grams']:.3f} g  {'안정' if r['stable'] else '흔들림'}")


if __name__ == "__main__":
    main()
