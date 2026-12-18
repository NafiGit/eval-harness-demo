"""Tiny eval harness: a mock model, with parse failures counted apart from wrong answers."""
import re

CASES = [  # (question, expected)
    ("2+3", 5),
    ("10-4", 6),
    ("6*7", 42),
    ("9+9", 18),
    ("8-13", -5),
]
CANNED = {  # fixed replies standing in for a real model
    "2+3": "Answer: 5",
    "10-4": "Answer: 7",
    "6*7": "I think it is forty-two.",
    "9+9": "Let me add them. Answer: 18",
    "8-13": "Answer: -5",
}


def mock_model(question):
    return CANNED[question]


def parse(reply):
    """Return the integer after a final 'Answer:', or None if the format is wrong."""
    match = re.search(r"Answer:\s*(-?\d+)\s*$", reply)
    return int(match.group(1)) if match else None


def evaluate(cases, model):
    tally = {"correct": 0, "wrong": 0, "parse_failure": 0}
    for question, expected in cases:
        value = parse(model(question))
        if value is None:
            tally["parse_failure"] += 1
        else:
            tally["correct" if value == expected else "wrong"] += 1
    return tally


def main():
    tally = evaluate(CASES, mock_model)
    total = sum(tally.values())
    parsed = total - tally["parse_failure"]
    print(tally)
    print(f"accuracy over all cases:    {tally['correct']}/{total}")
    print(f"accuracy over parsed cases: {tally['correct']}/{parsed}")


if __name__ == "__main__":
    main()
