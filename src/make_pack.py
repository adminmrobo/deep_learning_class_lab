# -*- coding: utf-8 -*-
"""ChatGPT 대화용 그림 요청 꾸러미(zip)를 만듭니다. (API 아님)
CHATGPT_IMAGE_PROMPTS.md의 요청문을 대화 단위(같은 비율, 3~5장)로 나누고,
참고 그림·저장 이름 체크리스트·받은 그림 변환 스크립트를 함께 담습니다.
사용: python3 make_pack.py <참고그림 폴더> <출력 zip>"""
import csv, io, pathlib, re, sys, zipfile
REPO = pathlib.Path(__file__).parent.parent

def blocks():
    t = (REPO / "CHATGPT_IMAGE_PROMPTS.md").read_text(encoding="utf-8")
    out, last, head = [], None, ""
    for m in re.finditer(r"(?ms)^(?P<pre>[^\n]*)\n```text\n(?P<body>.*?)\n```", t):
        pre = m.group("pre"); nm = re.search(r"`([a-z0-9_]+)\.webp`", pre)
        sec = t[:m.start()].rfind("\n### "); head = t[sec + 5:t.find("\n", sec + 5)].strip() if sec >= 0 else ""
        title = re.sub(r"\*\*|`[^`]*`|—", "", pre).strip(" -#")
        out.append(dict(name=nm.group(1) if nm else None, title=title, week=head, body=m.group("body").strip()))
    return out

def plan(B):
    first = B[0]["body"]; items = [b for b in B[1:] if b["name"]]
    convs = []
    ch = [b for b in items if b["name"].startswith("ch_w")]
    for i in range(0, len(ch), 5):
        g = ch[i:i + 5]; convs.append(("16:9", f"주차 그림 {g[0]['name'][4:6].lstrip('0')}~{g[-1]['name'][4:6].lstrip('0')}주", g))
    lv = [b for b in items if b["name"].startswith("lv_w")]
    weeks = {}
    for b in lv: weeks.setdefault(int(b["name"][4:6]), []).append(b)
    for w, g in weeks.items():
        if len(g) <= 5: convs.append(("3:2", f"{w}주 " + ("시험 의뢰" if "_t" in g[0]["name"] else "단계") + f" {len(g)}장", g)); continue
        h = (len(g) + 1) // 2
        for part in (g[:h], g[h:]):
            a, z = part[0]["name"].split("_s")[1], part[-1]["name"].split("_s")[1]
            convs.append(("3:2", f"{w}주 {a}~{z}단계", part))
    return first, [b for b in items if b["name"] == "cover"], convs

def first0(first, n, ratio):
    t = first.replace("지금부터 한 시리즈의 그림 16장을 한 장씩 부탁할게요.", f"지금부터 한 시리즈의 그림 {n}장을 한 장씩 부탁할게요. 첨부한 00번 그림이 이 시리즈의 '표지'입니다. 앞으로 '표지와 같은 그림체'는 이 그림을 뜻하고, 01~07번 그림은 캐릭터의 겉모습 기준입니다.")
    t = t.replace("16:9 landscape.", "16:9 landscape." if ratio == "16:9" else "3:2 landscape.")
    return t

def size(name): return ("1600×900", "220 KB") if name.startswith(("ch_", "cover")) else ("1200×800", "180 KB")
def where(name):
    if name == "cover": return "처음 화면 머리 아래"
    if name.startswith("ch_w"): return f"{int(name[4:6])}주 머리 아래"
    w = int(name[4:6]); k = name.split("_")[-1]
    return f"{w}주 의뢰 {k[1:].upper()} 의뢰서 위" if k.startswith("t") else f"{w}주 {k[1:]}단계 제목 아래"

CONVERT = r'''# -*- coding: utf-8 -*-
"""받은 그림을 저장소 assets/img/에 넣을 WebP로 바꿉니다.
1) ChatGPT에서 받은 그림을 체크리스트의 저장 이름으로 '받은그림' 폴더에 저장합니다(예: ch_w01.png, lv_w02_s3.png).
2) 저장소 맨 위 폴더에서:  python3 그림넣기.py 받은그림  (꾸러미 폴더 안에서 돌리면 --repo 저장소경로)
3) cd src && python3 build.py && python3 postbuild.py && python3 verify.py
비율이 조금 다르면 가운데를 잘라 맞추고, 용량 상한에 맞을 때까지 품질을 낮춥니다."""
import io, pathlib, sys
from PIL import Image
args = sys.argv[1:]; repo = pathlib.Path(".")
if "--repo" in args: i = args.index("--repo"); repo = pathlib.Path(args[i + 1]); del args[i:i + 2]
src = pathlib.Path(args[0] if args else "받은그림"); dst = repo / "assets" / "img"; dst.mkdir(parents=True, exist_ok=True)
n = 0
for f in sorted(src.iterdir()):
    if f.suffix.lower() not in (".png", ".jpg", ".jpeg", ".webp"): continue
    stem = f.stem
    if stem.startswith(("cover", "ch_w")): W, H, cap = 1600, 900, 220
    elif stem.startswith("lv_w"): W, H, cap = 1200, 800, 180
    else: print("이름을 모름, 건너뜀:", f.name); continue
    im = Image.open(f).convert("RGB"); w, h = im.size; r = W / H
    if w / h > r: nw = round(h * r); im = im.crop(((w - nw) // 2, 0, (w - nw) // 2 + nw, h))
    else: nh = round(w / r); im = im.crop((0, (h - nh) // 2, w, (h - nh) // 2 + nh))
    im = im.resize((W, H), Image.LANCZOS)
    for q in (80, 72, 64, 56, 50, 45, 40, 35):
        b = io.BytesIO(); im.save(b, "WEBP", quality=q, method=6)
        if len(b.getvalue()) <= cap * 1024: break
    (dst / f"{stem}.webp").write_bytes(b.getvalue()); n += 1
    print(f"{stem}.webp  {W}×{H}  품질 {q}  {len(b.getvalue()) // 1024} KB")
print("넣은 그림", n, "장 →", dst)
'''

def main(refdir, outzip):
    B = blocks(); first, cover, convs = plan(B)
    ref = sorted(pathlib.Path(refdir).glob("*.png"))
    main_ref = [p for p in ref if p.name[:2] in ("00", "01", "02", "03", "04", "05", "06", "07")]
    root = "하루봇2_그림요청_꾸러미/"
    z = zipfile.ZipFile(outzip, "w", zipfile.ZIP_DEFLATED)
    rows = []; total = 0
    for k, (ratio, label, g) in enumerate(convs, 1):
        fn = f"대화{k:02d}_{ratio.replace(':', 'x')}_{label.replace(' ', '_').replace('~', '-')}.txt"
        L = [f"대화 {k:02d} — {label} · {ratio} 가로 · {len(g)}장", "",
             "━━━━ 준비 ━━━━",
             "1. ChatGPT에서 새 대화를 엽니다(대화마다 새로 열면 그림체가 흐트러지지 않습니다).",
             f"2. ref 폴더의 그림 {len(main_ref)}장(00~07)을 첨부하고, 아래 [메시지 0]을 붙여 보냅니다.",
             "3. '준비 완료'가 오면 [메시지 1]부터 한 번에 하나씩 보냅니다. 그림을 받을 때마다 저장 이름대로 저장합니다.",
             "4. 마음에 들지 않으면 '같은 구도로 ○○만 고쳐 줘'처럼 고칠 점만 말합니다.", "",
             "━━━━ [메시지 0] 그림체와 규칙 ━━━━", first0(first, len(g), ratio), ""]
        for i, b in enumerate(g, 1):
            sz, cap = size(b["name"])
            L += [f"━━━━ [메시지 {i}] 저장 이름: {b['name']}.png  ({b['title']}) ━━━━", b["body"], ""]
            rows.append([len(rows) + 1, f"대화{k:02d}", i, b["name"] + ".png", ratio, sz, cap, where(b["name"]), b["title"], ""])
        total += len(g)
        z.writestr(root + "대화/" + fn, "\n".join(L))
    for p in ref:
        z.write(p, root + ("ref/" if p in main_ref else "ref/추가_표정/") + p.name)
    buf = io.StringIO(); w = csv.writer(buf)
    w.writerow(["번호", "대화", "메시지", "저장 이름", "비율", "넣을 크기", "용량 상한", "들어갈 곳", "그림 제목", "받음(○)"])
    w.writerows(rows)
    z.writestr(root + "체크리스트.csv", "\ufeff" + buf.getvalue())
    z.writestr(root + "그림넣기.py", CONVERT)
    z.writestr(root + "요청문_전체.md", (REPO / "CHATGPT_IMAGE_PROMPTS.md").read_text(encoding="utf-8"))
    n169 = sum(1 for r in rows if r[4] == "16:9"); n32 = len(rows) - n169
    readme = f"""# 하루봇 2 · 두뇌 편 — ChatGPT 그림 요청 꾸러미

ChatGPT 채팅으로 그림을 받기 위한 꾸러미입니다(API 아님). 표지는 이미 받아 넣었고, 남은 그림은 **{total}장**입니다.

| 묶음 | 장수 | 비율 | 대화 파일 |
|---|---|---|---|
| 주차 그림(1~15주 머리) | {n169} | 16:9 | 대화01~{sum(1 for c in convs if c[0] == '16:9'):02d} |
| 단계·시험 의뢰 그림 | {n32} | 3:2 | 나머지 대화 파일 |

## 들어 있는 것
- `ref/` — 그림체 기준. `00_표지_그림체기준.png`(받은 표지)와 표지에서 잘라 낸 캐릭터 7장(박사, 하루, 시아, 모아, 초파리 연구원, 주판봇, 하루봇 2 모니터와 두뇌). 대화를 열 때마다 8장을 함께 첨부합니다. `ref/추가_표정/`은 페이지의 표정 그림(필요할 때만).
- `대화/` — 대화 하나에 파일 하나({len(convs)}개). 맨 위 [메시지 0](그림체·수위 규칙)을 먼저 보내고, [메시지 1]부터 한 장씩 요청합니다. 한 대화에는 같은 비율의 그림만 3~5장 묶었습니다.
- `체크리스트.csv` — 저장 이름, 비율, 크기, 페이지에서 들어갈 곳. 엑셀·구글 시트로 열어 받은 그림에 ○를 칩니다.
- `그림넣기.py` — 받은 그림을 잘라 맞추고 WebP로 줄여 저장소 `assets/img/`에 넣습니다.
- `요청문_전체.md` — 같은 요청문을 한 문서로 모은 것.

## 순서
1. 대화01(주차 그림 1~5주)부터 시작합니다. 첫 그림이 표지 그림체와 맞는지 보고 이어 갑니다.
2. 받은 그림을 저장 이름(예: `ch_w01.png`, `lv_w04_s2.png`)으로 `받은그림` 폴더에 모읍니다.
3. 저장소에서 `python3 그림넣기.py 받은그림` → `cd src && python3 build.py && python3 postbuild.py && python3 verify.py`
   - 이름 붙이기가 번거로우면 받은 그대로 대화 번호별로 올려 주셔도 됩니다. 순서대로 이름을 붙여 넣겠습니다.
4. 그림이 들어간 자리: 주차 그림은 그 주 머리 아래, 단계 그림은 단계 제목 바로 아래, 의뢰 그림은 의뢰서 위.

## 다시 요청할 때
- 얼굴이 어려 보이면: "성인 얼굴과 7두신 비율로 다시"
- 글자·숫자가 생기면: "글자와 숫자 없이 다시"
- 캐릭터가 달라지면: "첨부한 참고 그림과 같은 겉모습으로 다시" (해당 캐릭터 그림을 다시 첨부)
"""
    z.writestr(root + "00_읽어보기.md", readme)
    z.close()
    print("대화", len(convs), "개 · 그림", total, "장 · 참고 그림", len(ref), "장 →", outzip)

if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
