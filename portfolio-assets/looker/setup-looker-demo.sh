#!/bin/bash
# Looker portfolio screenshot 用の使い捨てデモデータを再生成する。
# /Users/rebui/looker-demo を record フォルダとして使う（実際の個人記録ではない）。
set -euo pipefail

DEMO=/Users/rebui/looker-demo
rm -rf "$DEMO"
mkdir -p "$DEMO/screen capture"
cd "$DEMO"

echo x > "Screenshot 2026-11-20 at 10.30.00.png"
echo x > "design-mockup-final.png"
echo x > "screen-recording-2026-11-21.mov"
echo x > "voice memo 2026-11-22.m4a"
echo x > "Screenshot 2025-09-14 at 18.05.12.png"
echo x > "screen capture/20261118143000_screen-capture.png"

touch -t 202611201030.00 "Screenshot 2026-11-20 at 10.30.00.png"
touch -t 202611211900.00 "design-mockup-final.png"
touch -t 202611211430.00 "screen-recording-2026-11-21.mov"
touch -t 202611221015.00 "voice memo 2026-11-22.m4a"
touch -t 202509141805.12 "Screenshot 2025-09-14 at 18.05.12.png"
touch -t 202611181430.00 "screen capture/20261118143000_screen-capture.png"
