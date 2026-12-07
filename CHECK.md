# CHECK — ai-video-formula (u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804)

## Yang dites
- `python3 main.py` lokal di entry dir: exit 0, menulis `entry.txt`.
- Gate: `entry.txt` UTF-8, 999 karakter (batas 1–1000), bukan whitespace saja.
- Tes gaya grader: salinan `main.py` di dir read-only (file 444, dir 555),
  dijalankan sebagai `nobody` dari cwd `/` dengan
  `MAKEFUN_OUTPUT_DIR=<out>`, dua kali ke out dir berbeda.
- Mode file hasil: 0644.
- `LICENSE` baris pertama `SPDX-License-Identifier: MIT`.
- `README.md` membawa 3 live badge make.fun (competition + rank + reward)
  yang masing-masing link ke halaman bounty.
- `.makefun/freshness.json`: 287 byte, beacon drand quicknet round 34607035,
  key kanonik tanpa spasi + satu trailing LF.
- Git: root commit hanya `.makefun/freshness.json`, commit kedua semua file.

## Hasil
- Lokal: exit 0, 999 karakter, UTF-8, non-whitespace.
- Grader-style run 1: exit 0; run 2: exit 0; `cmp` kedua `entry.txt`:
  IDENTICAL (byte-identical).
- Mode hasil: 0644.
- LICENSE, README badges, freshness.json (287 byte), git dua commit:
  semua OK.
- HEAD: 3c7549fa961c9a44facfdf2bd74c9a25f00a8d86 (sebelum CHECK.md;
  CHECK.md ditambah pada commit berikutnya).
