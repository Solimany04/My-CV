#!/usr/bin/env python3
"""Build and check a tailored CV from a plan file.

  python3 tools/cv.py build applications/<folder>   plan.toml -> cv.tex, cv.pdf + a short report
  python3 tools/cv.py log   applications/<folder>   add the CV to applications/README.md, copy the PDF to project files

The plan picks bullets from base/bank.toml by key, best first. "?key" marks a bullet that may be
dropped (last one first) if the page overflows, so fitting one page needs no manual retries.
"""
import datetime
import pathlib
import re
import shutil
import subprocess
import sys
import tomllib

ROOT = pathlib.Path(__file__).resolve().parent.parent
PDF_OUT = pathlib.Path("/mnt/project-files/cv-applications")
BANNED = ["passionate", "leverag", "utiliz", "spearhead", "cutting-edge", "robust", "seamless",
          "results-driven", "RAVEN", "Amazon"]


def esc(text):
    text = text.replace("\\", r"\textbackslash{}")
    return re.sub(r"([&%$#_{}])", r"\\\1", text)


def ensure_latex():
    if shutil.which("latexmk") and shutil.which("xelatex"):
        return
    print("Installing LaTeX (about 1 minute)...", flush=True)
    sudo = ["sudo"] if shutil.which("sudo") else []
    subprocess.run([*sudo, "apt-get", "update", "-qq"], check=True, capture_output=True)
    subprocess.run([*sudo, "apt-get", "install", "-y", "-qq", "--no-install-recommends", "latexmk",
                    "texlive-latex-base", "texlive-latex-recommended", "texlive-latex-extra",
                    "texlive-fonts-recommended", "texlive-xetex", "fonts-crosextra-carlito", "poppler-utils"], check=True, capture_output=True)


def load(folder):
    bank = tomllib.loads((ROOT / "base/bank.toml").read_text())
    plan = tomllib.loads((folder / "plan.toml").read_text())
    entries = {"Experience": [], "Projects": [], "Education and Training": []}
    for section, key in (("Experience", "experience"), ("Projects", "projects"),
                         ("Education and Training", "education")):
        for item in plan[key]:
            base = bank[item["use"]]
            bullets = []
            for ref in item.get("bullets", []):
                optional, name = ref.startswith("?"), ref.lstrip("?")
                custom = item.get("text", {}).get(name)
                if custom is None and name not in base["b"]:
                    sys.exit(f"Unknown bullet '{name}' in [{item['use']}]. Known: {', '.join(base['b'])}")
                bullets.append({"name": name, "text": custom or base["b"][name], "optional": optional})
            title = item.get("title")
            if title is None and item["use"] in ("eksaudi", "tbarak"):
                title = plan["job_title"]
            merged = {**base, **{k: item[k] for k in ("stack", "org", "dates") if k in item}}
            entries[section].append({**merged, "title": title or base["title"], "bullets": bullets,
                                     "use": item["use"]})
    return plan, entries


def render(plan, entries):
    source = (ROOT / "base/cv.tex").read_text()
    head = source[:source.index("%----------HEADING----------")]
    head = head.replace("pdfsubject={Full-Stack Developer}", "pdfsubject={%s}" % esc(plan["job_title"]))
    head = re.sub(r"pdfkeywords=\{.*?\}", lambda _: "pdfkeywords={%s}" % esc(", ".join(plan["keywords"])), head)
    contact = re.search(r"  \\small \+20.*?(?=\\end\{center\})", source, re.S).group(0)
    out = [head, "\\begin{center}\n  \\textbf{\\LARGE Abdelrhman Sherif Mahmoud} \\\\ \\vspace{4pt}\n",
           "  \\small ", " $|$ ".join(esc(x) for x in plan["headline"]), " \\\\ \\vspace{2pt}\n", contact,
           "\\end{center}\n\n\\section{Summary}\n\\begin{itemize}[leftmargin=0in, label={}]\n  \\small{\\item{",
           esc(plan["summary"]), "}}\n\\end{itemize}\n"]
    for section in plan.get("order", ["Experience", "Projects", "Education and Training"]):
        out.append(f"\n\\section{{{section}}}\n\\resumeSubHeadingListStart\n")
        for e in entries[section]:
            title = esc(e["title"])
            if e["kind"] in ("job", "edu"):
                if e.get("link"):
                    title = r"\lnk{%s}{%s}" % (e["link"], title)
                out.append("\\resumeSubheading\n{%s}{%s}\n{%s}{%s}\n" % (
                    title, e["dates"], esc(e["org"]), e["place"]))
            else:
                title = r"\textbf{%s}" % title
                if e.get("link"):
                    title = r"\lnk{%s}{%s}" % (e["link"], title)
                out.append("\\resumeProjectHeading\n{%s $|$ {\\small %s}}{%s}\n" % (
                    title, esc(e["stack"]), e["dates"]))
            if e["bullets"]:
                out.append("\\resumeItemListStart\n")
                out.extend("\\resumeItem{%s}\n" % esc(b["text"]) for b in e["bullets"])
                out.append("\\resumeItemListEnd\n")
        out.append("\\resumeSubHeadingListEnd\n")
    rows = " \\\\\n    ".join(r"\textbf{%s}{: %s}" % (esc(k), esc(v)) for k, v in plan["skills"].items())
    out.append("\n\\section{Skills}\n\\begin{itemize}[leftmargin=0in, label={}]\n  \\small{\\item{\n    "
               + rows + "\n  }}\n\\end{itemize}\n\n\\end{document}\n")
    return "".join(out)


def compile_tex(folder):
    run = subprocess.run(["latexmk", "-xelatex", "-interaction=nonstopmode", "cv.tex"], cwd=folder,
                         capture_output=True, text=True)
    log = (folder / "cv.log").read_text(errors="replace")
    if run.returncode:
        sys.exit("LaTeX failed:\n" + "\n".join(re.findall(r"^!.*(?:\n.*){0,3}", log, re.M)[:3]))
    pages = int(re.search(r"Output written on cv\.(?:pdf|xdv) \((\d+) page", log).group(1))
    overfull = [float(x) for x in re.findall(r"Overfull \\hbox \(([\d.]+)pt", log)]
    return pages, [x for x in overfull if x > 2]


def text_lines(pdf):
    """(page, x0, y0, x1, y1, text) for every line, in reading order."""
    xml = subprocess.run(["pdftotext", "-bbox-layout", pdf, "-"], capture_output=True, text=True, check=True).stdout
    lines = []
    for number, page in enumerate(xml.split("<page ")[1:], 1):
        for m in re.finditer(r'<line xMin="([\d.]+)" yMin="([\d.]+)" xMax="([\d.]+)" yMax="([\d.]+)">(.*?)</line>',
                             page, re.S):
            words = re.findall(r">([^<]+)</word>", m.group(5))
            lines.append((number, *map(float, m.groups()[:4]), " ".join(words)))
    return lines


def build(folder):
    ensure_latex()
    plan, entries = load(folder)
    dropped = []
    while True:
        (folder / "cv.tex").write_text(render(plan, entries))
        pages, overfull = compile_tex(folder)
        if pages <= plan.get("pages", 1):
            break
        spare = [(e, b) for section in ("Projects", "Experience", "Education and Training")
                 for e in entries[section] for b in e["bullets"] if b["optional"]]
        if not spare:
            break
        entry, bullet = spare[-1]
        entry["bullets"].remove(bullet)
        dropped.append(f"{entry['use']}.{bullet['name']}")
    report(folder, plan, entries, pages, overfull, dropped)
    for ext in ("aux", "xdv", "fdb_latexmk", "fls", "log", "out"):
        (folder / f"cv.{ext}").unlink(missing_ok=True)


def report(folder, plan, entries, pages, overfull, dropped):
    problems = []
    lines = text_lines(folder / "cv.pdf")
    if pages > plan.get("pages", 1):
        over = [x for x in lines if x[0] > plan.get("pages", 1)]
        problems.append(f"{pages} pages: about {len(over)} lines too many. Mark bullets optional or use 1-line versions.")
    if overfull:
        problems.append(f"{len(overfull)} line(s) stick out past the margin; shorten a heading or stack.")
    names = {*entries, "Summary", "Skills"} | {e[k] for section in entries.values() for e in section
                                               for k in ("title", "org") if k in e}
    for prev, cur in zip(lines, lines[1:]):
        wrapped = cur[0] == prev[0] and abs(cur[1] - prev[1]) < 12 and prev[3] - prev[1] > 400
        if cur[5] in names:
            continue
        if wrapped and cur[3] - cur[1] < 110 and not cur[5].startswith("•"):
            problems.append(f"Nearly empty last line: '{cur[5]}'")
    bullets = [b["text"] for section in entries.values() for e in section for b in e["bullets"]]
    counts = {e["use"]: sum(not b["text"].startswith("In progress") for b in e["bullets"])
              for section in ("Projects", "Experience") for e in entries[section]}
    for e in entries["Projects"]:
        if "story" in e:
            keys = [b["name"] for b in e["bullets"] if not b["text"].startswith("In progress")]
            steps = list(e["story"].values())
            if len(keys) != 3 or any(k not in step for k, step in zip(keys, steps)):
                problems.append(f"{e['use']}: needs 3 bullets in the order problem, method, result")
    if counts.get("eksaudi") != counts.get("tbarak"):
        problems.append("eksaudi and tbarak have a different number of bullets")
    openers = [b.split()[0] for b in bullets]
    for word in sorted(set(openers)):
        if openers.count(word) > 3:
            problems.append(f"{openers.count(word)} bullets start with '{word}'")
    full_text = " ".join(x[5] for x in lines)
    for word in BANNED:
        if word.lower() in full_text.lower():
            problems.append(f"Contains '{word}'")
    if "\u2014" in full_text:
        problems.append("Contains an em dash")

    flat = re.sub(r"\s+", " ", full_text).lower()
    hits = [k for k in plan["keywords"] if re.search(r"(?<!\w)" + re.escape(k.lower()) + r"(?!\w)", flat)]
    missing = [k for k in plan["keywords"] if k not in hits]
    bottom = max(x[4] for x in lines if x[0] == pages)
    print(f"Pages: {pages} | free lines at the bottom: {max(0, int((800 - bottom) / 12))}")
    print(f"Dropped to fit: {', '.join(dropped) or 'none'}")
    print(f"Keywords: {len(hits)}/{len(plan['keywords'])} | missing: {', '.join(missing) or 'none'}")
    print("Problems: " + ("\n  - " + "\n  - ".join(problems) if problems else "none"))


def log(folder):
    plan, _ = load(folder)
    index = ROOT / "applications/README.md"
    text = index.read_text()
    if folder.name not in text:
        row = f"| {datetime.date.today()} | {plan['company']} | {plan['job_title']} | [{folder.name}]({folder.name}/) | {plan.get('status', 'ready')} |\n"
        index.write_text(text.rstrip("\n") + "\n" + row)
    if PDF_OUT.parent.is_dir():
        PDF_OUT.mkdir(exist_ok=True)
        target = PDF_OUT / f"{folder.name}.pdf"
        shutil.copyfile(folder / "cv.pdf", target)
        print(f"Copied to {target}")
    print("Logged in applications/README.md")


if __name__ == "__main__":
    if len(sys.argv) != 3 or sys.argv[1] not in ("build", "log"):
        sys.exit(__doc__)
    {"build": build, "log": log}[sys.argv[1]](pathlib.Path(sys.argv[2]).resolve())
