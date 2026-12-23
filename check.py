#!/usr/bin/env python3
"""Checks the themes in themes/ the way iSekur reads them, and keeps index.json and the README table in step.

  python3 check.py          check everything (a pull request runs this; exit 1 on any error). A missing or old sha256 and a
                            missing "added" date are only notes: a pull request made on the GitHub website can't work them out
  python3 check.py --fix    write each theme's sha256 (and a missing "added" date) into index.json and refresh the table in README.md.
                            "old_sha256" gets the checksums of the theme's earlier versions, from git: by them iSekur tells an
                            installed copy that is out of date (it offers the update) from one its owner edited (left alone)
                            (main runs this after every merge and commits the result)
"""
import datetime, glob, hashlib, json, os, re, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
THEMES = os.path.join(HERE, "themes")
MAX_BYTES = 16 * 1024
SECTIONS = {"colors", "nicks", "layout", "formats"}
ELEMENTS = set("""default topic tabbar tab_active tab_server tab_home tab_msg tab_hilight tab_data tab_quiet tab_quiet_act
status status_hi status_info status_ok status_warn status_high status_crit status_bat input input_prompt set_key set_value
timestamp separator nicklist nicklist_title nicklist_border nicklist_op nicklist_voice msg_self event_marker event_marker_mid nick_bracket nick_bracket_self marker day hilight note
hilight_text hilight_line hilight_bar join join_text part part_text self_text quit notice action info event error menu menu_border menu_sel link plugin""".split())
ATTRS = {"bold", "italic", "underline", "reverse", "dim"}
NAMES = {"black", "red", "green", "yellow", "blue", "magenta", "cyan", "white", "grey", "gray", "orange", "pink", "purple", "brightwhite"}
LAYOUT_VALUES = {  # key -> allowed values (None: any text, "int": a whole number, "px": a whole number 0-24)
    "nicklist": {"on", "off"}, "nicklist_groups": {"on", "off"}, "tabbar": {"on", "off"}, "topicbar": {"on", "off"}, "nicklist_width": "int", "tab_bar_width": "int", "nick_width": "int",
    "nick_brackets": None, "event_marker": None, "separator": None, "timestamp": None, "font": None,
    "window": {"mac", "win95"}, "mirc_colors": {"on", "off"},
    "tab_bar_position": {"top", "left", "right"}, "font_size": "fs", "crt": {"on", "off"}, "frame_radius": "px", "frame_gap": "px", "frame_shadow": {"on", "off"},
}
# the shipped themes (installed with iSekur); a theme here can't take their name
SHIPPED = set("""ayu ayu-light catppuccin-latte catppuccin-mocha contrast-dark contrast-light dawn dayfox default dracula dusk ember
everforest everforest-light fog github-dark github-light gruvbox gruvbox-light kanagawa kanagawa-lotus light-owl material
material-lighter midnight mirc mirc-dark mono mono-light moss neon night-owl nightfox nocolor nord nord-light one-light onedark
paper rose-pine rose-pine-dawn sage solarized solarized-light tokyonight tokyonight-day""".split())


def rgb(s):
    """The loader's parse_color, as a tuple or None (default). Raises ValueError for anything it would not read."""
    if s == "default":
        return None
    if re.fullmatch(r"#[0-9a-fA-F]{6}", s):
        return tuple(int(s[i:i + 2], 16) for i in (1, 3, 5))
    if re.fullmatch(r"\d{1,3}", s) and int(s) <= 255:
        return None  # 0-255 (xterm): fine, no contrast check
    if s in NAMES:
        return None
    raise ValueError(f"'{s}' is not a color (#rrggbb, 0-255, a name like red, or default)")


def lum(c):
    def ch(v):
        v /= 255
        return v / 12.92 if v <= 0.03928 else ((v + 0.055) / 1.055) ** 2.4
    r, g, b = c
    return 0.2126 * ch(r) + 0.7152 * ch(g) + 0.0722 * ch(b)


def ratio(a, b):
    la, lb = sorted((lum(a), lum(b)), reverse=True)
    return (la + 0.05) / (lb + 0.05)


def parse_ini(text):
    """Same rules as iSekur's ini_parse: # or ; lines are comments, ' ;' ends a value."""
    sec, out = None, {}
    for n, raw in enumerate(text.splitlines(), 1):
        line = raw.strip()
        if not line or line[0] in "#;":
            continue
        if line.startswith("["):
            if not line.endswith("]"):
                raise ValueError(f"line {n}: section name needs a closing ]")
            sec = line[1:-1].strip()
            out.setdefault(sec, {})
            continue
        if "=" not in line:
            raise ValueError(f"line {n}: expected key = value")
        if sec is None:
            raise ValueError(f"line {n}: key outside a [section]")
        k, _, v = line.partition("=")
        v = re.split(r"\s;", v, maxsplit=1)[0].strip() if re.search(r"\s;", v) else v.strip()
        out[sec][k.strip()] = (v, n)
    return out


def check_theme(path):
    errs, warns = [], []
    name = os.path.basename(path)[:-6]
    data = open(path, "rb").read()
    if len(data) > MAX_BYTES:
        return [f"larger than {MAX_BYTES // 1024} KB"], []
    if not re.fullmatch(r"[a-z0-9][a-z0-9-]{1,39}", name):
        errs.append("file name: lowercase letters, digits and dashes only, 2 to 40 characters")
    if name in SHIPPED:
        errs.append(f"'{name}' is a name iSekur ships; choose another")
    try:
        ini = parse_ini(data.decode("utf-8"))
    except (UnicodeDecodeError, ValueError) as e:
        return errs + [str(e)], warns
    for sec in ini:
        if sec not in SECTIONS:
            errs.append(f"unknown section [{sec}] (use colors, nicks, layout)")
    colors = ini.get("colors", {})
    fg_bg = {}
    if not colors:
        errs.append("no [colors] section")
    for k, (v, n) in colors.items():
        if k not in ELEMENTS:
            errs.append(f"line {n}: [colors] {k} is not a key iSekur reads")
            continue
        cols, bad = [], []
        for tok in v.split():
            if tok in ATTRS:
                continue
            try:
                cols.append((tok, rgb(tok)))
            except ValueError as e:
                bad.append(f"line {n}: [colors] {k}: {e}")
        errs += bad
        if len(cols) > 2:
            errs.append(f"line {n}: [colors] {k}: at most two colors (text and background), then attributes")
        if not bad and cols:
            fg_bg[k] = (cols[0][1], cols[1][1] if len(cols) > 1 else None)
    if "default" not in colors:
        errs.append("[colors] default is required (the text every other element falls back to)")
    if "default" in fg_bg:
        fg, bg = fg_bg["default"]
        if fg is not None and bg is not None:
            r = ratio(fg, bg)
            if r < 4.5:
                errs.append(f"[colors] default text on its background is {r:.1f}:1, needs 4.5:1 to read")
    for tok in ini.get("nicks", {}).get("palette", ("", 0))[0].split():
        try:
            rgb(tok)
        except ValueError as e:
            errs.append(f"[nicks] palette: {e}")
    pal = ini.get("nicks", {}).get("palette", ("", 0))[0].split()
    if len(pal) > 16:
        errs.append("[nicks] palette: at most 16 colors")
    # iSekur's theme_check: replays, logs and the webchat's folding tell join and topic lines by how they start
    for k, (v, n) in ini.get("formats", {}).items():
        if k == "join" and not (v.startswith("$nick ") and " has joined " in v):
            errs.append(f'line {n}: [formats] join must be "$nick ... has joined ..."')
        elif k == "topic" and not v.startswith(("Topic: ", "Topic (")):
            errs.append(f'line {n}: [formats] topic must start with "Topic: " or "Topic ("')
        elif k not in ("join", "topic", "topic_set", "created", "status", "prompt", "whois"):
            errs.append(f"line {n}: [formats] {k} is not a key iSekur reads")
    for k, (v, n) in ini.get("layout", {}).items():
        if k not in LAYOUT_VALUES:
            errs.append(f"line {n}: [layout] {k} is not a key iSekur reads")
            continue
        allowed = LAYOUT_VALUES[k]
        if allowed == "int":
            if not re.fullmatch(r"\d{1,3}", v):
                errs.append(f"line {n}: [layout] {k} must be a whole number")
        elif allowed == "fs":
            if not re.fullmatch(r"\d{1,2}", v) or not 8 <= int(v) <= 40:
                errs.append(f"line {n}: [layout] {k} must be a whole number from 8 to 40")
        elif allowed == "px":
            if not re.fullmatch(r"\d{1,2}", v) or int(v) > 24:
                errs.append(f"line {n}: [layout] {k} must be a whole number from 0 to 24")
        elif allowed and v not in allowed:
            errs.append(f"line {n}: [layout] {k} must be one of {', '.join(sorted(allowed))}")
    return errs, warns


def added_on(path):
    """The day the file entered this repo (its first commit); today for one not committed yet."""
    log = subprocess.run(["git", "-C", HERE, "log", "--diff-filter=A", "--format=%as", "--", path], capture_output=True, text=True).stdout.split()
    return log[-1] if log else datetime.date.today().isoformat()


def old_shas(path, entry, sha):
    """The checksums of the earlier versions of a theme: those listed already (a clone without history keeps them) and git's."""
    rel = os.path.relpath(path, HERE)
    git = lambda *a: subprocess.run(["git", "-C", HERE, *a], capture_output=True).stdout
    old = entry.get("old_sha256", "").split()
    for commit in reversed(git("log", "--format=%H", "--", rel).decode().split()):
        body = git("show", f"{commit}:{rel}")
        if body:
            old.append(hashlib.sha256(body).hexdigest())
    return " ".join(dict.fromkeys(h for h in old if h != sha))


def check_entry(e):
    """The details iSekur's /theme picker shows."""
    errs = [f"index.json: {f} is empty" for f in ("author", "description") if not e.get(f)]
    if len(e.get("description", "")) > 140:
        errs.append("index.json: description over 140 characters")
    # an empty optional field counts as left out: people editing on the website blank the fields they skip
    if e.get("github") and not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9-]{0,38}", e["github"]):
        errs.append("index.json: github is a user name, without @ or a link")
    if len(e.get("contact", "")) > 100:
        errs.append("index.json: contact over 100 characters")
    if e.get("added") and not re.fullmatch(r"\d{4}-\d\d-\d\d", e["added"]):
        errs.append("index.json: added must be a date, YYYY-MM-DD (python3 check.py --fix fills it)")
    if not re.fullmatch(r"([0-9a-f]{64}( [0-9a-f]{64})*)?", e.get("old_sha256", "")):
        errs.append("index.json: old_sha256 is filled in by python3 check.py --fix: leave it out")
    return errs


def load_index():
    with open(os.path.join(HERE, "index.json"), encoding="utf-8") as f:
        return json.load(f)


def main():
    fix = "--fix" in sys.argv
    files = sorted(glob.glob(os.path.join(THEMES, "*.theme")))
    index = load_index()
    by_file = {e["name"]: e for e in index}
    failed = False
    later = []  # what --fix fills in after the merge
    for path in files:
        name = os.path.basename(path)[:-6]
        errs, _ = check_theme(path)
        entry = by_file.get(name)
        if entry is None:
            errs.append("not listed in index.json (add an entry)")
        else:
            if fix and not entry.get("added"):
                entry["added"] = added_on(path)
            if not entry.get("added"):
                later.append(f"{name}.theme: the added date")
            errs += check_entry(entry)
            sha = hashlib.sha256(open(path, "rb").read()).hexdigest()
            if entry.get("sha256") != sha:
                if fix:
                    entry["sha256"] = sha
                else:
                    later.append(f"{name}.theme: the sha256")
            if fix:
                old = old_shas(path, entry, sha)
                if old:
                    entry["old_sha256"] = old
                else:
                    entry.pop("old_sha256", None)
        for e in errs:
            print(f"{name}.theme: {e}")
        failed |= bool(errs)
    for e in index:
        if not os.path.exists(os.path.join(THEMES, e["name"] + ".theme")):
            print(f"index.json: {e['name']} has no themes/{e['name']}.theme")
            failed = True
    if fix:
        index.sort(key=lambda e: e["name"])
        with open(os.path.join(HERE, "index.json"), "w", encoding="utf-8") as f:
            json.dump(index, f, indent=2, ensure_ascii=False)
            f.write("\n")
        refresh_readme(index)
        print("index.json and README.md updated")
        return 0 if not failed else 1
    for n in later:
        print(f"note: {n} is filled in after the merge (or now, with python3 check.py --fix)")
    print(f"{len(files)} themes checked" + ("" if not failed else ": errors above"))
    return 1 if failed else 0


def refresh_readme(index):
    path = os.path.join(HERE, "README.md")
    text = open(path, encoding="utf-8").read()
    rows = ["| Theme | Author | What it looks like | Install |", "|---|---|---|---|"]
    for e in index:
        png = f"screenshots/{e['name']}.png"  # a thumbnail; a click opens the full picture
        shot = f'<br><a href="{png}"><img src="{png}" alt="{e["name"]}" width="240"></a>' if os.path.exists(os.path.join(HERE, png)) else ""
        rows.append(f"| **{e['name']}** | {e['author']} | {e['description'].replace('<', '&lt;') + shot} | [.theme](themes/{e['name']}.theme) |")
    block = "<!-- themes:start -->\n" + "\n".join(rows) + "\n<!-- themes:end -->"
    text = re.sub(r"<!-- themes:start -->.*<!-- themes:end -->", lambda m: block, text, flags=re.S)
    open(path, "w", encoding="utf-8").write(text)


if __name__ == "__main__":
    sys.exit(main())
