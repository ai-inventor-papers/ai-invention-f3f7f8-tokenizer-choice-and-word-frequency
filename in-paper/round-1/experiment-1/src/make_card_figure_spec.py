#!/usr/bin/env python3
"""Write card/card_spec.json (slide forest plot) from results/method_out.json.
Render with: python3 <aii-data-fig-gen>/scripts/chart_gen.py --spec card/card_spec.json --out card/figure
"""
import json
from pathlib import Path

WS = Path(__file__).resolve().parent


def main() -> None:
    d = json.loads((WS / "method_out.json").read_text(encoding="utf-8"))
    cats, vals, errs = [], [], []
    for V, name in [("8000", "8,000 pieces"), ("16000", "16,000 pieces")]:
        b = d["results_by_vocab"][V]["contrasts"]["primary_C2_minus_C1"]["band_B"]
        lo, hi = b["ci95"]
        cats.append(f"Unigram minus byte-pair encoding, {name}")
        vals.append(round(b["observed"], 5))
        errs.append(round((hi - lo) / 2, 5))
    spec = {"type": "forest", "null_line": 0.0, "aspect": "16:9", "width_in": 6.5, "font_pt": 14,
            "xlabel": "Difference in rank correlation",
            "categories": cats, "series": [{"label": "Difference", "values": vals, "errors": errs}]}
    (WS / "card" / "card_spec.json").write_text(json.dumps(spec, indent=2), encoding="utf-8")


if __name__ == "__main__":
    main()
