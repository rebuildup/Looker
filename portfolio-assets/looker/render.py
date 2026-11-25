#!/usr/bin/env python3
"""Convert a `script(1)` typescript (ANSI colors) into a terminal-window HTML page."""
import html
import re
import sys

SGR_FG = {
    30: "#ff5f56", 31: "#ff5f56", 32: "#28cd41", 33: "#f0b429",
    34: "#009af2", 35: "#bf5fff", 36: "#39c5cf", 37: "#c9d1d9",
    90: "#6e7681", 91: "#ff7b72", 92: "#3fb950", 93: "#d29922",
    94: "#58a6ff", 95: "#bc8cff", 96: "#39c5cf", 97: "#f0f6fc",
}
SGR_BG = {
    40: "#484f58", 41: "#ff5f56", 42: "#28cd41", 43: "#f0b429",
    44: "#009af2", 45: "#bf5fff", 46: "#39c5cf", 47: "#c9d1d9",
    100: "#6e7681", 101: "#ff7b72", 102: "#3fb950", 103: "#d29922",
    104: "#58a6ff", 105: "#bc8cff", 106: "#39c5cf", 107: "#f0f6fc",
}

def clean_typescript(data: bytes) -> str:
    # Drop leading control bytes emitted by script(1) startup (e.g. \x04\x08\x08).
    text = data.decode("utf-8", errors="replace")
    # cut leading control bytes before first ESC or first printable char
    idx_esc = text.find("\x1b[")
    idx_txt = -1
    for i, ch in enumerate(text):
        if ch == "\x1b":
            break
        if ord(ch) >= 0x20 and ch not in "\x04\x08\x0e\x0f":
            idx_txt = i
            break
    candidates = [i for i in (idx_esc, idx_txt) if i > 0]
    start = min(candidates) if candidates else 0
    if start > 0:
        text = text[start:]
    text = text.replace("\r\n", "\n").replace("\r", "\n")
    return text

def render(text: str) -> str:
    out = []
    style = {"fg": None, "bg": None, "bold": False}

    def css():
        parts = []
        if style["fg"]:
            parts.append(f"color:{style['fg']}")
        if style["bg"]:
            parts.append(f"background:{style['bg']}")
        if style["bold"]:
            parts.append("font-weight:600")
        return ";".join(parts)

    def flush():
        s = css()
        if s:
            out.append(f'<span style="{s}">')
        return bool(s)

    open_span = False
    i = 0
    buf = []

    def emit_char(ch):
        nonlocal open_span
        buf.append(html.escape(ch))

    def close_buf():
        nonlocal open_span
        if buf:
            inner = "".join(buf)
            buf.clear()
            if open_span:
                out.append(inner + "</span>")
                open_span = False
            else:
                out.append(inner)

    while i < len(text):
        ch = text[i]
        if ch == "\x1b" and i + 1 < len(text) and text[i + 1] == "[":
            close_buf()
            j = i + 2
            while j < len(text) and not ("@" <= text[j] <= "~"):
                j += 1
            params = text[i + 2 : j]
            i = j + 1
            for p in params.split(";"):
                if p == "":
                    p = "0"
                try:
                    n = int(p)
                except ValueError:
                    continue
                if n == 0:
                    style = {"fg": None, "bg": None, "bold": False}
                elif n == 1:
                    style["bold"] = True
                elif n == 22:
                    style["bold"] = False
                elif n in SGR_FG:
                    style["fg"] = SGR_FG[n]
                elif n in SGR_BG:
                    style["bg"] = SGR_BG[n]
            continue
        if ch == "\x07" or (ord(ch) < 0x20 and ch not in "\n\t"):
            i += 1
            continue
        emit_char(ch)
        # open span lazily on next emit? simpler: open now if style set and buf empty
        if not open_span and css():
            out.append(f'<span style="{css()}">')
            open_span = True
        i += 1
    close_buf()
    return "".join(out)

def main():
    typescript, prompt, out_html, title = sys.argv[1:5]
    text = clean_typescript(open(typescript, "rb").read())
    body = render(text)
    prompt_html = html.escape(prompt)
    page = f"""<!DOCTYPE html>
<html><head><meta charset="utf-8"><style>
  * {{ margin:0; padding:0; box-sizing:border-box; }}
  body {{ background:#1c1c1e; display:flex; justify-content:center; padding:48px 24px;
         font-family:-apple-system,"Helvetica Neue",sans-serif; }}
  .window {{ width:1360px; background:#0d1117; border-radius:12px; overflow:hidden;
             box-shadow:0 24px 80px rgba(0,0,0,.55); border:1px solid #30363d; }}
  .titlebar {{ height:38px; background:#1f2428; display:flex; align-items:center;
               padding:0 14px; gap:8px; border-bottom:1px solid #000; }}
  .dot {{ width:12px; height:12px; border-radius:50%; }}
  .r {{ background:#ff5f57; }} .y {{ background:#febc2e; }} .g {{ background:#28c840; }}
  .title {{ margin-left:10px; color:#aab2b8; font-size:13px; }}
  .term {{ padding:20px 22px 24px; }}
  pre {{ font-family:"SF Mono",Menlo,Monaco,monospace; font-size:13.5px; line-height:1.5;
        color:#c9d1d9; white-space:pre; }}
  .prompt {{ color:#7ee787; }}
</style></head><body>
<div class="window">
  <div class="titlebar">
    <span class="dot r"></span><span class="dot y"></span><span class="dot g"></span>
    <span class="title">{html.escape(title)}</span>
  </div>
  <div class="term"><pre><span class="prompt">$</span> {prompt_html}
{body}</pre></div>
</div>
</body></html>"""
    open(out_html, "w").write(page)
    print("wrote", out_html)

if __name__ == "__main__":
    main()
