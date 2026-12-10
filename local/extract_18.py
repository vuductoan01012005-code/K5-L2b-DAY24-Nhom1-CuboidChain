#!/usr/bin/env python3
"""Extract 18 distinct frames from Data-VF to local/frames_18/ (gitignored)."""
import csv
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "Data-VF"
OUT = ROOT / "local" / "frames_18"
FRAMES_TXT = ROOT / "local" / "frames.txt"
CAMS = ["cam01", "cam03", "cam05", "cam06", "cam07", "cam08", "cam09"]

# 1) Build timestamp -> sSSfII map from lidar ordering per sequence
seqs = sorted(p for p in DATA.glob("sequence_*") if p.is_dir())
mapping = {}  # timestamp -> (seq_name, code, seq_dir)
for seq_dir in seqs:
    seq_num = seq_dir.name.split("_")[1]
    bins = sorted(p.stem for p in (seq_dir / "lidar").glob("*.bin"))
    for idx, ts in enumerate(bins):
        # timestamps unique across sequences here; assert no clash
        if ts in mapping:
            raise SystemExit(f"timestamp trùng lặp: {ts}")
        mapping[ts] = (seq_dir.name, f"s{seq_num}f{idx:02d}", seq_dir)

# 2) Read assigned timestamps (coach list), keep order, dedupe, take 18
raw = FRAMES_TXT.read_text(encoding="utf-8-sig").split()
seen, ordered = set(), []
for t in raw:
    t = t.strip()
    if t and t not in seen:
        seen.add(t)
        ordered.append(t)
print(f"frames.txt: {len(raw)} tokens, {len(ordered)} distinct timestamps")
missing = [t for t in ordered if t not in mapping]
if missing:
    raise SystemExit(f"Thiếu trong Data-VF: {missing}")
selected = ordered[:18]
codes = [(t, mapping[t][1], mapping[t][2], mapping[t][0]) for t in selected]
assert len(set(c[1] for c in codes)) == 18, "18 mã frame phải khác nhau"
print("18 frame đã chọn:")
for t, code, _, seq in codes:
    print(f"  {code}  {seq}  {t}")

# 3) Copy per-frame folder with lidar .bin + 7 camera .jpg
if OUT.exists():
    shutil.rmtree(OUT)
rows = []
for t, code, seq_dir, seq_name in codes:
    dest = OUT / code
    dest.mkdir(parents=True, exist_ok=True)
    bin_src = seq_dir / "lidar" / f"{t}.bin"
    assert bin_src.is_file(), bin_src
    shutil.copy2(bin_src, dest / f"{code}_{t}.bin")
    cam_copies = []
    for cam in CAMS:
        jpg_src = seq_dir / "cameras" / cam / f"{t}.jpg"
        assert jpg_src.is_file(), jpg_src
        canon = dest / f"{code}_{t}_{cam}.jpg"
        shutil.copy2(jpg_src, canon)
        cam_copies.append(str(canon.relative_to(ROOT)))
    rows.append({
        "frame": code,
        "sequence": seq_name,
        "timestamp": t,
        "lidar": str((dest / f"{code}_{t}.bin").relative_to(ROOT)),
        "cameras_jpg": "; ".join(cam_copies),
        "source_seq": str(seq_dir.relative_to(ROOT)),
    })

# 4) Manifest + frames list for session.py (one code per line)
with (OUT / "manifest.csv").open("w", newline="", encoding="utf-8") as fh:
    w = csv.DictWriter(fh, fieldnames=["frame", "sequence", "timestamp", "lidar", "cameras_jpg", "source_seq"])
    w.writeheader()
    w.writerows(rows)
(OUT / "frames_18.txt").write_text("\n".join(c[1] for c in codes) + "\n", encoding="utf-8")
(OUT / "timestamps_18.txt").write_text("\n".join(c[0] for c in codes) + "\n", encoding="utf-8")
print(f"\nĐã chép {len(codes)} folder vào {OUT}")
print(f"Manifest: {OUT / 'manifest.csv'}")
print("Dùng làm đầu vào session.py:")
print("  python scripts/session.py local/frames_18/frames_18.txt TA TB TC --out local/schedule.csv")
