"""Architecture diagram definitions.

Writes docs/diagrams/sketch-*.svg. Edit the specs here, never the SVGs.
Output is deterministic (seeded jitter).
"""

from pathlib import Path

from sketch import write_all

OUT = Path(__file__).resolve().parent

DIAGRAMS = {
    "sketch-decision-path": {
        "title": "From a machine failure to a held plan",
        "subtitle": "PRESS-220 at PLANT-A is down at 10:00. Nothing is written until a "
        "different person approves.",
        "rows": [
            {
                "label": None,
                "chain": True,
                "boxes": [
                    ("obs", "Observe", "evt-1001 · FAIL-001", "white"),
                    ("ctx", "Contextualize", "graph names CO-2001\n10 × PRODUCT-A", "purple"),
                    ("opt", "Optimize", "CP-SAT allocation\nOPTIMAL · objective 72", "blue"),
                    ("chk", "Recompute constraints", "0 violations\n8 on time · 2 late",
                     "yellow"),
                    ("hold", "REQUIRES_APPROVAL", "on-time requirement\nnot met", "orange"),
                ],
            },
            {
                "label": None,
                "boxes": [
                    ("alt", "Variant: no late shipments", "unmet 2 · objective 2042\nprinted, "
                     "not proposed", "gray"),
                    ("apr", "Different approver", "then execute on the\nsimulated lot", "green"),
                ],
            },
        ],
        "edges": [
            ("opt", "alt", None, {"dash": True}),
            ("hold", "apr", None),
        ],
        "notes": ["No language model is in the decision path. Forecasting is advisory only."],
    },
}

if __name__ == "__main__":
    write_all(DIAGRAMS, OUT)
