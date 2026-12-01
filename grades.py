import argparse
import csv
import json
import os
import sys

EXPECTED_HEADER = ["name", "score"]


def parse_score(text):
    if not (text.isascii() and text.isdigit()):
        raise ValueError("score must contain digits only")

    value = int(text)

    if not 0 <= value <= 100:
        raise ValueError("score must be between 0 and 100")

    return value


def load_scores(path):
    scores = []
    names = set()

    with open(path, encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f)

        if reader.fieldnames != EXPECTED_HEADER:
            raise ValueError("line 1: header must be exactly name,score")

        for line, row in enumerate(reader, start=2):
            if None in row:
                raise ValueError(f"line {line}: too many fields")

            if row.get("name") is None or row.get("score") is None:
                raise ValueError(f"line {line}: missing field")

            name = row["name"].strip()

            if not name:
                raise ValueError(f"line {line}: name cannot be empty")

            if name in names:
                raise ValueError(f"line {line}: duplicate name: {name}")

            names.add(name)

            try:
                score = parse_score(row["score"])
            except ValueError as err:
                raise ValueError(f"line {line}: {err}") from None

            scores.append({"name": name, "score": score})

    if not scores:
        raise ValueError("no students found")

    return scores


def summarize(scores, pass_mark):
    count = len(scores)
    total = sum(student["score"] for student in scores)
    average = round(total / count, 1)
    top = max(scores, key=lambda student: student["score"])
    failed = sorted(
        student["name"]
        for student in scores
        if student["score"] < pass_mark
    )

    return {
        "count": count,
        "average": average,
        "top": top["name"],
        "failed": failed,
    }


def resolve_pass_mark(args):
    if args.pass_mark is not None:
        raw = args.pass_mark
    elif "PASS_MARK" in os.environ:
        raw = os.environ["PASS_MARK"]
    else:
        return 60

    try:
        value = int(raw)
    except ValueError:
        raise ValueError("pass mark must be an integer") from None

    if not 0 <= value <= 100:
        raise ValueError("pass mark must be between 0 and 100")

    return value


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("path")
    parser.add_argument("--pass-mark")
    args = parser.parse_args()

    try:
        pass_mark = resolve_pass_mark(args)
        scores = load_scores(args.path)
        result = summarize(scores, pass_mark)
    except (ValueError, OSError, csv.Error) as err:
        print(f"error: {err}", file=sys.stderr)
        sys.exit(2)

    print(json.dumps(result))


if __name__ == "__main__":
    main()
