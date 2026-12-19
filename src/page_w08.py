# -*- coding: utf-8 -*-
"""8주 — 중간 보스: 첫 출근 시험 (시아판 하루 대 모아판 하루, 1~7주)
퀴즈 10문항 → 현장 의뢰 세 건(한쪽에 함정, 함정 버전도 실제로 돌린 숫자) → 평가단 → 하루 기록표 → 초파리 검증 → 박사 판정."""
import json
from build import esc, say, talk, hb2_svg, fxcode, page, ROOT, chimg, scimg
import weeklib as WL
import motion_data as MD
import code_w08 as CW

OUTS = json.loads((ROOT / "out" / "w08.json").read_text(encoding="utf-8"))
PANEL = json.loads((ROOT / "out" / "w08_panel.json").read_text(encoding="utf-8"))
CELL = {c[0]: c for c in CW.CELLS}
def fc(key): return fxcode(CELL[key], OUTS)

# ---------- 퀴즈 10문항: (주, 질문, 보기, 정답, 해설, 흔한 오해, 시아 답, 모아 답) ----------
QUIZ = [
 (1, "뉴런 하나(퍼셉트론)가 '농어 vs 나머지'를 기준선(64.8%)보다 못 맞힌 가장 큰 까닭은?",
  ["학습률이 너무 작아서", "길이·높이 평면에서 농어를 직선 하나로 가를 수 없어서", "물고기 수가 적어서"], 1,
  "농어는 다른 종들 사이에 끼어 있어 직선 하나로는 떼어 낼 수 없습니다. 2주에 은닉층으로 풀었습니다.", "더 오래 학습하면 언젠가 된다 — 직선으로 못 가르는 문제는 오래 해도 안 됩니다.", 1, 1),
 (2, "입력 6 → 은닉 16 → 출력 7 다층 퍼셉트론의 가중치(편향 포함) 수는?",
  ["224", "231", "208"], 1,
  "6×16 + 16 + 16×7 + 7 = 96 + 16 + 112 + 7 = 231입니다.", "편향을 빠뜨리기 쉽습니다. 층마다 출력 뉴런 수만큼 편향이 있습니다.", 0, 1),
 (2, "역전파가 하는 일로 알맞은 것은?",
  ["가중치를 무작위로 바꿔 보며 나아지는 쪽을 고른다", "출력의 오차를 연쇄법칙으로 층마다 거꾸로 나눠 각 가중치의 기울기를 구한다", "학습용 데이터를 뒤에서부터 읽는다"], 1,
  "출력층의 오차 δ를 앞 층으로 W와 φ′를 곱해 보내며 모든 가중치의 기울기를 한 번에 구합니다.", "'거꾸로'는 데이터 순서가 아니라 계산 그래프를 거꾸로 따라간다는 뜻입니다.", 1, 0),
 (3, "학습한 선별기를 공장 PC에 배포할 때, 새 물고기의 표준화 기준은?",
  ["새 물고기 한 마리의 평균·표준편차", "학습용 데이터의 평균·표준편차", "그날 들어온 물고기 전체의 평균·표준편차"], 1,
  "모델은 학습용 기준으로 표준화된 숫자를 보고 배웠습니다. 기준이 바뀌면 같은 물고기도 다른 판정을 받습니다.", "새 데이터로 기준을 다시 구하면 '최신'이라 더 좋을 것 같지만, 모델이 본 눈금과 어긋납니다.", 1, 1),
 (4, "표준화하지 않은 특징으로 학습하다 손실이 갑자기 커지며 NaN이 되었습니다. 가장 먼저 의심할 것은?",
  ["층이 너무 적다", "손실 면이 길쭉해 학습률이 가파른 방향의 한계(2/λ최대)를 넘었다", "시험용 데이터가 적다"], 1,
  "눈금이 다른 특징은 손실 면을 길쭉하게 만들어 같은 η도 발산하게 합니다(4주: 861배, η < 0.0843).", "모델을 키우면 해결된다는 생각 — 발산은 걸음 크기와 눈금의 문제입니다.", 1, 0),
 (4, "ReLU를 쓰는 깊은 신경망에 알맞은 가중치 초기화는?",
  ["모두 0", "He (분산 2/n_in)", "표준정규 N(0, 1)"], 1,
  "ReLU가 음수 절반을 0으로 지우는 만큼 분산을 두 배로 잡아 신호 크기를 지킵니다.", "모두 0이면 뉴런들이 똑같이 배워 여러 개 둔 의미가 없어집니다.", 1, 1),
 (5, "학습 손실은 계속 줄고 검증 손실은 23에포크 뒤로 늘어납니다. 알맞은 조치는?",
  ["검증 손실이 다시 줄 때까지 더 오래 학습한다", "조기 종료로 가장 좋았던 가중치를 쓰거나 규제를 건다", "학습률을 10배로 키운다"], 1,
  "학습용만 외우기 시작한 신호(과적합)입니다. 5주 실험에서 검증 손실은 0.186 → 0.253으로 올랐습니다.", "정확도가 그대로면 괜찮다는 생각 — 손실은 틀릴 때의 확신까지 잽니다.", 1, 0),
 (5, "드롭아웃 p = 0.5일 때 학습 중 남은 뉴런 출력은 몇 배로 키우나요?",
  ["0.5배", "2배", "그대로"], 1,
  "1/(1 − 0.5) = 2배로 키워 꺼진 뉴런 몫을 채우므로, 판정 때 모두 켜도 평균 크기가 같습니다.", "판정 때도 뉴런을 끈다고 생각하기 쉽습니다. 판정 때는 모두 켭니다.", 1, 1),
 (6, "입력 28×28, 필터 5×5, 보폭 1, 패딩 0인 합성곱의 출력 크기는?",
  ["23", "24", "28"], 1,
  "(28 + 0 − 5)/1 + 1 = 24입니다.", "+1을 빠뜨리기 쉽습니다. 창을 놓을 수 있는 자리 수를 세는 것입니다.", 1, 1),
 (7, "LeNet-5의 C3 층(입력 6장, 5×5 필터 16장)의 매개변수 수는?",
  ["2,416", "2,400", "416"], 0,
  "(5 × 5 × 6 + 1) × 16 = 151 × 16 = 2,416입니다.", "입력 채널 6을 곱하지 않거나 편향 16개를 빠뜨리기 쉽습니다.", 0, 0),
]
SCORE = {"sia": {"퀴즈": 36, "의뢰 A": 6, "의뢰 B": 20, "의뢰 C": 20}, "moa": {"퀴즈": 28, "의뢰 A": 20, "의뢰 B": 14, "의뢰 C": 6}}

TASKS = [
 dict(key="a", who="x1", title="의뢰 A — X1의 물고기 7종 선별기", trap="sia",
  ask="저울과 줄자로 잰 무게·길이 셋·높이·너비, 이 숫자 여섯 개로 일곱 종을 가르는 선별기를 만들어 주세요. 2주에 박사님이 만든 것과 같은 구조면 됩니다.",
  cells=("a_sia", "a_moa"), names=("시아판 하루", "모아판 하루"),
  q="두 답안 중 함정이 있는 쪽과 그 이유는?",
  opts=["모아판 — 표준화 기준을 학습용으로만 구해서", "시아판 — 무게(0~1,650 g)와 길이(cm)를 표준화하지 않아 시그모이드가 포화되고 학습이 멈춤", "둘 다 정상"], ans=1,
  exp="시아판은 손실이 50에포크 1.488에서 500에포크 1.433으로 거의 멈췄고, 시험 정확도 0.447로 기준선(0.362)을 조금 넘는 데 그쳤습니다. 모아판은 같은 구조·같은 학습률로 손실 0.238, 시험 0.851입니다.",
  whys=["학습용 기준으로 표준화하는 것이 맞습니다(3주).", None, "시아판의 손실 곡선을 보세요."],
  fix="시아판에 <code>mu, sd = Xf[ftr].mean(axis=0), Xf[ftr].std(axis=0)</code>와 <code>(Xf - mu) / sd</code> 두 줄을 넣으면 모아판과 같은 결과(시험 0.851)가 됩니다. 4주의 '표준화가 먼저'를 놓친 계산 실수입니다."),
 dict(key="b", who="x2", title="의뢰 B — X2의 수표 숫자 판독기", trap="moa",
  ask="손글씨 숫자를 읽는 판독기가 필요해요. 학습용 300장, 검증용 500장을 드릴게요. 보고서에 '언제 멈췄는지'와 근거도 적어 주세요.",
  cells=("b_moa", "b_sia"), names=("모아판 하루", "시아판 하루"),
  q="두 답안의 시험 정확도는 0.964와 0.966으로 거의 같습니다. 그래도 문제가 있는 쪽과 그 이유는?",
  opts=["시아판 — 46에포크에서 너무 일찍 멈춰서", "모아판 — 검증 손실이 23에포크 0.186에서 300에포크 0.275로 올라가는데도 멈추지 않았고, 보고서에 근거가 없음", "문제없음 — 시험 정확도가 같으니까"], ans=1,
  exp="모아판은 외우기가 진행되는 동안 6.5배 오래 학습했고(300 대 46에포크) 검증 손실이 계속 올랐습니다. 이번 시험용에서는 정확도 차이가 0.002뿐이지만, 의뢰서가 요구한 '멈춘 때와 근거'를 쓰지 못했습니다.",
  whys=["시아판은 검증 손실이 15에포크 연속 나아지지 않아 멈췄고, 가장 좋았던 가중치로 되돌렸습니다.", None, "결과 숫자가 같아도 과정과 근거가 의뢰서의 요구입니다(5주)."],
  fix="모아판에 <code>EarlyStopping(monitor=\"val_loss\", patience=15, restore_best_weights=True)</code>를 넣고 학습 이력 그래프를 보고서에 붙입니다. 학습 시간도 약 1/6로 줄어듭니다."),
 dict(key="c", who="x3", title="의뢰 C — X3의 고객 사진 숫자 인식", trap="moa",
  ask="고객이 휴대폰으로 찍어 올린 숫자 사진을 읽어야 해요. 고객 사진은 숫자가 가운데 있지 않고 좌우로 조금씩 비껴 있어요.",
  cells=("c_moa", "c_sia"), names=("모아판 하루", "시아판 하루"),
  q="같은 작은 CNN을 쓴 두 답안 중 함정이 있는 쪽과 그 이유는?",
  opts=["시아판 — 증강한 사진이 가짜라서", "모아판 — 가운데 있는 사진으로만 학습해, 비껴 찍힌 고객 사진(0~2픽셀)에서 크게 무너짐", "둘 다 정상 — CNN은 이동에 강하니까"], ans=1,
  exp="모아판은 옮기지 않은 사진에서 0.950이지만 2픽셀 비껴 찍히면 0.247·0.299, 고객 사진 전체 4,985장에서 0.558입니다. 시아판은 좌우 이동 증강으로 고객 사진 전체 0.929입니다.",
  whys=["옮긴 사진도 정답은 같은 숫자라 증강으로 쓸 수 있습니다(6주).", None, "합성곱·풀링은 작은 이동만 흡수합니다(6주 실험)."],
  fix="모아판에 학습용을 좌우 −2~+2픽셀 옮긴 복사본으로 늘리는 두 줄(<code>Xa = np.concatenate([shift(I[tr], dx) for dx in SH])</code>, <code>ta = np.tile(td[tr], 5)</code>)을 넣습니다. 의뢰서의 '비껴 찍힘'이 증강해야 할 범위를 알려 줍니다."),
]

def quiz_html():
    out = []
    for i, (wk, q, opts, ans, exp, myth, s, m) in enumerate(QUIZ):
        ob = "".join(f'<button type="button" class="opt" data-i="{j}">{esc(o)}</button>' for j, o in enumerate(opts))
        out.append(f'''<div class="xq" data-ans="{ans}" data-sia="{s}" data-moa="{m}"><h3>문항 {i + 1} <small class="tag">{wk}주</small></h3><p>{esc(q)}</p><div class="opts">{ob}</div>
<div class="xa" hidden><p class="xr"></p><p><b>해설</b> {esc(exp)}</p><p class="myth"><b>흔한 오해</b> {esc(myth)}</p><p class="xsm">시아판 하루: <b>{esc(opts[s])}</b> {"⭕" if s == ans else "❌"} · 모아판 하루: <b>{esc(opts[m])}</b> {"⭕" if m == ans else "❌"}</p></div></div>''')
    return "".join(out)

def task_html(T):
    a, b = T["cells"]; X = T["key"]
    ob = "".join(f'<button type="button" class="opt"{" data-why=" + chr(34) + esc(w) + chr(34) if w else ""}>{esc(o)}</button>' for o, w in zip(T["opts"], T["whys"]))
    return f'''<section id="task-{X}" class="level"><div class="wrap stack">
<header class="lvh"><span class="lvn">{X.upper()}</span><div><h2>{esc(T["title"])}</h2><p class="tag">실습 · 한쪽 답안에 함정 — 찾아서 고치기</p></div></header>
{scimg(f"lv_w08_t{X}" , T["title"] + " — 연구소 식구 그림")}<div class="mission"><h3>의뢰서</h3>{say(T["who"], "think", esc(T["ask"]))}</div>
<h3>{esc(T["names"][0])}의 답안</h3>{fc(a)}<h3>{esc(T["names"][1])}의 답안</h3>{fc(b)}
<div class="panel" data-exp="{X}" aria-label="의뢰 {X.upper()} 결과 비교"><h3>두 답안을 실제로 돌린 결과</h3></div>
<div class="quiz" data-ans="{T["ans"]}" data-ch="0"><h3>함정 찾기</h3><p>{esc(T["q"])}</p><div class="opts">{ob}</div><p class="qfb" hidden data-exp="{esc(T["exp"])}"></p></div>
<details class="explain"><summary><b>고치는 법 보기</b> — Colab에서 직접 고쳐 돌려 보세요</summary><p>{T["fix"]}</p></details>
</div></section>'''

def grade_html():
    rows = "".join(f'<tr><td>{k}</td><td>{40 if k == "퀴즈" else 20}</td><td>{SCORE["sia"][k]}</td><td>{SCORE["moa"][k]}</td></tr>' for k in SCORE["sia"])
    ts, tm = sum(SCORE["sia"].values()), sum(SCORE["moa"].values())
    return f'''<section id="grade" class="band"><div class="wrap stack" style="display:flex;flex-direction:column;gap:24px"><h2>채점 — 평가단 → 하루 기록표 → 초파리 검증 → 박사 판정</h2>
<h3>① 평가단 (단장 주판봇)</h3><div class="dialog">{talk([
 ("aba", "proud", "삐빅! 평가단장 주판봇입니다! 의뢰 B는 모아판 0.964, 시아판 0.966 — 0.002 차이니 둘 다 만점! 의뢰 A는 모아판 승, C도… 음, 일단 둘 다 CNN이니 비슷하게!"),
 ("x1", "think", "의뢰 A, 저희 공장에선 시아판은 못 써요. 시험 0.447이면 직원이 다시 다 봐야 해요. 모아판 0.851이 합격입니다."),
 ("x2", "doubt", "의뢰 B는 숫자보다 보고서를 봤어요. 저는 '언제 멈췄고 왜'를 물었는데, 모아판은 300에포크를 다 돌리고 근거가 없어요. 과정 점수를 깎겠습니다."),
 ("x3", "shock", "의뢰 C는 차이가 커요. 실제 고객 사진에서 모아판은 0.558이에요. 둘 중 하나는 고객 불만이 쏟아집니다.")])}</div>
<h3>② 하루 기록표</h3><div class="scroll"><table class="tbl"><tr><th>항목</th><th>배점</th><th>시아판 하루</th><th>모아판 하루</th></tr>{rows}
<tr><th>합계</th><th>100</th><th>{ts}</th><th>{tm}</th></tr></table></div>
<p class="note">배점 기준(교수용 상세는 <a href="answers.html">정답·배점표</a>): 퀴즈는 문항당 4점. 의뢰는 '현장에서 쓸 수 있는 결과' 12점 + '과정과 근거' 8점. 의뢰 A 시아판은 기준선은 넘었으나 현장 사용 불가(근거 6점만), 의뢰 B 모아판은 결과 12점 + 과정 2점, 의뢰 C 모아판은 옮기지 않은 사진 성적만 보고한 부분 점수 6점.</p>
<h3>③ 초파리 검증</h3><div class="dialog">{talk([
 ("fly", "doubt", "주판봇 단장, 의뢰 B '둘 다 만점'은 안 돼. 시험용 997장에서 0.002 차이는 우연 범위지만, 검증 손실이 0.186에서 0.275로 오른 건 사실이야. 의뢰서가 근거를 요구했잖아."),
 ("fly", "spark", "그리고 의뢰 C에서 '둘 다 CNN이니 비슷'도 틀렸어. 같은 구조라도 학습 데이터가 다르면 고객 사진에서 0.558 대 0.929야. 하루 기록표 숫자는 노트북에서 직접 돌린 값과 모두 맞아."),
 ("aba", "sad", "삐… 삐빅. 단장 판정 정정합니다. 기록표대로 갑니다.")])}</div>
<h3>④ 박사 판정</h3><div class="dialog">{talk([
 ("dr", "proud", f"중간 보스전 결과 — 시아판 하루 {ts}점, 모아판 하루 {tm}점. 시아판의 승리다."),
 ("dr", "think", "시아판은 개념을 정확히 알아 의뢰 B·C의 과정이 탄탄했지만, 의뢰 A에서 표준화를 빠뜨리는 계산 실수를 했다. 모아판은 코드가 빠르고 의뢰 A는 완벽했지만, 원리를 건너뛰어 '언제 멈출지'와 '고객 사진이 어떻게 들어오는지'를 놓쳤다."),
 ("sia", "spark", "이겼다! 그런데 의뢰 A는… 4주를 다시 볼게요."),
 ("moa", "sad", "결과는 비슷했는데 과정에서 졌어요. 기말에서는 근거부터 쓸 거예요!")])}</div></div></section>'''

HERO = f'''<header class="hero boss" id="hero"><div class="wrap two"><div>
<p class="kicker">하루봇 2 · 두뇌 편 · 8주 · 중간 보스</p>
<h1>중간 보스 — 첫 출근 시험<br><small>시아판 하루 대 모아판 하루 · 감각 영역 1~7주</small></h1>
<p class="lead">감각 영역 일곱 부품이 모두 찼습니다. 시아와 모아는 각자 조립한 하루의 두뇌로 <b>첫 출근 시험</b>을 봅니다. ① 퀴즈 10문항, ② X1·X2·X3의 현장 의뢰 세 건(한쪽 답안에는 함정이 있고, <b>함정 버전도 실제로 돌린 숫자</b>입니다), ③ 평가단 → 하루 기록표 → 초파리 검증 → 박사 판정 순서로 채점합니다. 여러분도 함께 풀어 보세요.</p>
<p class="note">시험 범위: 1주 퍼셉트론 · 2주 다층 퍼셉트론과 역전파 · 3주 텐서와 배포 · 4주 경사하강·학습률·초기화 · 5주 최적화기와 규제 · 6주 합성곱과 풀링 · 7주 LeNet-5</p></div>
<div class="center">{hb2_svg("live", "shock", "big", "하루봇 2: 감각 영역 일곱 부품이 장착된 모습")}
<p class="lvline"><b class="hb-lv">Lv.1</b> · 부품 <b class="hb-cnt">0</b>/13 · 하루 패닉 <span class="panicbar"><i style="width:100%"></i></span><b class="hb-panic">100%</b></p></div></div>{chimg("ch_w08", "8주 중간 보스 — 연구소 식구 그림")}</header>'''

STORY = [("aba", "proud", "삐빅! 감각 영역 완성 기념, 첫 출근 시험을 실시합니다! 평가단장은 저, 주판봇!"),
         ("sia", "spark", "시아판 하루 선배, 개념은 제가 다 넣어 드렸어요. 계산만 안 틀리면 돼요!"),
         ("moa", "smile", "모아판 하루 선배는 코드가 빨라요. 의뢰 세 건, 금방 끝낼 거예요!"),
         ("haru", "shock", "패닉 46%… 저를 본뜬 두뇌 둘이 시험을 본다니, 누가 이겨도 이상한 기분이에요."),
         ("dr", "think", "결과 숫자만 보지 않는다. 의뢰서가 무엇을 요구했는지, 과정이 맞는지까지 본다.")]

W = dict(week=8, file="w08_midterm_boss.html", nb="notebooks/w08_midterm_exam.ipynb", zone="중간 보스", mood="shock", item_name="중간 보스(부품 없음)",
 h1="중간 보스 — 첫 출근 시험", h1sub="시아판 하루 대 모아판 하루 — 퀴즈, 현장 의뢰, 채점",
 three=["1~7주에 배운 감각 부품을 퀴즈 10문항과 현장 의뢰 세 건으로 점검합니다.",
        "현장에서는 결과 숫자 하나보다 '함정 없이 만들었나, 근거가 있나'가 중요합니다. 같은 정확도라도 과정에서 갈립니다.",
        "표준화 누락, 조기 종료 없는 과적합, 실제 입력 조건(비껴 찍힘)을 무시한 학습 — 현장에서 가장 흔한 세 가지 함정을 직접 찾아 고칩니다."],
 yearline="1~7주: 1958 퍼셉트론 → 1986 역전파 → 2015 텐서플로 → 2010·2015 Glorot·He → 2014 Adam·드롭아웃 → 1959·1989 시각 피질과 CNN → 1998 LeNet-5",
 story=STORY,
 levels=[
  dict(n=1, title="퀴즈 10문항", tag="이론 · 1~7주", open="먼저 혼자 풀어 보세요. 다 풀면 답안지를 열어 해설과 흔한 오해, 시아판·모아판의 답을 봅니다.",
       words="문항마다 고르기 → <b>답안지 열기</b> → 해설 · 흔한 오해 · 두 하루의 답", fx="", why=("", "", "1~7주의 핵심 개념을 한 문항씩 확인합니다.", "모의고사를 먼저 풀고 해설을 보는 순서입니다."),
       tryit="시아판 9문항, 모아판 7문항을 맞혔습니다.", field="현장 면접의 기술 질문도 이런 개념 확인으로 시작합니다.",
       talk=[("dr", "think", "먼저 혼자 풀어라. 답안지는 그다음이다."), ("fly", "doubt", "시아는 계산, 모아는 원리 문항을 조심해.")], panel="", codes=[],
       explain=["문항 2(가중치 수)는 시아판이 출력층 편향을 빠뜨려 틀렸습니다.", "문항 3·5·7(역전파의 뜻, 발산의 원인, 과적합 대처)은 모아판이 틀렸습니다."],
       limit="퀴즈는 개념 확인용이라 실제로 만드는 능력은 의뢰에서 봅니다.", check=("문항 2의 정답은?", ["224", "231", "208"], 1, "6×16 + 16 + 16×7 + 7 = 231", [None, None, None])),
  dict(n=2, title="의뢰 A — X1의 물고기 7종 선별기", tag="실습 · 2·3·4주", open=TASKS[0]["ask"], words="같은 구조 두 답안 → 실제로 돌린 손실·정확도 비교 → 함정 찾기 → 고치기",
       fx="x̃ = (x − μ학습용) / σ학습용", why=("", "", "표준화 누락이 학습을 멈추게 하는 장면을 실제 숫자로 봅니다.", "단위가 다른 재료를 저울 하나로 재는 실수입니다."),
       tryit="시아판 시험 0.447(손실 1.433에서 멈춤), 모아판 0.851(손실 0.238).", field="현장 데이터는 단위가 제각각이라 표준화 누락이 가장 흔한 실수입니다.",
       talk=[("x1", "think", "숫자 여섯 개로 일곱 종을 가르는 선별기가 필요해요.")], panel="a", codes=["a_sia", "a_moa"],
       explain=[TASKS[0]["exp"]], limit="같은 시작값으로 한 번 돌린 결과입니다.", check=(TASKS[0]["q"], TASKS[0]["opts"], 1, TASKS[0]["exp"], TASKS[0]["whys"])),
  dict(n=3, title="의뢰 B — X2의 수표 숫자 판독기", tag="실습 · 5주", open=TASKS[1]["ask"], words="같은 MLP 두 답안 → 검증 손실 곡선 비교 → 과정의 함정 찾기",
       fx="L학습 ↓ 그런데 L검증 ↑", why=("", "", "결과가 같아도 과정(언제 멈췄나, 근거)이 평가 대상임을 봅니다.", "시험 점수는 같아도 풀이 과정이 없으면 감점입니다."),
       tryit="모아판 300에포크(검증 손실 0.186 → 0.275, 시험 0.964), 시아판 46에포크(시험 0.966).", field="현장 보고서는 학습 이력과 멈춘 근거를 요구합니다.",
       talk=[("x2", "doubt", "멈춘 때와 근거를 적어 주세요.")], panel="b", codes=["b_moa", "b_sia"],
       explain=[TASKS[1]["exp"]], limit="이번 시험용에서는 정확도 차이가 작습니다.", check=(TASKS[1]["q"], TASKS[1]["opts"], 1, TASKS[1]["exp"], TASKS[1]["whys"])),
  dict(n=4, title="의뢰 C — X3의 고객 사진 숫자 인식", tag="실습 · 6·7주", open=TASKS[2]["ask"], words="같은 CNN 두 답안 → 비껴 찍힌 고객 사진으로 시험 → 함정 찾기",
       fx="x′ = 옮기기(x, dx), t′ = t", why=("", "", "실제 입력 조건으로 시험해야 현장 성적을 안다는 것을 봅니다.", "실내 연습장에서만 연습한 선수는 바람 부는 경기장에서 흔들립니다."),
       tryit="고객 사진 4,985장에서 모아판 0.558, 시아판 0.929.", field="시험용은 실제 사용 조건과 같게 만들어야 합니다.",
       talk=[("x3", "shock", "고객 사진은 늘 비껴 있어요.")], panel="c", codes=["c_moa", "c_sia"],
       explain=[TASKS[2]["exp"]], limit="좌우 이동만 다뤘습니다.", check=(TASKS[2]["q"], TASKS[2]["opts"], 1, TASKS[2]["exp"], TASKS[2]["whys"])),
  dict(n=5, title="채점과 판정", tag="평가단 → 하루 기록표 → 초파리 검증 → 박사 판정", open="평가단 의견, 기록표, 검증, 판정 순서로 점수를 정합니다.",
       words="결과 12점 + 과정·근거 8점(의뢰당), 퀴즈 문항당 4점", fx="", why=("", "", "숫자를 근거로 채점하고, 성급한 판정은 검증으로 바로잡습니다.", "심판이 판정하고 비디오 판독으로 확인하는 순서입니다."),
       tryit="시아판 82점, 모아판 68점.", field="현장 평가도 결과와 과정을 함께 봅니다.",
       talk=[("aba", "proud", "둘 다 만점!"), ("fly", "doubt", "기록표부터 맞춰 봐.")], panel="", codes=[],
       explain=["주판봇의 '둘 다 만점'은 초파리 검증에서 정정되었습니다."], limit="배점은 이 수업을 위해 정한 기준입니다.", check=("의뢰 B에서 모아판이 감점된 까닭은?", ["정확도가 낮아서", "검증 손실 상승을 무시하고 근거를 쓰지 않아서", "모델이 작아서"], 1, "결과보다 과정 점수에서 감점되었습니다.", [None, None, None])),
 ],
 mission=dict(ask="세 의뢰서 모두", intro="결과 + 과정"), ai=dict(claim="의뢰 B는 두 답안의 시험 정확도가 0.964와 0.966으로 같으므로 둘 다 만점입니다.", a="검증 손실이 0.186 → 0.275로 오른 과정과 의뢰서가 요구한 근거를 함께 봐야 합니다."),
 like=dict(same="시험은 배운 것을 처음 보는 문제에 써 보는 일입니다.", diff="사람의 시험은 한 번이지만, 모델은 같은 시험을 여러 번 볼 수 있어 시험용을 한 번만 쓰는 규칙이 더 중요합니다."),
 quiz=dict(q="의뢰 C에서 모아판의 함정은?", opts=[("증강 없이 가운데 사진으로만 학습", None), ("모델이 너무 작음", None), ("표준화 누락", None)], ans=0),
 next_q="진짜 사진, 처음 보는 물건은? (9주 CNN 계보와 전이학습)",
)

META = dict(week=8, title="8주 중간 보스 — 첫 출근 시험 · 하루봇 2 두뇌 편",
            desc="딥러닝 기본서 8주 중간고사. 시아판 하루와 모아판 하루가 1~7주 퀴즈 10문항과 X1·X2·X3의 현장 의뢰 세 건(표준화 누락, 조기 종료 없는 과적합, 증강 없는 고객 사진)을 풀고, 평가단·하루 기록표·초파리 검증·박사 판정으로 채점합니다. 함정 버전도 실제로 돌린 숫자입니다.",
            foot="데이터: Fish Market(물고기 7종 159마리), 사이킷런 손글씨 숫자(8×8, 1,797장). 숫자는 모두 노트북에서 실제로 실행한 값입니다(TensorFlow 2.22, Keras 3.16). 배점 기준은 이 수업을 위해 정한 것입니다.")

DEMO = {"a": "시아판·모아판 손실 곡선(500에포크)", "b": "모아판(300에포크)·시아판(조기 종료) 검증 손실 곡선", "c": "이동 거리별 모아판·시아판 정확도 막대"}
WEIGHT = {1: 1.2, 2: 1.0, 3: 1.0, 4: 1.0, 5: 0.8}

def lecture_data(): return WL.lecture_data(W, CW.CELLS, DEMO, WEIGHT)

def body():
    quiz = f'''<section id="exam-quiz" class="band"><div class="wrap stack" style="display:flex;flex-direction:column;gap:18px"><h2>① 퀴즈 10문항 — 먼저 풀고, 답안지를 연다</h2>
<p class="note">문항마다 답을 고르면 표시만 해 둡니다. 다 고른 뒤 아래 <b>답안지 열기</b>를 누르면 정답·해설·흔한 오해와 시아판·모아판 하루의 답이 나옵니다.</p>
{quiz_html()}<div class="btns"><button type="button" class="btn" id="xq-open">답안지 열기</button><span id="xq-score" class="note" aria-live="polite"></span></div></div></section>'''
    tasks = '<section id="exam-tasks"><div class="wrap"><h2>② 현장 의뢰 세 건 — 함정 찾고 고치기</h2><p class="note">두 답안 모두 노트북에서 실제로 돌렸습니다. 결과 숫자와 코드를 보고 함정이 있는 쪽을 찾으세요. 노트북 <a href="notebooks/w08_midterm_exam.ipynb">w08_midterm_exam.ipynb</a>를 Colab에서 열어 직접 고쳐 돌려 볼 수 있습니다.</p></div></section>' + "".join(task_html(T) for T in TASKS)
    outro = f'''<section id="outro"><div class="wrap"><h2>아웃트로</h2><div class="dialog">{talk([
 ("haru", "smile", "패닉 46% 그대로지만… 두 두뇌 모두 제 부족한 점을 하나씩 보여 줬어요. 계산 실수, 그리고 원리 건너뛰기."),
 ("x1", "spark", "감동이에요. 얼굴 있는 동료가 시험을 보다니… 저희 같은 실루엣은 시험도 못 봐요."),
 ("dr", "think", "감각 영역은 여기까지다. 지금까지는 '보고 알아보기'였다. 후반부는 알아본 것으로 기억하고, 떠올리고, 말하는 '인지'다."),
 ("fly", "doubt", "<b>다음 주 질문.</b> 8×8 손글씨 말고 진짜 사진은? 처음 보는 물건은? 남이 이미 배운 경험을 빌려 올 수는 없을까?")])}
<p class="next">다음 주 · <a href="w09_cnn_family_transfer.html">9주 「경험을 빌려 본다 — CNN 계보와 전이학습」 ▶</a> · <a href="w07_lenet5.html">← 7주</a> · <a href="answers.html">교수용 정답·배점표</a> · <a href="index.html">처음 화면</a></p></div></section>'''
    refs = WL.refs(dict(refs=["이 시험의 문항과 의뢰는 1~7주 페이지의 실험을 바탕으로 새로 만들었습니다.",
        "LeCun, Y., Bottou, L., Bengio, Y., &amp; Haffner, P. (1998). Gradient-based learning applied to document recognition. Proceedings of the IEEE, 86(11), 2278–2324.",
        "Prechelt, L. (1998). Early stopping — but when? In Neural Networks: Tricks of the Trade (pp. 55–69). Springer."]))
    return HERO + MD.section(8) + WL.story(dict(story_title="시험 전날", story=STORY, story_note="중간 보스전에는 부품이 없습니다. 대신 감각 영역 일곱 부품이 제대로 작동하는지 점검합니다.")) + WL.cast() + quiz + tasks + grade_html() + outro + refs

def build():
    js = (ROOT / "engine_w08.js").read_text(encoding="utf-8")
    nav = [("#exam-quiz", "퀴즈"), ("#exam-tasks", "의뢰"), ("#grade", "채점"), ("answers.html", "정답·배점")]
    return page(META, body(), js, ("W08", dict(PANEL)), nav)

def build_answers():
    rows = "".join(f'<tr><td>{i + 1}</td><td>{wk}주</td><td>{esc(opts[a])}</td><td>{esc(exp)}</td><td>{"⭕" if s == a else "❌"}</td><td>{"⭕" if m == a else "❌"}</td></tr>'
                   for i, (wk, q, opts, a, exp, myth, s, m) in enumerate(QUIZ))
    trs = "".join(f'<tr><td>{esc(T["title"])}</td><td>{esc(T["opts"][T["ans"]])}</td><td>{esc(T["exp"])}</td><td>{T["fix"]}</td></tr>' for T in TASKS)
    body = f'''<header class="hero"><div class="wrap"><p class="kicker">하루봇 2 · 두뇌 편 · 교수용</p><h1>8주 중간 보스 — 정답·배점표</h1>
<p class="lead">수업에서 학생에게 시험 페이지를 먼저 풀게 한 뒤 쓰는 정답과 배점입니다. 배점은 바꿔 쓰셔도 됩니다.</p></div></header>
<section><div class="wrap"><h2>퀴즈 10문항 (문항당 4점, 40점)</h2><div class="scroll"><table class="tbl"><tr><th>#</th><th>범위</th><th>정답</th><th>해설</th><th>시아판</th><th>모아판</th></tr>{rows}</table></div></div></section>
<section class="band"><div class="wrap"><h2>현장 의뢰 세 건 (의뢰당 20점 = 결과 12 + 과정·근거 8)</h2><div class="scroll"><table class="tbl"><tr><th>의뢰</th><th>함정</th><th>실행 숫자</th><th>고치는 법</th></tr>{trs}</table></div>
<ul><li><b>결과 12점</b>: 기준선을 넘고 의뢰서의 사용 조건(공장 판정, 수표, 고객 사진)에서 쓸 수 있는 성적.</li>
<li><b>과정·근거 8점</b>: 표준화 기준, 멈춘 때와 학습 이력, 시험 조건이 실제 사용 조건과 같은지 보고서에 적었는가.</li>
<li>부분 점수 예: 결과가 기준선만 겨우 넘음(A 시아판) 6점, 결과는 좋으나 근거 없음(B 모아판) 14점, 쉬운 조건 성적만 보고(C 모아판) 6점.</li></ul></div></section>
<section><div class="wrap"><h2>합계</h2><table class="tbl"><tr><th></th><th>퀴즈</th><th>A</th><th>B</th><th>C</th><th>합계</th></tr>
<tr><td>시아판</td>{"".join(f"<td>{v}</td>" for v in SCORE["sia"].values())}<td><b>{sum(SCORE["sia"].values())}</b></td></tr>
<tr><td>모아판</td>{"".join(f"<td>{v}</td>" for v in SCORE["moa"].values())}<td><b>{sum(SCORE["moa"].values())}</b></td></tr></table>
<p class="note">기말(15주)은 승자가 바뀌도록 설계했습니다 — <a href="answers_final.html">기말 정답·배점표</a>. <a href="w08_midterm_boss.html">← 시험 페이지로</a></p></div></section>'''
    meta = dict(week=8, title="8주 중간 보스 정답·배점표 · 하루봇 2 두뇌 편", desc="교수용 8주 중간고사 정답과 배점 기준.", foot="배점 기준은 이 수업을 위해 정한 것입니다.")
    return page(meta, body, "", None, [("w08_midterm_boss.html", "시험 페이지"), ("index.html", "처음 화면")])
