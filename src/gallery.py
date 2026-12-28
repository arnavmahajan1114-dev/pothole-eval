"""Write outputs/mistakes.html: the model's worst mistakes with their images."""
import base64
import html

from common import OUT, ROOT, load

df = load()
parts = ["<!doctype html><meta charset=utf-8><title>Worst mistakes</title><style>body{font-family:sans-serif}"
         "figure{display:inline-block;margin:6px;width:200px;vertical-align:top;font-size:12px}"
         "img{width:200px;image-rendering:pixelated}</style>"]
for title, truth, wrong, worst_first in (("Missed potholes", "pothole", df.pothole_score < 0.5, True),
                                         ("False alarms", "no_pothole", df.pothole_score >= 0.5, False)):
    rows = df[(df.true_label == truth) & wrong].sort_values("pothole_score", ascending=worst_first)
    parts.append(f"<h2>{title} (reviewed labels, threshold 0.5): {len(rows)}</h2>")
    for r in rows.itertuples():
        b64 = base64.b64encode((ROOT / "data" / "images" / r.file_name).read_bytes()).decode()
        note = " <b>audit disagrees with label</b>" if r.audit_label != r.true_label else ""
        parts.append(f"<figure><img src='data:image/jpeg;base64,{b64}' alt=''><figcaption>"
                     f"{html.escape(r.image_id)}, score {r.pothole_score:.2f}, {r.annotator}, {r.drone_id}, "
                     f"{r.capture_time}{note}</figcaption></figure>")
(OUT / "mistakes.html").write_text("\n".join(parts), encoding="utf-8")
print("wrote", OUT / "mistakes.html")
