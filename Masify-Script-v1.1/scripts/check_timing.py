#!/usr/bin/env python3
"""
Masify-Script Timing & Word-Count Auditor
-----------------------------------------
Kiem tra tu dong ty le nen tu (-25% / -30%), bung so thanh chu doc thuc te
va canh bao tran khung hinh theo dinh muc giong ElevenLabs (Ciro & giong chuan).

Cach dung:
    python scripts/check_timing.py jobs/example_intake_4levels/scenes_audit.json
"""

import json
import re
import sys
from pathlib import Path

SPEED_CIRO_CPS = 15.0    # Giong nam nhanh (Ciro - ElevenLabs)
SPEED_CIRO_WPS = 2.506
SPEED_STD_CPS = 13.27    # Giong nu / bac si diem dam
SPEED_STD_WPS = 2.31

NUMBER_EXPANSIONS = {
    "10": "diez",
    "12": "doce",
    "15": "quince",
    "30": "treinta",
    "42": "cuarenta y dos",
    "45": "cuarenta y cinco",
    "50%": "cincuenta por ciento",
    "50": "cincuenta",
    "52%": "cincuenta y dos por ciento",
    "54": "cincuenta y cuatro",
    "60%": "sesenta por ciento",
    "60": "sesenta",
    "80%": "ochenta por ciento",
    "100": "cien",
    "128": "ciento veintiocho",
    "432": "cuatrocientos treinta y dos",
    "528": "quinientos veintiocho",
    "1943": "mil novecientos cuarenta y tres",
    "2020": "dos mil veinte",
    "10.000": "diez mil",
    "CPAP": "ce pap",
    "Hz": "hercios",
}


def expand_spoken(text: str, custom_map: dict | None = None) -> str:
    merged = dict(NUMBER_EXPANSIONS)
    if custom_map:
        merged.update(custom_map)
    out = text
    for key in sorted(merged.keys(), key=len, reverse=True):
        out = re.sub(rf"(?<!\w){re.escape(key)}(?!\w)", merged[key], out)
    return out


def audit_scenes(data: dict) -> int:
    video_duration = float(data.get("video_duration", 0))
    scenes = data.get("scenes", [])
    custom_map = data.get("custom_expansions", {})
    keep_audio = data.get("keep_original_audio", [])

    if not scenes:
        print("Khong tim thay danh sach 'scenes' trong file JSON.")
        return 1

    tot_orig = sum(len(s["orig"].split()) for s in scenes)
    tot_es = sum(len(s["es"].split()) for s in scenes)
    tot_speech_dur = sum(float(s["dur"]) for s in scenes)
    tot_sfx_dur = sum(float(end) - float(start) for start, end in keep_audio)

    orig_wpm = tot_orig / (tot_speech_dur / 60.0) if tot_speech_dur > 0 else 0
    reduction_pct = (1 - tot_es / tot_orig) * 100 if tot_orig > 0 else 0

    full_es = " ".join(s["es"] for s in scenes)
    full_spk = expand_spoken(full_es, custom_map)
    spk_words = len(full_spk.split())
    spk_chars = len(full_spk)

    est_ciro_c = spk_chars / SPEED_CIRO_CPS
    est_ciro_w = spk_words / SPEED_CIRO_WPS
    est_std_c = spk_chars / SPEED_STD_CPS
    est_std_w = spk_words / SPEED_STD_WPS

    rule_rec = "-30% (Fast / UGC)" if orig_wpm >= 195 else "-25% (Normal / Calm)"

    print("=" * 78)
    print(f"JOB: {data.get('job_name', 'Untitled')}")
    print(f"Video duration: {video_duration:.2f}s | Active speech: {tot_speech_dur:.1f}s | Kept SFX: {tot_sfx_dur:.1f}s")
    print(f"Original script: {tot_orig} words ({orig_wpm:.1f} WPM) -> Recommended rule: {rule_rec}")
    print(f"Spanish script:  {tot_es} written words ({-reduction_pct:+.1f}%) | {spk_words} spoken words | {spk_chars} spoken chars")
    print(f"Est. Ciro (15.0 c/s): {est_ciro_c:.1f}s (by words: {est_ciro_w:.1f}s)")
    print(f"Est. Std  (13.3 c/s): {est_std_c:.1f}s (by words: {est_std_w:.1f}s)")
    print("=" * 78)

    cum_target = 0.0
    cum_ciro = 0.0
    warnings = 0

    for s in scenes:
        dur = float(s["dur"])
        ow = len(s["orig"].split())
        sw = len(s["es"].split())
        spk = expand_spoken(s["es"], custom_map)
        t_ciro = len(spk) / SPEED_CIRO_CPS
        t_std = len(spk) / SPEED_STD_CPS
        cum_target += dur
        cum_ciro += t_ciro
        flag = ""
        if t_ciro > dur + 0.8:
            flag = "  <-- TIGHT/OVER"
            warnings += 1
        print(
            f"{s['ts']:<18} ({dur:4.1f}s): {ow:2d}w -> {sw:2d}w "
            f"({len(spk):3d}c | Ciro:{t_ciro:4.1f}s Std:{t_std:4.1f}s) "
            f"| Cum:{cum_ciro:5.1f}s/{cum_target:5.1f}s{flag}"
        )

    print("-" * 78)
    if warnings == 0:
        print("RESULT: PASS — Khong co phan canh nao vuot nguong +0.8s (theo toc do Ciro).")
    else:
        print(f"RESULT: REVIEW — Co {warnings} phan canh hoi cang, can rut gon them tu dem.")
    return 0


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Cach dung: python scripts/check_timing.py <duong_dan_file_scenes.json>")
        sys.exit(1)
    json_path = Path(sys.argv[1])
    with json_path.open("r", encoding="utf-8") as f:
        payload = json.load(f)
    sys.exit(audit_scenes(payload))
