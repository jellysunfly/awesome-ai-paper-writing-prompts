"""Offline navigation and optional GitHub star refresh. Standard library only."""
import argparse
import csv
from datetime import datetime, timedelta, timezone
from pathlib import Path
import re
import shutil
import subprocess
import sys
import time

ROOT = Path(__file__).resolve().parents[1]
DOC = ROOT / "paper-writing-ko/references/PROMPTS.md"
EN_DOC = ROOT / "paper-writing-en/references/PROMPTS.md"
GITHUB = ROOT / "sources/github.csv"
KST = timezone(timedelta(hours=9))
HEAD = re.compile(r"^#{2,3} ((?:[A-F]\d+|P0))\. (.+)$", re.M)
REF = re.compile(r"^\[([^\]]+)\]: (https://\S+)$", re.M)
REPO = re.compile(r"[A-Za-z0-9][A-Za-z0-9-]*/[A-Za-z0-9_.-]+")
START, END = "<!-- github:start -->", "<!-- github:end -->"

def check(ok, message):
    if not ok:
        raise ValueError(message)

def read_rows():
    with GITHUB.open(encoding="utf-8-sig", newline="") as handle:
        rows = list(csv.DictReader(handle))
    keys, paths = set(), set()
    for row in rows:
        key, name = row["id"], row["repo"]
        check(re.fullmatch(r"[\w.-]+", key) and key.lower() not in keys, "Invalid or duplicate source ID: "+key)
        check(REPO.fullmatch(name) and name.split('/')[1] not in ('.', '..') and name.lower() not in paths, "Invalid or duplicate repo: "+name)
        check(row["category"] and row["use"] and all(isinstance(x,str) and '\n' not in x and '|' not in x for x in row.values()), "Invalid CSV row: "+key)
        check(re.fullmatch(r"(?:\d+(?:\.\d+)?[kM]?)?",row["stars"]), "Invalid count: "+key)
        check(not row["stars"] or (row["checked_kst"] and row["via"]), "Missing metric source: "+key)
        if row["checked_kst"]:
            datetime.strptime(row["checked_kst"],"%Y-%m-%d")
        keys.add(key.lower())
        paths.add(name.lower())
    check(rows,"Empty registry")
    return rows

def render(doc, rows):
    check(doc.count(START)==doc.count(END)==1 and doc.index(START)<doc.index(END),"Missing table markers")
    lines = [START,"",f"등록한 GitHub 저장소 {len(rows)}곳 중 {sum(bool(r['stars']) for r in rows)}곳에 별도 조회 값이 있다. 표시 단위와 조회일을 유지했다.",""]
    for cat in dict.fromkeys(x["category"] for x in rows):
        lines += ["### "+cat, "", "| 출처 | Star · 확인일 | 원안 Star | 계열 | 라이선스 표기 | 원안 최근 커밋 | 활용 |","|---|---|---|---|---|---|---|"]
        for r in rows:
            if r['category'] != cat:
                continue
            metric = r["stars"] or "미확인"
            if r["checked_kst"]:
                metric += " · "+r["checked_kst"]
            if r["via"]:
                metric += " ("+r["via"]+")"
            cells = ["["+r["id"]+"]",metric,r["original_stars"],r["family"],r["license"],r["original_commit"],r["use"]]
            lines.append("| "+" | ".join(c or "—" for c in cells)+" |")
        lines.append("")
    lines += ["["+r["id"]+"]: https://github.com/"+r["repo"] for r in rows]
    lines += ["",END]
    return doc.split(START)[0]+"\n".join(lines)+doc.split(END)[1]

def sections(doc):
    parsed = {}
    for m in HEAD.finditer(doc):
        key = m[1]
        check(key not in parsed, "Duplicate prompt "+key)
        body = re.split(r"^#{2,3} ",doc[m.end():],maxsplit=1,flags=re.M)[0]
        blocks = re.findall(r"^```text\n(.*?)^```[ \t]*$",body,re.M|re.S)
        check(blocks, "Missing text block in "+key)
        parsed[key] = (m[2],body,blocks)
    check("P0" in parsed,"Missing P0")
    return parsed

def without_code(text):
    return re.sub(r"^```[^\n]*\n.*?^```[ \t]*$", "", text, flags=re.M|re.S)

def slug(heading):
    return re.sub(r'[^\w\- ]', '', heading.lower()).replace(' ', '-')

def generated(doc, name, lines):
    start, end = f"<!-- {name}:start -->", f"<!-- {name}:end -->"
    check(doc.count(start)==doc.count(end)==1 and doc.index(start)<doc.index(end),
          f"Missing or duplicate {name} markers")
    return doc.split(start)[0] + "\n".join([start, "", *lines, "", end]) + doc.split(end)[1]

def render_english(ko, en):
    korean, english = sections(ko), sections(en)
    check(list(korean)==list(english), "KO/EN prompt IDs or order differ")
    index = ["| English | 한국어 |", "|---|---|"]
    for key in korean:
        left = f"{key}. {english[key][0]}"
        right = f"{key}. {korean[key][0]}"
        index.append(f"| [{left}](#{slug(left)}) | [{right}](../../paper-writing-ko/references/PROMPTS.md#{slug(right)}) |")
    en = generated(en, "index", index)
    return generated(en, "references", [f"[{k}]: {url}" for k,url in REF.findall(ko)])

def prompt_sources(body):
    notes = without_code(body)
    return (set(re.findall(r"\[([A-Za-z0-9_.-]+)\](?![\(:])", notes)),
            set(re.findall(r"\]\((https://[^)\s]+)\)", notes)))

def compare_editions(korean, english):
    check(list(korean)==list(english), "KO/EN prompt IDs or order differ")
    for key, (_,body,blocks) in korean.items():
        _, other, translated = english[key]
        check(len(blocks)==len(translated), f"{key}: different block counts")
        check(prompt_sources(body)==prompt_sources(other), f"{key}: different source keys or URLs")
        for n,(ko,en) in enumerate(zip(blocks,translated),1):
            label = f"{key} block {n}"
            check(ko.strip() and en.strip(), f"{label}: empty block")
            check(ko!=en and re.search(r"[A-Za-z]",en) and not re.search(r"[가-힣]",en),
                  f"{label}: check English translation")
            check(ko.count("{")==ko.count("}")==en.count("{")==en.count("}"),
                  f"{label}: different or unbalanced input fields")

def validate_prompts(doc,parts):
    check(len(re.findall(r"^```",doc,re.M))%2==0,"Unbalanced code fences")
    check(len(re.findall(r"^```text$",doc,re.M))==sum(len(p[2]) for p in parts.values()),
          "Unassigned or malformed prompt block")
    clean = without_code(doc)
    refs = REF.findall(clean)
    known = {key.lower() for key,url in refs}
    check(len(known)==len(refs),"Duplicate URL key")
    for key in re.findall(r"\[([A-Za-z0-9_.-]+)\](?![\(:])",clean):
        check(key.lower() in known, "Undefined source ["+key+"]")
    for k in parts:
        check(re.search(r'\['+k+r'(?:\s|\.|\])',clean), "Missing table of contents entry "+k)

def validate_links(ko,en):
    docs = {DOC:ko, EN_DOC:en}
    for name in ("README.md","README.ko.md","GUIDE.md","paper-writing-ko/SKILL.md",
                 "paper-writing-en/SKILL.md","examples/CHECKS.md","examples/CHECKS.en.md"):
        path=ROOT/name
        docs[path]=path.read_text(encoding="utf-8")
    anchors={}
    for path,doc in docs.items():
        clean=without_code(doc)
        ids = [slug(h) for h in re.findall(r"^#{1,6} (.+)$",clean,re.M)]
        ids += re.findall(r'<a id="([^"]+)"></a>',clean)
        check(len(ids)==len(set(ids)),f"Duplicate heading or ID in {path.name}")
        anchors[path]=set(ids)
    for path,doc in docs.items():
        for link in re.findall(r"\]\(([^)]+)\)",without_code(doc)):
            if link.startswith(("https://","http://")):
                continue
            name,sep,target=link.partition('#')
            dest=(path.parent/name).resolve() if name else path
            if dest==ROOT/"sources/catalog.csv":
                continue  # The exporter validates the source documents before creating this file.
            check(dest.is_file(),f"{path.name}: unknown local file {name}")
            if sep:
                check(target in anchors.get(dest,set()),f"{path.name}: broken local anchor {link}")

def validate(doc,rows,en=None):
    if en is None:
        en=EN_DOC.read_text(encoding="utf-8")
    check(doc==render(doc,rows),"Source table out of sync. Run python3 tools/manage.py build")
    korean,english=sections(doc),sections(en)
    validate_prompts(doc,korean)
    validate_prompts(en,english)
    compare_editions(korean,english)
    check(en==render_english(doc,en) and REF.findall(doc)==REF.findall(en),
          "English index or references out of sync. Run python3 tools/manage.py build")
    validate_links(doc,en)
    count=sum(len(part[2]) for part in korean.values())
    print(f"OK · KO + EN · {len(korean)} prompts and {count} blocks per language · "
          f"{len(rows)} GitHub repos · {len(REF.findall(doc))} reference keys · local links checked")


def replace(path,data):
    tmp = path.with_suffix(path.suffix+".tmp")
    tmp.write_text(data,encoding="utf-8")
    tmp.replace(path)

def refresh(rows,args):
    check(shutil.which("gh"),"Install GitHub CLI first.")
    check(subprocess.run(["gh","auth","status","--hostname","github.com"],capture_output=True).returncode==0,"Run gh auth login --hostname github.com")
    targets=[r for r in rows if not args.ids or r["id"] in args.ids]
    if args.ids:
        check({r["id"] for r in targets}==set(args.ids),"Unknown source ID")
    failures=[]
    for i,r in enumerate(targets):
        if i:
            time.sleep(1)
        proc=subprocess.run(["gh","api","--hostname","github.com","repos/"+r["repo"],"--jq",".stargazers_count"],text=True,capture_output=True,timeout=45)
        count=proc.stdout.strip()
        if proc.returncode or not count.isdigit():
            failures.append(r['id'])
            print("Kept last known value:",r["id"],file=sys.stderr)
            if 'rate limit' in proc.stderr.lower():
                failures += [x["id"] for x in targets[i+1:]]
                break
            continue
        print(r['id'],r['stars'] or '?','->',count)
        r.update(stars=count,checked_kst=datetime.now(KST).date().isoformat(),via="API")
    if args.write and len(failures)<len(targets):
        import io
        output=io.StringIO()
        w=csv.DictWriter(output,fieldnames=list(rows[0]),lineterminator='\n')
        w.writeheader()
        w.writerows(rows)
        new=render(DOC.read_text(encoding="utf-8"),rows)
        en=render_english(new,EN_DOC.read_text(encoding="utf-8"))
        validate(new,rows,en)
        replace(GITHUB,output.getvalue())
        replace(DOC,new)
        replace(EN_DOC,en)
    if failures:
        print("Not refreshed: "+", ".join(failures),file=sys.stderr)
        return 1
    return 0

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    commands=parser.add_subparsers(dest="cmd",required=True)
    for name in ("check","build"):
        commands.add_parser(name)
    language=argparse.ArgumentParser(add_help=False)
    language.add_argument("--lang",choices=("ko","en"),default="ko",help="prompt language (default: ko)")
    commands.add_parser("list",parents=[language])
    p=commands.add_parser("prompt",parents=[language])
    p.add_argument("id",type=str.upper)
    p.add_argument("--block",type=int,default=1,help="choose one of the numbered code blocks")
    p.add_argument("--without-p0",action="store_true")
    p=commands.add_parser("stars")
    p.add_argument("ids",nargs="*")
    p.add_argument("--write",action="store_true",help="persist successful results in the CSV and Markdown")
    args=parser.parse_args()
    source=EN_DOC if getattr(args, "lang", "ko")=="en" else DOC
    doc=source.read_text(encoding="utf-8")
    parts=sections(doc)
    if args.cmd=="list":
        for k,(title,*_) in parts.items():
            print(f"{k:4} {title}")
    elif args.cmd=="prompt":
        check(args.id in parts,"Unknown prompt ID")
        blocks=parts[args.id][2]
        check(1<=args.block<=len(blocks),f"Choose block 1 to {len(blocks)}")
        if len(blocks)>1:
            print(f"{args.id} · {args.block}/{len(blocks)} · see PROMPTS.md for sequence",file=sys.stderr)
        if not args.without_p0 and args.id!="P0":
            print(parts["P0"][2][0])
        print(blocks[args.block-1].rstrip())
    else:
        rows=read_rows()
        if args.cmd=="stars":
            return refresh(rows,args)
        if args.cmd=="build":
            doc=render(doc,rows)
            en=render_english(doc,EN_DOC.read_text(encoding="utf-8"))
            validate(doc,rows,en)
            replace(DOC,doc)
            replace(EN_DOC,en)
        else:
            validate(doc,rows)
            check((ROOT/"sources/catalog.csv").is_file(), "Run python3 tools/export_catalog.py")

if __name__=="__main__":
    try:
        sys.exit(main())
    except (OSError,ValueError,subprocess.SubprocessError) as e:
        sys.exit(str(e))
