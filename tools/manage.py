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

def validate(doc,rows):
    check(doc==render(doc,rows),"Source table out of sync. Run python3 tools/manage.py build")
    check(len(re.findall(r"^```",doc,re.M))%2==0,"Unbalanced code fences")
    parts = sections(doc)
    clean = re.sub(r"^```[^\n]*\n.*?^```[ \t]*$","",doc,flags=re.M|re.S)
    anchors = [re.sub(r'[^\w\- ]','',h.lower()).replace(' ','-') for h in re.findall(r"^#{1,6} (.+)$",clean,re.M)]
    anchors += re.findall(r'<a id="([^"]+)"></a>',clean)
    check(len(anchors)==len(set(anchors)),"Duplicate heading or ID")
    refs = REF.findall(clean)
    known = {key.lower() for key,url in refs}
    check(len(known)==len(refs),"Duplicate URL key")
    for target in re.findall(r"\]\(#([^)]+)\)",clean):
        check(target in anchors,"Broken anchor #"+target)
    for key in re.findall(r"\[([A-Za-z0-9_.-]+)\](?![\(:])",clean):
        check(key.lower() in known, "Undefined source ["+key+"]")
    for k in parts:
        check(re.search(r'\['+k+r'(?:\s|\.|\])',clean), "Missing table of contents entry "+k)
    for fname in ("README.md","README.ko.md","GUIDE.md","paper-writing-ko/SKILL.md"):
        path=ROOT/fname
        if not path.exists():
            continue
        for link in re.findall(r"\]\(([^)]+)\)",path.read_text(encoding="utf-8")):
            if link.startswith(("https://","http://","#")) or link=="sources/catalog.csv":
                continue
            name,sep,target=link.partition('#')
            dest=(path.parent/name).resolve()
            check(dest.is_file(),"Unknown local file "+name)
            if sep and dest==DOC:
                check(target in anchors,"Broken local anchor "+target)
    print(f"OK · {len(parts)} prompts · {len(rows)} GitHub repos · {len(known)} reference keys · local links checked")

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
        validate(new,rows)
        replace(GITHUB,output.getvalue())
        replace(DOC,new)
    if failures:
        print("Not refreshed: "+", ".join(failures),file=sys.stderr)
        return 1
    return 0

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    commands=parser.add_subparsers(dest="cmd",required=True)
    for name in ("list","check","build"):
        commands.add_parser(name)
    p=commands.add_parser("prompt")
    p.add_argument("id",type=str.upper)
    p.add_argument("--block",type=int,default=1,help="choose one of the numbered code blocks")
    p.add_argument("--without-p0",action="store_true")
    p=commands.add_parser("stars")
    p.add_argument("ids",nargs="*")
    p.add_argument("--write",action="store_true",help="persist successful results in the CSV and Markdown")
    args=parser.parse_args()
    doc=DOC.read_text(encoding="utf-8")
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
        validate(doc,rows)
        if args.cmd=="build":
            replace(DOC,doc)
        else:
            check((ROOT/"sources/catalog.csv").is_file(), "Run python3 tools/export_catalog.py")

if __name__=="__main__":
    try:
        sys.exit(main())
    except (OSError,ValueError,subprocess.SubprocessError) as e:
        sys.exit(str(e))
