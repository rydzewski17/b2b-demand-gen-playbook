#!/usr/bin/env python3
"""Rebuild the playbook data embedded in index.html from the Markdown files.

Usage (from the repository content folder):
    python3 scripts/build_index_html.py

Keeps the existing document order, updates every document from disk, and adds
new Markdown files in their section, sorted by filename. Also applies, once,
the viewer patches that show the ESTABLISHED evidence label.
"""
import json, re, pathlib, html

ROOT = pathlib.Path(__file__).resolve().parent.parent
INDEX = ROOT / "index.html"
SECTION_ORDER = ["root", "07-agent-playbooks", "01-foundations", "02-gtm-motions",
                 "03-core-methodologies", "04-measurement-and-analytics", "05-sops", "06-templates", "08-email-and-marketing-automation"]
ROOT_SHORT = {"README.md": "Overview & Master Index", "PLAYBOOK-MAP.md": "Visual Playbook Map & Selector",
              "GLOSSARY.md": "Glossary", "CONTRIBUTING.md": "Contributing & Governance"}
ROOT_ORDER = ["README.md", "PLAYBOOK-MAP.md", "GLOSSARY.md", "CONTRIBUTING.md"]
DATA_RE = re.compile(r'(<script id="playbook-data" type="application/json">)(.*?)(</script>)', re.S)


def doc_for(path: pathlib.Path) -> dict:
    rel = path.relative_to(ROOT).as_posix()
    text = path.read_text(encoding="utf-8")
    m = re.search(r"^# (.+)$", text, re.M)
    title = m.group(1).strip() if m else path.stem
    sm = re.search(r"`\[(PROVEN|EXPERIMENTAL|ESTABLISHED)\]`", title)
    status = sm.group(1) if sm else ""
    clean = re.sub(r"`\[[A-Z]+\]`\s*", "", title).strip()
    section = rel.split("/")[0] if "/" in rel else "root"
    if section == "root":
        short = ROOT_SHORT.get(rel, clean)
    else:
        num = re.match(r"(\d+)", path.name)
        short = f"{num.group(1)}. {clean}" if num else clean
    return {"path": rel, "section": section, "title": title, "shortTitle": short,
            "status": status, "words": len(text.split()), "content": text}


def main():
    page = INDEX.read_text(encoding="utf-8")
    m = DATA_RE.search(page)
    old = json.loads(m.group(2))
    old_order = [d["path"] for d in old]
    disk = {p.relative_to(ROOT).as_posix(): p for p in ROOT.rglob("*.md")
            if p.relative_to(ROOT).parts[0] in SECTION_ORDER or len(p.relative_to(ROOT).parts) == 1}
    docs = []
    for sec in SECTION_ORDER:
        if sec == "root":
            paths = [p for p in ROOT_ORDER if p in disk] + sorted(p for p in disk if "/" not in p and p not in ROOT_ORDER)
        else:
            known = [p for p in old_order if p.startswith(sec + "/") and p in disk]
            paths = sorted(set(known) | {p for p in disk if p.startswith(sec + "/")})
        docs += [doc_for(disk[p]) for p in paths]
    payload = json.dumps(docs, ensure_ascii=False).replace("</", "<\\/")
    page = page[:m.start(2)] + payload + page[m.end(2):]
    page = apply_viewer_patches(page)
    INDEX.write_text(page, encoding="utf-8")
    print(f"index.html rebuilt: {len(docs)} documents")


def apply_viewer_patches(page: str) -> str:
    if "id: '08-email-and-marketing-automation'" not in page:
        page = page.replace("{ id: '06-templates', label: '06. Templates', short: 'Templates', badge: '06' }",
            "{ id: '06-templates', label: '06. Templates', short: 'Templates', badge: '06' },\n      { id: '08-email-and-marketing-automation', label: '08. Email & Marketing Automation', short: 'Email', badge: '08' }", 1)
    if "badge-est" in page:
        return page
    css = """    .badge-est {
      border: 1px solid var(--link, var(--chart-6, var(--primary)));
      color: var(--link, var(--chart-6, var(--primary)));
      background: var(--background);
    }
    .nav-item.active .badge-est { border-color: var(--primary-foreground); color: var(--primary-foreground); background: transparent; }
"""
    page = page.replace("    .badge-exp {", css + "    .badge-exp {", 1)
    page = page.replace("label: '07. Agent Playbooks (Proven & Exp)'", "label: '07. Agent Playbooks (Proven, Established & Exp)'", 1)
    page = page.replace(
        "const expCount = ALL_FLOWS.filter(f => f.status === 'EXPERIMENTAL').length;",
        "const expCount = ALL_FLOWS.filter(f => f.status === 'EXPERIMENTAL').length;\n      const estCount = ALL_FLOWS.filter(f => f.status === 'ESTABLISHED').length;", 1)
    page = page.replace(
        "{ id: 'experimental', label: `Experimental (${expCount})` },",
        "{ id: 'established', label: `Established (${estCount})` },\n        { id: 'experimental', label: `Experimental (${expCount})` },", 1)
    page = page.replace(
        "else if (activeFlowFilter === 'experimental')",
        "else if (activeFlowFilter === 'established') list = ALL_FLOWS.filter(f => f.status === 'ESTABLISHED');\n      else if (activeFlowFilter === 'experimental')", 1)
    page = page.replace(
        """(fl.status === 'EXPERIMENTAL' ? '<span class="badge-exp px-1.5 py-0.5 rounded text-xs font-semibold">EXPERIMENTAL</span>' : '');""",
        """(fl.status === 'EXPERIMENTAL' ? '<span class="badge-exp px-1.5 py-0.5 rounded text-xs font-semibold">EXPERIMENTAL</span>' : (fl.status === 'ESTABLISHED' ? '<span class="badge-est px-1.5 py-0.5 rounded text-xs font-semibold">ESTABLISHED</span>' : ''));""", 1)
    page = page.replace(
        """(d.status === 'EXPERIMENTAL' ? '<span class="badge-exp px-1 rounded text-xs font-semibold shrink-0">EXP</span>' : '');""",
        """(d.status === 'EXPERIMENTAL' ? '<span class="badge-exp px-1 rounded text-xs font-semibold shrink-0">EXP</span>' : (d.status === 'ESTABLISHED' ? '<span class="badge-est px-1 rounded text-xs font-semibold shrink-0">EST</span>' : ''));""", 1)
    page = page.replace(
        "else if (doc.status === 'EXPERIMENTAL') {",
        "else if (doc.status === 'ESTABLISHED') { sp.textContent = 'ESTABLISHED PLAYBOOK'; sp.className = 'badge-est px-2 py-0.5 rounded-full text-xs font-semibold'; }\n      else if (doc.status === 'EXPERIMENTAL') {", 1)
    page = page.replace("filter by Proven / Experimental agent waterfalls", "filter by Proven / Established / Experimental agent waterfalls", 1)
    return page


if __name__ == "__main__":
    main()
