import json
from pathlib import Path
from trial import test

doc = json.loads(Path("example.json").read_text())
cases = [
    dict(lower="0.85356"),
    dict(upper="0.87783"),
    dict(lower="0.95"),
    dict(upper="-1"),
    dict(lower="0"),
    dict(polynomial=[]),
    dict(polynomial=[0, 0]),
    dict(polynomial=[1]),
    dict(polynomial=[1, 1, 1]),
    dict(polynomial=[1] * 26),
    dict(polynomial=["103/100", "-3/50", "3/100"]),
]
for case in cases:
    try:
        test({**doc, **case})
    except ValueError:
        continue
    raise AssertionError(case)
print(len(cases), "changed trials rejected")
