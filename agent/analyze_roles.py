"""One-off: starter/bench and minutes for every graded pick. Writes data/analysis_roles.csv."""
import csv
from . import store
from .espn import Espn
from .util import get_json, norm, parse_ts

B = "https://site.api.espn.com/apis/site/v2/sports/basketball/nba"


def box_detail(event_id):
    data, _ = get_json(f"{B}/summary?event={event_id}")
    out = {}
    for team in (data or {}).get("boxscore", {}).get("players", []):
        for s in team.get("statistics", [])[:1]:
            keys = s.get("keys", [])
            for a in s.get("athletes", []):
                row = dict(zip(keys, a.get("stats") or []))
                try:
                    mins = float(row.get("minutes", 0) or 0)
                except ValueError:
                    mins = 0.0
                out[norm(a["athlete"]["displayName"])] = {
                    "starter": bool(a.get("starter")), "min": mins, "aid": a["athlete"].get("id")}
    return out


def main():
    espn = Espn()
    picks = [p for p in store.picks() if p["type"] == "single" and p["result"] in ("win", "loss")
             and p["status"] != "withdrawn"]
    boxes, rows = {}, []
    for p in picks:
        eid = p["espn_event_id"]
        if eid not in boxes:
            boxes[eid] = box_detail(eid)
        b = boxes[eid].get(norm(p["player"]))
        if not b:
            continue
        tip = parse_ts(p["tip_utc"])
        prior = [g for g in espn.gamelog(b["aid"]) if g["date"] < tip][:10]
        exp_min = sum(g["min"] for g in prior) / len(prior) if prior else 0
        rows.append({"pick_id": p["pick_id"], "player": p["player"], "stat": p["stat"], "line": p["line"],
                     "odds": p["odds"], "result": p["result"], "actual": p["actual"], "model_p": p["model_p"],
                     "tier": p["tier"], "starter": "Y" if b["starter"] else "N", "min_played": f"{b['min']:.0f}",
                     "exp_min": f"{exp_min:.1f}"})
    with open("data/analysis_roles.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        w.writeheader()
        w.writerows(rows)
    print(f"wrote {len(rows)} of {len(picks)} picks")


if __name__ == "__main__":
    main()
