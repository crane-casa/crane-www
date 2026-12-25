"""Syntax-highlights the code blocks in the pages, at build time.

    python3 tools/highlight.py          # rewrite every page with code blocks (PAGES)
    python3 tools/highlight.py --check  # exit 1 if a page would change

Every <pre><code> block carries data-lang on its <pre> (shell, js, json, toml, zig). Its text is tokenized and
wrapped in spans (.t-kw .t-str .t-num .t-cm .t-fn .t-key .t-fl .t-var .t-op); structural markup the pages use
(.ln and .ln.c lines, .nw wrapping spans, <wbr>) is kept. Running it twice changes nothing: earlier token spans
are unwrapped first. Python 3 standard library only.
"""
import html
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
PAGES = ["index.html", "get-started/index.html", "releases/0.2/index.html", "releases/0.1/index.html"]
TOKEN_CLASSES = ("t-kw", "t-str", "t-num", "t-cm", "t-fn", "t-key", "t-fl", "t-var", "t-op",
                 "kw", "str", "cm")  # the last three are the hand-written classes this tool replaces

# The box label above a block decides its language the first time a block is seen.
LABEL_LANG = [
    (re.compile(r"json", re.I), "json"),
    (re.compile(r"\.toml$", re.I), "toml"),
    (re.compile(r"\.zig", re.I), "zig"),
    (re.compile(r"Playwright|Puppeteer", re.I), "js"),
]

JS_KW = r"const|let|var|await|async|import|from|export|new|return|function|if|else|true|false|null|undefined"
ZIG_KW = r"const|var|try|defer|errdefer|pub|fn|return|if|else|orelse|catch|struct|comptime|true|false|null|undefined"

RULES = {
    "js": [
        ("t-cm", r"//[^\n]*"),
        ("t-str", r"\"(?:\\.|[^\"\\])*\"|'(?:\\.|[^'\\])*'|`(?:\\.|[^`\\])*`"),
        ("t-kw", rf"\b(?:{JS_KW})\b"),
        ("t-num", r"\b\d+(?:\.\d+)?\b"),
        ("t-fn", r"\b[A-Za-z_$][\w$]*(?=\s*\()"),
    ],
    "zig": [
        ("t-cm", r"//[^\n]*"),
        ("t-str", r"\"(?:\\.|[^\"\\])*\""),
        ("t-fn", r"@[A-Za-z_]\w*"),
        ("t-kw", rf"\b(?:{ZIG_KW})\b"),
        ("t-num", r"\b\d+(?:\.\d+)*\b"),
        ("t-key", r"(?<=\.)[A-Za-z_]\w*(?=\s*=)"),
        ("t-fn", r"\b[A-Za-z_]\w*(?=\s*\()"),
    ],
    "json": [
        ("t-key", r"\"(?:\\.|[^\"\\])*\"(?=\s*:)"),
        ("t-str", r"\"(?:\\.|[^\"\\])*\""),
        ("t-num", r"-?\b\d+(?:\.\d+)?\b"),
        ("t-kw", r"\b(?:true|false|null)\b"),
    ],
    "toml": [
        ("t-cm", r"#[^\n]*"),
        ("t-kw", r"^\[[^\]\n]+\]"),
        ("t-key", r"^[A-Za-z_][\w.-]*(?=\s*=)"),
        ("t-str", r"\"(?:\\.|[^\"\\])*\""),
        ("t-num", r"\b\d+\b"),
    ],
    "shell": [
        ("t-cm", r"(?:(?<=\s)|^)#[^\n]*"),
        ("t-str", r"\"(?:\\.|[^\"\\])*\"|'[^']*'"),
        ("t-var", r"\$\([^)]*\)|\$\{[^}]*\}|\$[A-Za-z_]\w*"),
        ("t-fl", r"(?:(?<=\s)|^)--?[A-Za-z][\w-]*(?:=)?"),
        ("t-op", r"\|\||&&|\||>"),
        ("t-key", r"(?:(?<=\s)|^)[A-Za-z_]\w*(?==)"),
    ],
}
COMPILED = {lang: re.compile("|".join(f"(?P<g{i}>{pat})" for i, (_c, pat) in enumerate(rules)), re.M)
            for lang, rules in RULES.items()}

TAG = re.compile(r"(<[^>]+>)")
SPAN_OPEN = re.compile(r'<span class="([^"]*)">')


def unwrap_tokens(code):
    """Remove earlier token spans, keeping their text and every structural span."""
    out, stack = [], []
    for part in TAG.split(code):
        if not part.startswith("<"):
            out.append(part)
            continue
        m = SPAN_OPEN.fullmatch(part)
        if m:
            is_token = m.group(1) in TOKEN_CLASSES
            stack.append(is_token)
            if not is_token:
                out.append(part)
        elif part == "</span>":
            if stack and not stack.pop():
                out.append(part)
        else:
            out.append(part)
    return "".join(out)


def tokenize(lang, text, line_start):
    """Wrap the tokens of one unescaped text run; returns escaped HTML."""
    rules = RULES[lang]
    out, pos = [], 0
    if lang == "shell" and line_start:
        # The first word of a command line is the command.
        m = re.match(r"(\s*)([A-Za-z_./~][\w./~+-]*)(?![\w./~+-]|=)", text)
        if m:
            out.append(html.escape(m.group(1), quote=False))
            out.append(f'<span class="t-fn">{html.escape(m.group(2), quote=False)}</span>')
            pos = m.end()
    for m in COMPILED[lang].finditer(text, pos):
        out.append(html.escape(text[pos:m.start()], quote=False))
        cls = next(rules[i][0] for i in range(len(rules)) if m.group(f"g{i}") is not None)
        tok = m.group(0)
        out.append(f'<span class="{cls}">{html.escape(tok, quote=False)}</span>')
        pos = m.end()
        if lang == "shell" and cls == "t-op" and tok in ("|", "||", "&&"):
            # The word after a pipe is a command too.
            n = re.match(r"(\s*)([A-Za-z_./~][\w./~+-]*)", text[pos:])
            if n:
                out.append(html.escape(n.group(1), quote=False))
                out.append(f'<span class="t-fn">{html.escape(n.group(2), quote=False)}</span>')
                pos += n.end()
    out.append(html.escape(text[pos:], quote=False))
    return "".join(out)


def highlight_code(lang, code):
    code = unwrap_tokens(code)
    out, depth_comment, line_start = [], 0, lang != "shell"
    stack = []
    for part in TAG.split(code):
        if part.startswith("<"):
            m = SPAN_OPEN.fullmatch(part)
            if m:
                classes = m.group(1).split()
                stack.append(classes)
                if "ln" in classes:
                    line_start = True
            elif part == "</span>" and stack:
                stack.pop()
            out.append(part)
            continue
        if not part:
            continue
        in_comment_line = any("ln" in c and "c" in c for c in stack)
        text = html.unescape(part)
        if in_comment_line:
            out.append(html.escape(text, quote=False))
        elif lang == "shell" and not any("ln" in c for c in stack):
            # Shell blocks without .ln lines: treat each text line as a command line.
            lines = text.split("\n")
            out.append("\n".join(tokenize(lang, ln, True) for ln in lines))
        else:
            out.append(tokenize(lang, text, line_start and lang == "shell"))
        line_start = False
    return "".join(out)


BLOCK = re.compile(r'(<span class="what">([^<]*)</span>(?:(?!<pre|<span class="what">).)*?)?<pre(?P<attrs>[^>]*)><code>(?P<code>.*?)</code></pre>', re.S)


def lang_for(label, attrs):
    m = re.search(r'data-lang="([a-z]+)"', attrs or "")
    if m:
        return m.group(1)
    for pat, lang in LABEL_LANG:
        if label and pat.search(label):
            return lang
    return "shell"


def process(page_html):
    def repl(m):
        label, attrs = m.group(2), m.group("attrs") or ""
        lang = lang_for(label, attrs)
        if "data-lang" not in attrs:
            attrs = f'{attrs} data-lang="{lang}"'
        head = m.group(1) or ""
        return f'{head}<pre{attrs}><code>{highlight_code(lang, m.group("code"))}</code></pre>'
    return BLOCK.sub(repl, page_html)


if __name__ == "__main__":
    check = "--check" in sys.argv
    changed = []
    for page in PAGES:
        path = ROOT / page
        before = path.read_text()
        after = process(before)
        if after != before:
            changed.append(page)
            if not check:
                path.write_text(after)
    if check and changed:
        print("would change: " + ", ".join(changed))
        sys.exit(1)
    print(("checked" if check else "highlighted") + ": " + ", ".join(PAGES))
