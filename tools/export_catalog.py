"""Export the public source notes in PROMPTS.md to an Excel-friendly UTF-8 CSV."""
import csv
import re
from collections import defaultdict
from pathlib import Path
from urllib.parse import urlparse
from manage import ROOT, DOC, REF, sections, read_rows, validate, prompt_sources

def export(path):
    doc = DOC.read_text(encoding="utf-8")
    gh = {x["id"]:x for x in read_rows()}
    validate(doc,list(gh.values()))
    refs = dict(REF.findall(doc))
    ids = defaultdict(list)
    direct = defaultdict(list)
    for prompt,(_,paragraph,_) in sections(doc).items():
        text = re.sub(r'^```text\n.*?^```','',paragraph,flags=re.M|re.S)
        for url in prompt_sources(paragraph)[1]:
            direct[url].append(prompt)
        for key,url in refs.items():
            if f"[{key}]" in text or url in text:
                ids[key].append(prompt)
    data = []
    columns = ["플랫폼","출처 ID","저장소 또는 작성자","종류","원문 URL","본문 직접 연결 ID","활용 메모","GitHub Star 표기","Star 정렬용 근삿값","Reddit 표시 점수","원안 X 조회 수","확인일 또는 시도일 KST","근거 상태","원안 Star","라이선스 표기","계열","게시일"]
    for key,url in refs.items():
        linked = " · ".join(ids[key])
        if key in gh:
            r = gh[key]
            stars = r["stars"]
            num = round(float(stars[:-1])*{"k":1000,"M":1000000}[stars[-1]]) if stars.endswith(("k","M")) else stars
            row=["GitHub",key,r["repo"],r["category"],url,linked,r["use"],stars,num,"","",r["checked_kst"],r["via"],r["original_stars"],r["license"],r["family"],""]
        elif urlparse(url).hostname == "arxiv.org":
            line = next(s for s in doc.splitlines() if s.startswith(f"| [{key}] "))
            _, who, version, license_name, note, observed_on = [s.strip() for s in line.strip('|').split('|')]
            row = ["논문", key, who, "연구 원문", url, linked, note, "", "", "", "", observed_on, version, "", license_name, "", ""]
        elif "reddit.com/" in url:
            line=next(s for s in doc.splitlines() if s.startswith(f"| [{key}] "))
            when,who,vote,kind,topic,observed_on=[s.strip() for s in line.strip('|').split('|')]
            score=re.search(r'([+-]?\d+)\s*$',vote)
            row=["Reddit",key,who,vote.split()[0]+" · "+kind,url,linked,topic,"","",int(score[1]) if score else "","",observed_on,"원문 열람 · 점수는 검색 색인","","","",when.split()[-1]]
        elif urlparse(url).hostname in ("x.com","twitter.com"):
            lines=[l for l in doc.split('### X 글\n')[-1].split('## 뺀 자료')[0].splitlines() if l.startswith("| [") and f"[{key}]" in l]
            note=lines[0].split('|')[-3].strip() if lines else ""
            observed_on=lines[0].split('|')[-2].strip() if lines else ""
            observed=next((l.split('|')[2].strip() for l in lines if '약 ' in l.split('|')[2]),"")
            status="원안 메모 · 좋아요 미확인"
            if any('github.com/' in l for l in lines):
                status="저자 GitHub 재게시 · 좋아요 미확인"
            elif any('threadreaderapp.com/' in l for l in lines):
                status="공개 목록 도입부 · 좋아요 미확인"
            elif any('teapaw.org/' in l for l in lines):
                status="동일 ID 재게시 · 좋아요 미확인"
            row=["X",key,url.split('/')[3],"게시물",url,linked,note,"","","",observed,observed_on,status,"","","",""]
        else:
            row=["기타",key,urlparse(url).hostname,"추가 자료",url,linked]+[""]*11
        data.append(row)
    # A prompt may cite an official page before the venue table does.
    policies = set()
    for section in re.split(r"^## ", doc, flags=re.M):
        if section.startswith("학회별 AI 사용 규정\n"):
            policies.update(prompt_sources(section)[1])
    extra = set(refs.values())
    heading = ""
    for line in doc.splitlines():
        if line.startswith('## '):
            heading=line[3:]
        for label,url in re.findall(r'\[([^\[\]]+)\]\((https://[^)\s]+)\)',line):
            if url in extra:
                continue
            extra.add(url)
            kind="제외 기록" if heading.startswith("뺀 자료") else ("학회 안내·회고" if url in policies else "세부 문서·보조 출처")
            data.append(["참고 자료","",urlparse(url).hostname,kind,url," · ".join(direct[url]),label,"","","","","","본문 확인 범위 참고","","","",""])
    with path.open('w',encoding="utf-8-sig",newline='') as handle:
        w=csv.writer(handle,lineterminator='\n')
        w.writerow(columns)
        for row in data:
            assert len(row)==len(columns)
            w.writerow(["'"+val if isinstance(val,str) and val.lstrip().startswith(("=","+","-","@")) else val for val in row])
    print(f"{len(refs)} registered sources and {len(data)-len(refs)} additional URLs written to {path.name}")

if __name__=="__main__":
    export(ROOT/"sources/catalog.csv")
