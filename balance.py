"""전자저울 기록을 읽는다. 한 줄 형식: ST,GS,  ,   1.234  g"""
import argparse
import statistics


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


def summarize(records):
    """안정(ST) 값만으로 개수, 평균, 표본 표준편차를 낸다. 값이 모자라면 None."""
    grams = [r["grams"] for r in records if r["stable"]]
    return {
        "count": len(grams),
        "mean": statistics.mean(grams) if grams else None,
        "stdev": statistics.stdev(grams) if len(grams) >= 2 else None,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("path")
    parser.add_argument("--summary", action="store_true", help="안정 값의 개수, 평균, 표본 표준편차")
    args = parser.parse_args()
    records = read_file(args.path)
    if args.summary:
        s = summarize(records)
        fmt = lambda v: "-" if v is None else f"{v:.4f} g"
        print(f"개수: {s['count']}\n평균: {fmt(s['mean'])}\n표준편차(표본): {fmt(s['stdev'])}")
        return
    for r in records:
        print(f"{r['grams']:.3f} g  {'안정' if r['stable'] else '흔들림'}")


if __name__ == "__main__":
    main()
