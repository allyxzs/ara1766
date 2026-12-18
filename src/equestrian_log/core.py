"""Equestrian core: gait mix, weekly load points and care checklist."""
DEMO = {"walk_min": 20, "trot_min": 18, "canter_min": 6, "sessions_week": 4, "care_done": 7, "rest_days": 2}
def _clamp(v, lo, hi): return max(lo, min(hi, float(v)))
def analyze(data):
    d = {**DEMO, **(data or {})}
    walk = _clamp(d["walk_min"], 0, 180); trot = _clamp(d["trot_min"], 0, 180); canter = _clamp(d["canter_min"], 0, 180)
    sessions = _clamp(d["sessions_week"], 0, 7); care = _clamp(d["care_done"], 0, 8); rest = _clamp(d["rest_days"], 0, 7)
    session_min = walk + trot + canter
    weekly_min = session_min * sessions
    load_week = (walk + 2 * trot + 3 * canter) * sessions
    care_pct = care / 8 * 100
    share = lambda v: (v / session_min * 100) if session_min else 0.0
    max_share = max(share(walk), share(trot), share(canter)) / 100
    balance = care_pct * 0.4 + max(0.0, 30 - 10 * abs(rest - 2)) + 30 * (1 - max_share)
    if load_week > 420 and rest < 2: rec = "more_rest"
    elif care < 6: rec = "more_care"
    elif trot + canter < walk * 0.5: rec = "build_base"
    else: rec = "balanced"
    return {
        "metrics": [{"k": "weekly_min", "v": f"{weekly_min:.0f} min"}, {"k": "load_week", "v": f"{load_week:.0f}"},
                    {"k": "care_pct", "v": f"{care_pct:.0f}%"}, {"k": "balance", "v": f"{balance:.0f}"}],
        "rows": [{"k": "session_min", "v": f"{session_min:.0f} min"}, {"k": "walk_share", "v": f"{share(walk):.0f}%"},
                 {"k": "trot_share", "v": f"{share(trot):.0f}%"}, {"k": "canter_share", "v": f"{share(canter):.0f}%"},
                 {"k": "recommendation", "v": "@rec_" + rec}],
        "hero": {"values": [walk, trot, canter], "labels": ["Walk", "Trot", "Canter"]},
        "weekly_min": weekly_min, "load_week": load_week, "care_pct": care_pct, "balance": balance,
        "session_min": session_min, "recommendation": rec,
    }
def demo(): return analyze(DEMO)
def grafico_svg():
    r = demo(); vals = r["hero"]["values"]; labels = r["hero"]["labels"]; mx = max(vals + [1])
    bars = ""
    for i, (v, lab) in enumerate(zip(vals, labels)):
        h = 220 * v / mx; x = 110 + i * 190
        bars += f'<rect x="{x}" y="{300-h:.0f}" width="120" height="{h:.0f}" rx="14" fill="#fb923c" opacity="{0.5+0.22*i:.2f}"/>'
        bars += f'<text x="{x+60}" y="332" text-anchor="middle" fill="#e7edf7" font-size="17">{lab}</text>'
        bars += f'<text x="{x+60}" y="{286-h:.0f}" text-anchor="middle" fill="#ffffff" font-size="18" font-weight="bold">{v:.0f} min</text>'
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 720 370">'
            '<rect width="720" height="370" fill="#0a0d14"/>'
            '<text x="40" y="46" fill="#f3f6fb" font-size="24" font-weight="bold">ARA 1766 — gait mix per session</text>'
            + bars + '</svg>\n')
