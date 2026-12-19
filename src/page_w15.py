# -*- coding: utf-8 -*-
"""15주 — 최종 보스: 혼자 하루 근무 (시아판 하루 대 모아판 하루, 9~14주)
퀴즈 10문항 → 현장 의뢰 세 건(함정 버전도 실제로 돌린 숫자) → 평가단 → 하루 기록표 → 초파리 검증 → 박사 판정 → 하루의 대답."""
import json
from build import esc, say, talk, hb2_svg, fxcode, page, ROOT, chimg, scimg
import weeklib as WL
import motion_data as MD
import code_w15 as CW

OUTS = json.loads((ROOT / "out" / "w15.json").read_text(encoding="utf-8"))
P = json.loads((ROOT / "out" / "w15_panel.json").read_text(encoding="utf-8"))
A, B, C = P["a"], P["b"], P["c"]
CELL = {c[0]: c for c in CW.CELLS}
def fc(key): return fxcode(CELL[key], OUTS)
f1 = lambda v: f"{v:.1f}"
f3 = lambda v: f"{v:.3f}"

# (주, 질문, 보기, 정답, 해설, 흔한 오해, 시아 답, 모아 답)
QUIZ = [
 (9, "인셉션·ResNet의 1×1 합성곱(병목)을 넣는 가장 큰 까닭은?",
  ["사진을 더 크게 만들려고", "채널 수를 먼저 줄여 뒤따르는 큰 합성곱의 계산량을 크게 줄이려고", "활성화 함수를 없애려고"], 1,
  "9주 계산에서 병목을 넣자 곱셈 수가 1억 2,040만에서 1,240만으로 약 9.7배 줄었습니다.", "1×1은 아무것도 안 한다고 생각하기 쉽습니다. 위치는 그대로 두고 채널을 섞고 줄입니다.", 1, 1),
 (9, "같은 50층에서 평범한 신경망은 학습 정확도 0.117, 잔차 신경망은 1.0이었습니다. 잔차 연결이 하는 일은?",
  ["층마다 입력을 출력에 더해, 기울기가 지름길로 앞층까지 전해지게 한다", "층 수를 몰래 줄인다", "학습률을 자동으로 키운다"], 0,
  "y = F(x) + x이므로 ∂y/∂x에 1이 더해져 깊어도 기울기가 사라지지 않습니다.", "깊으면 과적합 때문에 나빠진다고 생각하기 쉽지만, 학습 정확도부터 낮았으니 학습 자체가 안 된 것입니다.", 0, 0),
 (9, "라벨 30장으로 새 일을 배울 때 처음부터 0.886, 남의 모델 고정 0.700, 미세 조정 0.873이었습니다. 알맞은 해석은?",
  ["전이학습은 늘 이긴다", "옛 일과 새 일이 달라 빌려 온 경험이 오히려 방해했다(부정적 전이) — 처음부터 학습한 기준과 꼭 비교한다", "라벨이 너무 많아서"], 1,
  "빌려 오기는 공짜가 아닙니다. 9주에는 처음부터 학습한 결과를 기준으로 두고 비교했습니다.", "남이 큰 데이터로 배운 모델이면 무조건 낫다는 생각 — 일이 다르면 아닙니다.", 1, 0),
 (10, "오토인코더로 불량을 잡을 때 문턱을 정하는 올바른 방법은?",
  ["시험용 불량 사진을 보고 가장 잘 갈리는 값을 고른다", "정상 학습용 사진의 복원 오차 분포로 미리 정하고, 처음 보는 자료로 한 번만 잰다", "문턱 없이 오차를 그대로 보고한다"], 1,
  "시험용의 정답을 보고 고르면 그 시험 점수는 부풀려집니다. 오늘 의뢰 B의 쟁점입니다.", "불량 사진을 써야 더 정확하다는 생각 — 고른 자료와 잰 자료가 같으면 점수를 믿을 수 없습니다.", 1, 1),
 (10, "GAN 학습이 잘 맞물리면 판별자가 가짜에 주는 '진짜일 확률'은 어디로 가나요?",
  ["0", "0.5 근처 — 진짜와 가짜를 가리기 어려워짐", "1"], 1,
  "생성자가 진짜와 비슷한 분포를 만들면 판별자는 반반으로 찍을 수밖에 없습니다.", "0이면 판별자가 이긴 것이고, 1이면 판별자가 속기만 하는 것입니다. 어느 쪽도 균형이 아닙니다.", 0, 1),
 (11, "항공 승객 예측에서 원래 값 대신 '작년 같은 달과의 차이(계절 차분)'를 학습하게 한 까닭은?",
  ["계산을 빠르게 하려고", "계속 커지는 추세와 계절 무늬를 빼면 처음 보는 큰 값으로도 이어 그릴 수 있어서", "데이터를 두 배로 늘리려고"], 1,
  "원래 값을 넣은 순환 신경망은 학습 범위 밖의 큰 값을 그리지 못했습니다(RMSE 60명 안팎). 차분하자 15~25명으로 줄었습니다.", "모델을 키우면 추세도 배운다는 생각 — 본 적 없는 크기는 키워도 못 그립니다.", 1, 1),
 (11, "60걸음 앞의 두 숫자를 더하는 기억 과제에서 RNN 0.1826(기준선 0.1861), LSTM 0.0091이었습니다. 차이의 핵심은?",
  ["LSTM이 더 커서", "LSTM의 셀 상태와 게이트가 정보를 거의 그대로 오래 실어 날라 기울기가 사라지지 않아서", "RNN의 학습률이 낮아서"], 1,
  "RNN은 기준선과 거의 같아 아무것도 기억하지 못했습니다. 게이트가 '지킬 것'을 고릅니다.", "RNN도 오래 학습하면 된다는 생각 — 곱셈이 60번 거듭되면 기울기가 사라집니다.", 0, 1),
 (12, "어텐션 없는 seq2seq는 6자리 숫자 읽기 정확도가 0.763, 어텐션을 더하자 0.997이었습니다. 어텐션이 푼 문제는?",
  ["입력 전체를 벡터 하나에 눌러 담던 병목 — 출력할 때마다 입력의 필요한 자리를 다시 본다", "어휘를 늘렸다", "학습 데이터를 늘렸다"], 0,
  "긴 입력일수록 하나의 벡터에 다 담기 어렵습니다. 어텐션은 매 걸음 입력 전체에 가중치를 다시 줍니다.", "디코더를 키우면 된다는 생각 — 병목은 크기가 아니라 구조 문제입니다.", 0, 0),
 (13, "위치 인코딩을 빼자 트랜스포머가 305와 503을 같은 답으로 읽었습니다. 까닭은?",
  ["셀프 어텐션은 순서를 모르고 어떤 글자가 있는지만 섞으므로, 자리 정보를 따로 더해야 한다", "숫자가 너무 길어서", "머리 수가 적어서"], 0,
  "같은 글자 묶음이면 순서를 바꿔도 셀프 어텐션의 결과가 같습니다.", "트랜스포머는 원래 순서를 안다는 생각 — RNN과 달리 차례로 읽지 않습니다.", 0, 0),
 (14, "상담 AI가 문맥에 없는 주문 번호의 배송일을 물으면 확신 있게 지어냈습니다. 알맞은 대책은?",
  ["온도를 높인다", "주문 시스템에서 기록을 찾아 문맥에 넣고(RAG), 기록이 없으면 '확인 후 안내'하게 한다", "모델을 열 배로 키운다"], 1,
  "14주 실험에서 근거 없는 질문의 정확도는 0인데 확신은 근거가 있을 때와 비슷했습니다.", "큰 모델은 지어내지 않는다는 생각 — 크기와 상관없이 근거가 없으면 지어냅니다.", 1, 1),
]
SCORE = {"sia": {"퀴즈": 32, "의뢰 A": 8, "의뢰 B": 14, "의뢰 C": 20}, "moa": {"퀴즈": 36, "의뢰 A": 20, "의뢰 B": 20, "의뢰 C": 4}}
TS, TM = sum(SCORE["sia"].values()), sum(SCORE["moa"].values())

TASKS = [
 dict(key="a", who="x1", title="의뢰 A — X1의 다음 2년 입고량 예측", trap="sia",
  ask="창고를 넓힐지 정해야 해요. 1958년까지의 월별 승객(입고량) 기록으로 앞으로 2년을 예측하고, 오차가 얼마나 될지 숫자로 알려 주세요.",
  cells=("a_sia", "a_moa"), names=("시아판 하루", "모아판 하루"),
  q="두 답안 중 함정이 있는 쪽과 그 이유는?",
  opts=["모아판 — 검증 오차(19.4명)가 커서 모델이 나쁨", f"시아판 — 달을 무작위로 섞어 나누고 전체로 표준화해 미래 정보가 학습에 새어 들어감. 보고한 오차 {f1(A['sia_rep'])}명이 실제 미래에서는 {f1(A['sia_real'])}명", "둘 다 정상"], ans=1,
  exp=f"시아판은 '오차 {f1(A['sia_rep'])}명'을 보고했지만 실제로 온 1959~1960년에 쓰면 {f1(A['sia_real'])}명이었습니다(약 1.6배). 모아판은 시간 순서대로 검증해 {f1(A['moa_val'])}명을 보고했고 실제 미래에서 {f1(A['moa_real'])}명이었습니다. 두 모델의 실제 성적은 비슷합니다 — 차이는 '보고한 숫자를 믿을 수 있느냐'입니다. 그리고 둘 다 '작년 × 평균 변화' 기준선 {f1(A['avg_base'])}명을 조금 넘었을 뿐입니다.",
  whys=["검증 오차가 큰 것은 1958년이 원래 예측하기 어려운 해였기 때문이고, 실제 미래 성적은 시아판과 비슷합니다.", None, "시아판의 보고 숫자와 실제 미래 숫자를 비교해 보세요."],
  fix="시아판에서 <code>permutation</code>을 빼고 앞 달로 학습·뒤 달로 검증하며, 표준화 평균·표준편차를 학습용으로만 구합니다. 그리고 보고서에 기준선(작년 × 평균 변화 16.5명, 작년 × 성장률 34.2명)을 함께 적습니다. 11주의 시간 순서 규칙과 3주의 배포 규칙입니다."),
 dict(key="b", who="x2", title="의뢰 B — X2의 불량 사진 탐지기", trap="sia",
  ask="정상 제품 사진만 잔뜩 있고, 불량은 드물어요. 불량을 골라내는 탐지기와, 실제 라인에서 몇 점이 나올지 보고해 주세요.",
  cells=("b_sia", "b_moa"), names=("시아판 하루", "모아판 하루"),
  q="두 답안 중 절차에 문제가 있는 쪽과 그 이유는?",
  opts=[f"모아판 — 처음 보는 자료 점수({f3(B['moa_new'])})가 조금 낮아서", f"시아판 — 시험용 불량 사진의 정답을 보고 문턱을 고른 뒤 같은 시험으로 점수({f3(B['sia_rep'])})를 보고함", "문제없음 — 점수가 비슷하니까"], ans=1,
  exp=f"시아판은 문턱을 고른 시험에서 {f3(B['sia_rep'])}을 보고했고, 처음 보는 자료에서는 {f3(B['sia_new'])}이었습니다. <b>이번에는 부풀림이 {B['sia_rep'] - B['sia_new']:.3f}로 작았습니다 — 운이 좋았습니다.</b> 불량이 드문 실제 라인에서는 시험용 불량 사진이 몇 장뿐이라 이 차이가 훨씬 커질 수 있습니다. 모아판은 정상 학습용 오차의 95% 지점으로 문턱을 미리 정해 처음 보는 자료에서 {f3(B['moa_new'])}(불량 잡기 0.879 · 정상 통과 0.916)을 보고했습니다.",
  whys=["결과는 조금 낮지만 그 숫자는 믿을 수 있습니다.", None, "결과가 비슷해도 고른 자료와 잰 자료가 같으면 보고 숫자를 믿을 수 없습니다(5주 검증·시험 구분)."],
  fix="문턱은 정상 학습용(또는 따로 둔 검증용)으로 정하고, 시험용은 마지막에 한 번만 잽니다. 시아판의 <code>np.argmax([score(e1_ok, e1_bad, c) ...])</code>를 <code>np.quantile(err(X[trn]), 0.95)</code>로 바꾸면 됩니다."),
 dict(key="c", who="x3", title="의뢰 C — X3의 배송일 안내 챗봇", trap="moa",
  ask="고객이 주문 번호로 배송일을 물으면 답하는 챗봇이 필요해요. 틀린 날짜를 안내하면 큰일이에요.",
  cells=("c_moa", "c_sia"), names=("모아판 하루", "시아판 하루"),
  q="같은 작은 GPT를 쓴 두 답안 중 함정이 있는 쪽과 그 이유는?",
  opts=["시아판 — '확인 후 안내'는 답을 피하는 것이라서", f"모아판 — 주문 시스템을 찾지 않고 질문만 넣어, 정답률 {f3(C['moa_acc'])}인데도 모른다는 말 없이 날짜를 지어냄", "둘 다 정상 — 같은 모델이니까"], ans=1,
  exp=f"모아판은 질문 200개 모두에 날짜를 답했고 맞은 것은 하나도 없었습니다(정답률 {f3(C['moa_acc'])}). 시아판은 주문 기록을 찾아 문맥에 넣어 정답률 {f3(C['sia_acc'])}, 기록이 아직 없는 날의 {C['missing']}건은 모두 '확인 후 안내'로 답했습니다. 모델은 같고, 근거를 넣는 구조가 달랐습니다.",
  whys=["틀린 날짜를 안내하는 것보다 '확인 후 안내'가 의뢰서의 요구에 맞습니다.", None, "같은 모델도 근거가 없으면 지어냅니다(14주)."],
  fix="모아판의 <code>ask(f\";{q}=\")</code>를 주문 기록을 찾아 넣는 <code>answer(q, orders)</code>로 바꾸고, 기록이 없으면 규칙이 '확인 후 안내'를 내게 합니다. '모른다'는 모델이 아니라 시스템이 책임집니다."),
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
{scimg(f"lv_w15_t{X}" , T["title"] + " — 연구소 식구 그림")}<div class="mission"><h3>의뢰서</h3>{say(T["who"], "think", esc(T["ask"]))}</div>
<h3>{esc(T["names"][0])}의 답안</h3>{fc(a)}<h3>{esc(T["names"][1])}의 답안</h3>{fc(b)}
<div class="panel" data-exp="{X}" aria-label="의뢰 {X.upper()} 결과 비교"><h3>두 답안을 실제로 돌린 결과</h3></div>
<div class="quiz" data-ans="{T["ans"]}" data-ch="0"><h3>함정 찾기</h3><p>{esc(T["q"])}</p><div class="opts">{ob}</div><p class="qfb" hidden data-exp="{esc(T["exp"])}"></p></div>
<details class="explain"><summary><b>고치는 법 보기</b> — Colab에서 직접 고쳐 돌려 보세요</summary><p>{T["fix"]}</p></details>
</div></section>'''

def grade_html():
    rows = "".join(f'<tr><td>{k}</td><td>{40 if k == "퀴즈" else 20}</td><td>{SCORE["sia"][k]}</td><td>{SCORE["moa"][k]}</td></tr>' for k in SCORE["sia"])
    return f'''<section id="grade" class="band"><div class="wrap stack" style="display:flex;flex-direction:column;gap:24px"><h2>채점 — 평가단 → 하루 기록표 → 초파리 검증 → 박사 판정</h2>
<h3>① 평가단 (단장 주판봇)</h3><div class="dialog">{talk([
 ("aba", "proud", f"삐빅! 평가단장 주판봇입니다! 의뢰 A는 시아판 오차 {f1(A['sia_rep'])}명, 모아판 {f1(A['moa_val'])}명 — 시아판 압승! 의뢰 B도 시아판 {f3(B['sia_rep'])}로 승! 시아판 2연속 우승 확정!"),
 ("x1", "doubt", f"잠깐요. 창고는 2년 뒤를 보고 짓는데, 시아판 숫자 {f1(A['sia_rep'])}명은 미래를 섞어서 잰 거래요. 실제로 온 2년에선 {f1(A['sia_real'])}명이에요. 그 숫자를 믿고 창고 크기를 정했으면 큰일 났어요."),
 ("x2", "think", "의뢰 B는 결과만 보면 둘 다 쓸 만해요. 그런데 시아판은 시험 정답을 보고 문턱을 골랐어요. 저희 라인은 불량이 드물어서, 다음엔 이렇게 운 좋게 안 맞을 수 있어요."),
 ("x3", "shock", f"의뢰 C는 반대예요. 모아판은 200건 모두 날짜를 지어냈어요. 맞은 게 하나도 없어요! 시아판은 모르면 '확인 후 안내'라고 해서 고객에게 틀린 날짜를 하나도 안 줬어요.")])}</div>
<h3>② 하루 기록표</h3><div class="scroll"><table class="tbl"><tr><th>항목</th><th>배점</th><th>시아판 하루</th><th>모아판 하루</th></tr>{rows}
<tr><th>합계</th><th>100</th><th>{TS}</th><th>{TM}</th></tr></table></div>
<p class="note">배점 기준(교수용 상세는 <a href="answers_final.html">기말 정답·배점표</a>): 퀴즈 문항당 4점. 의뢰는 '현장에서 쓸 수 있는 결과' 12점 + '과정과 근거(믿을 수 있는 보고)' 8점. 의뢰 A 시아판은 실제 성적은 기준선을 조금 넘었으나 보고 숫자가 1.6배 부풀려짐(결과 8 · 근거 0). 의뢰 B 시아판은 결과 12 + 근거 2. 의뢰 C 모아판은 쓸 수 없는 결과, 확신·'모른다' 비율을 숨기지 않고 보고한 부분 점수 4.</p>
<h3>③ 초파리 검증</h3><div class="dialog">{talk([
 ("fly", "doubt", f"주판봇 단장, '오차 {f1(A['sia_rep'])}명 압승'은 안 돼. 무작위로 섞으면 1959년을 보고 1957년을 맞히는 셈이야. 미래에 써 보니 두 모델 모두 15명대 — 실력은 비슷하고, 보고만 달랐어."),
 ("fly", "spark", f"그리고 기준선을 봐. '작년 × 평균 변화'만 해도 {f1(A['avg_base'])}명이야. 두 하루 모두 겨우 1명 넘었어. <b>복잡한 모델은 기준선을 넘었을 때만 의미가 있고, 얼마나 넘었는지를 함께 말해야 해.</b> 기록표 숫자는 노트북에서 직접 돌린 값과 모두 맞아."),
 ("aba", "sad", "삐… 삐빅. 2연속 우승 정정합니다. 기준선… 저도 매번 잊네요.")])}</div>
<h3>④ 박사 판정</h3><div class="dialog">{talk([
 ("dr", "proud", f"최종 보스전 결과 — 시아판 하루 {TS}점, 모아판 하루 {TM}점. 모아판의 승리다."),
 ("dr", "think", "모아판은 중간고사 뒤 '근거부터 쓰겠다'는 약속을 지켰다. 시간 순서로 나누고, 문턱을 미리 정하고, 기준선과 함께 보고했다. 다만 의뢰 C에서 사실을 모델의 기억에 맡겼다. 시아판은 개념은 여전히 정확해 RAG를 제대로 짰지만, 좋은 숫자가 나오자 그 숫자가 어떻게 나왔는지 묻지 않았다."),
 ("moa", "spark", "이겼어요! 중간고사 때 진 이유를 하나씩 고쳤더니… 그래도 의뢰 C는 14주를 다시 볼게요."),
 ("sia", "think", "9.9명이 너무 좋아서 의심을 안 했어요. 좋은 숫자일수록 먼저 의심하기 — 적어 둘게요.")])}</div></div></section>'''

HERO = f'''<header class="hero boss" id="hero"><div class="wrap two"><div>
<p class="kicker">하루봇 2 · 두뇌 편 · 15주 · 최종 보스</p>
<h1>최종 보스 — 혼자 하루 근무<br><small>시아판 하루 대 모아판 하루 · 인지 영역 9~14주</small></h1>
<p class="lead">열세 부품이 모두 찼습니다. 시아판과 모아판 하루는 진짜 하루 없이 <b>혼자 하루 근무</b>를 합니다. ① 퀴즈 10문항, ② X1·X2·X3의 현장 의뢰 세 건(함정 버전도 <b>실제로 돌린 숫자</b>입니다), ③ 평가단 → 하루 기록표 → 초파리 검증 → 박사 판정. 그리고 마지막에 진짜 하루에게 묻습니다. <b>"당신을 본뜬 두뇌를 써도 됩니까?"</b></p>
<p class="note">시험 범위: 9주 CNN 계보와 전이학습 · 10주 오토인코더와 GAN · 11주 RNN·LSTM·GRU · 12주 PyTorch와 seq2seq·어텐션 · 13주 트랜스포머 · 14주 GPT와 ChatGPT</p></div>
<div class="center">{hb2_svg("live", "smile", "big", "하루봇 2: 열세 부품이 모두 장착된 모습")}
<p class="lvline"><b class="hb-lv">Lv.1</b> · 부품 <b class="hb-cnt">0</b>/13 · 하루 패닉 <span class="panicbar"><i style="width:100%"></i></span><b class="hb-panic">100%</b></p></div></div>{chimg("ch_w15", "15주 최종 보스 — 연구소 식구 그림")}</header>'''

STORY = [("aba", "proud", "삐빅! 열세 부품 완성! 하루봇 2 단독 근무 시험을 실시합니다! 평가단장은 또 저, 주판봇!"),
         ("moa", "spark", "중간고사 땐 과정에서 졌어요. 이번엔 근거부터 쓰고, 기준선부터 그려요!"),
         ("sia", "smile", "시아판 하루 선배는 개념이 탄탄해요. 2연승 갑니다!"),
         ("haru", "think", "패닉 0%… 그런데 오늘은 제가 없는 날이에요. 저를 본뜬 두뇌가 혼자 일하는 걸 지켜보는 건, 패닉과는 다른 떨림이에요."),
         ("dr", "think", "중간고사와 같다. 결과 숫자만 보지 않는다. 그 숫자를 믿을 수 있는지, 기준선을 넘었는지, 모를 때 모른다고 하는지를 본다.")]

W = dict(week=15, file="w15_final_boss.html", nb="notebooks/w15_final_exam.ipynb", zone="최종 보스", mood="smile", item_name="최종 보스(부품 없음)",
 h1="최종 보스 — 혼자 하루 근무", h1sub="시아판 하루 대 모아판 하루 — 퀴즈, 현장 의뢰, 채점, 하루의 대답",
 three=["9~14주에 배운 인지 부품을 퀴즈 10문항과 현장 의뢰 세 건으로 점검하고, 15주 전체를 마무리합니다.",
        "현장에서 가장 비싼 실수는 '틀린 숫자를 믿는 것'입니다. 누수로 부풀린 오차, 시험 정답으로 고른 문턱, 근거 없이 지어낸 답 — 셋 다 숫자는 그럴듯합니다.",
        "시간 순서 검증, 문턱을 미리 정하기, 근거를 문맥에 넣기, 그리고 기준선과 함께 보고하기 — 딥러닝을 업무에 쓰는 마지막 점검표를 손에 쥡니다."],
 yearline="9~14주: 2012 AlexNet → 2015 ResNet → 2006·2014 오토인코더·GAN → 1997 LSTM → 2014·2015 seq2seq·어텐션 → 2017 트랜스포머 → 2018~2022 GPT·ChatGPT",
 story=STORY,
 levels=[
  dict(n=1, title="퀴즈 10문항", tag="이론 · 9~14주", open="먼저 혼자 풀어 보세요. 다 풀면 답안지를 열어 해설과 흔한 오해, 시아판·모아판의 답을 봅니다.",
       words="문항마다 고르기 → <b>답안지 열기</b> → 해설 · 흔한 오해 · 두 하루의 답", fx="", why=("", "", "9~14주의 핵심 개념을 한 문항씩 확인합니다.", "모의고사를 먼저 풀고 해설을 보는 순서입니다."),
       tryit="시아판 8문항, 모아판 9문항을 맞혔습니다.", field="현장 면접의 기술 질문도 이런 개념 확인으로 시작합니다.",
       talk=[("dr", "think", "먼저 혼자 풀어라."), ("fly", "doubt", "이번엔 숫자 해석 문항이 많아.")], panel="", codes=[],
       explain=["문항 5(GAN 균형)와 문항 7(LSTM 게이트)은 시아판이 틀렸습니다.", "문항 3(부정적 전이)은 모아판이 틀렸습니다."],
       limit="퀴즈는 개념 확인용이라 실제로 만드는 능력은 의뢰에서 봅니다.", check=("문항 3에서 먼저 할 일은?", ["전이학습을 믿는다", "처음부터 학습한 기준과 비교한다", "라벨을 줄인다"], 1, "빌려 온 경험도 기준과 비교해야 합니다.", [None, None, None])),
  dict(n=2, title=TASKS[0]["title"], tag="실습 · 11주 + 3·5주", open=TASKS[0]["ask"], words="같은 창 회귀 두 답안 → 보고 오차와 실제 미래 오차 비교 → 기준선과 비교",
       fx="학습 = 과거, 검증 = 그다음, 시험 = 미래 한 번", why=("", "", "누수가 보고 숫자를 부풀리는 장면을 실제 숫자로 봅니다.", "시험 문제를 미리 본 모의고사 점수입니다."),
       tryit=f"시아판 보고 {f1(A['sia_rep'])}명 → 실제 {f1(A['sia_real'])}명, 모아판 보고 {f1(A['moa_val'])}명 → 실제 {f1(A['moa_real'])}명, 기준선 {f1(A['avg_base'])}명.", field="시계열 예측 보고서는 시간 순서 검증과 기준선을 함께 요구합니다.",
       talk=[("x1", "think", "오차가 얼마나 될지 숫자로 알려 주세요.")], panel="a", codes=["a_sia", "a_moa"],
       explain=[TASKS[0]["exp"]], limit="창 회귀 하나를 최소제곱으로 풀어 비교했습니다.", check=(TASKS[0]["q"], TASKS[0]["opts"], 1, TASKS[0]["exp"], TASKS[0]["whys"])),
  dict(n=3, title=TASKS[1]["title"], tag="실습 · 10주 + 5주", open=TASKS[1]["ask"], words="같은 오토인코더 두 답안 → 문턱을 정한 방법 비교 → 처음 보는 자료 점수",
       fx="문턱 = 정상 학습용 오차의 95% 지점", why=("", "", "고른 자료와 잰 자료를 나누어야 보고 숫자를 믿을 수 있음을 봅니다.", "채점표를 보고 답을 고친 시험지입니다."),
       tryit=f"시아판 보고 {f3(B['sia_rep'])} → 처음 보는 자료 {f3(B['sia_new'])}, 모아판 {f3(B['moa_new'])}.", field="불량이 드문 현장일수록 시험용 불량 몇 장에 맞춘 문턱은 위험합니다.",
       talk=[("x2", "think", "실제 라인에서 몇 점이 나올지 알려 주세요.")], panel="b", codes=["b_sia", "b_moa"],
       explain=[TASKS[1]["exp"]], limit="이번 자료에서는 부풀림이 작았습니다.", check=(TASKS[1]["q"], TASKS[1]["opts"], 1, TASKS[1]["exp"], TASKS[1]["whys"])),
  dict(n=4, title=TASKS[2]["title"], tag="실습 · 14주 + 13주", open=TASKS[2]["ask"], words="같은 작은 GPT 두 답안 → 근거를 넣었나 → 모를 때 무엇을 하나",
       fx="문맥 = 검색한 기록 + 질문, 기록 없음 → '확인 후 안내'", why=("", "", "근거를 넣는 구조가 환각을 막는 장면을 봅니다.", "기억에 의존한 안내와 기록표를 펴 보고 하는 안내의 차이입니다."),
       tryit=f"모아판 정답률 {f3(C['moa_acc'])}, 시아판 {f3(C['sia_acc'])}, 기록 없는 {C['missing']}건은 '확인 후 안내'.", field="사실 항목은 시스템에서 가져오고, 모델은 문장을 다듬는 데 씁니다.",
       talk=[("x3", "shock", "틀린 날짜를 안내하면 큰일이에요.")], panel="c", codes=["c_moa", "c_sia"],
       explain=[TASKS[2]["exp"]], limit="주문 번호 8개, 배송일 26개로 줄인 작은 실험입니다.", check=(TASKS[2]["q"], TASKS[2]["opts"], 1, TASKS[2]["exp"], TASKS[2]["whys"])),
  dict(n=5, title="채점과 판정, 그리고 하루의 대답", tag="평가단 → 하루 기록표 → 초파리 검증 → 박사 판정", open="평가단 의견, 기록표, 검증, 판정 순서로 점수를 정하고, 하루에게 묻습니다.",
       words="결과 12점 + 과정·근거 8점(의뢰당), 퀴즈 문항당 4점", fx="", why=("", "", "숫자를 근거로 채점하고, 성급한 판정은 검증으로 바로잡습니다.", "심판 판정 뒤 비디오 판독입니다."),
       tryit=f"시아판 {TS}점, 모아판 {TM}점 — 모아판 승.", field="현장 평가도 결과와 과정을 함께 봅니다.",
       talk=[("aba", "proud", "시아판 2연승!"), ("fly", "doubt", "보고 숫자부터 의심해.")], panel="", codes=[],
       explain=["주판봇의 '시아판 2연승'은 초파리 검증에서 정정되었습니다."], limit="배점은 이 수업을 위해 정한 기준입니다.", check=("의뢰 A에서 시아판이 감점된 가장 큰 까닭은?", ["모델이 작아서", "무작위로 섞은 검증으로 오차를 부풀려 보고해서", "기준선보다 훨씬 나빠서"], 1, "실제 성적은 비슷했지만 보고 숫자를 믿을 수 없었습니다.", [None, None, None])),
 ],
 mission=dict(ask="세 의뢰서 모두", intro="믿을 수 있는 보고"), ai=dict(claim=f"의뢰 A는 시아판 오차가 {f1(A['sia_rep'])}명으로 모아판 {f1(A['moa_val'])}명의 절반이므로 시아판 모델이 두 배 좋습니다.", a=f"무작위로 섞은 검증이라 미래 정보가 새어 들어갔습니다. 실제 미래에서는 {f1(A['sia_real'])}명 대 {f1(A['moa_real'])}명으로 비슷하고, 둘 다 기준선 {f1(A['avg_base'])}명을 조금 넘었을 뿐입니다."),
 like=dict(same="시험은 배운 것을 처음 보는 문제에 써 보는 일입니다.", diff="사람은 모를 때 망설이지만, 모델은 근거가 없어도 같은 확신으로 답합니다. 그래서 '모른다'를 시스템이 책임져야 합니다."),
 quiz=dict(q="의뢰 C에서 모아판의 함정은?", opts=[("근거를 찾지 않고 질문만 넣어 날짜를 지어냄", None), ("모델이 너무 작음", None), ("온도가 너무 낮음", None)], ans=0),
 next_q="열다섯 주가 끝났습니다. 이제 여러분의 데이터로.",
)

META = dict(week=15, title="15주 최종 보스 — 혼자 하루 근무 · 하루봇 2 두뇌 편",
            desc="딥러닝 기본서 15주 기말고사. 시아판 하루와 모아판 하루가 9~14주 퀴즈 10문항과 X1·X2·X3의 현장 의뢰 세 건(시계열 누수, 시험 정답으로 고른 문턱, 근거 없이 지어낸 답)을 풀고, 평가단·하루 기록표·초파리 검증·박사 판정으로 채점합니다. 기준선과 함께 보고하기, 그리고 하루의 동의로 15주를 마무리합니다.",
            foot="데이터: 항공 승객 월별 기록(1949~1960, 공개 자료), 사이킷런 손글씨 숫자(8×8)에 덧칠한 불량 사진, 직접 만든 주문 번호·배송일 기호. 숫자는 모두 노트북에서 실제로 실행한 값입니다(PyTorch 2.x, CPU). 배점 기준은 이 수업을 위해 정한 것입니다.")

DEMO = {"a": "보고 오차와 실제 미래 오차, 기준선 막대", "b": "처음 보는 자료의 정상·불량 복원 오차 분포와 두 문턱", "c": "질문만 넣기 대 검색해 넣기 정답률 막대"}
WEIGHT = {1: 1.2, 2: 1.0, 3: 1.0, 4: 1.0, 5: 1.0}

def lecture_data(): return WL.lecture_data(W, CW.CELLS, DEMO, WEIGHT)

CONSENT = [
 ("dr", "think", "하루. 열다섯 주 동안 네 두뇌를 본떠 열세 부품을 만들었다. 오늘 두 두뇌가 혼자 일하는 것도 봤다. 이제 묻겠다. 당신을 본뜬 두뇌를 써도 됩니까?"),
 ("haru", "think", "처음엔 패닉이었어요. 저를 숫자로 바꾸면 제가 없어질 것 같아서요. 그런데 열다섯 주를 보니, 숫자가 된 건 제가 아니라 제가 '보고 듣고 기억하고 말하는 방법'이었어요."),
 ("haru", "smile", "네, 동의해요. 다만 네 가지를 약속해 주세요. ① 모르면 모른다고 하게 해 주세요 — 의뢰 C처럼. ② 좋은 숫자일수록 어떻게 나왔는지 먼저 확인해 주세요 — 의뢰 A·B처럼. ③ 늘 기준선과 함께 보고해 주세요. 복잡한 모델은 기준선을 넘었을 때만 의미가 있으니까요. ④ 무엇이 좋은 답인지는 끝까지 사람이 정해 주세요."),
 ("fly", "spark", "넷 다 이번 학기에 숫자로 확인한 거야. 동의서에 그대로 적을게."),
 ("aba", "smile", "삐빅… 기준선. 이번엔 진짜로 기억하겠습니다."),
 ("x1", "spark", "실루엣인 저희도 하루봇 2랑 일하게 되겠네요. 근거를 넣어 주는 건 저희 몫이고요."),
 ("sia", "smile", "기말은 졌지만, 하루 선배가 동의해 줘서 기뻐요."),
 ("moa", "smile", "중간·기말 1승 1패! 다음 학기엔 둘이 같이 만들어요."),
 ("dr", "proud", "열다섯 주의 결론은 하나다. 딥러닝은 우리가 보고, 듣고, 기억하고, 말하는 방법을 숫자로 본뜬 것이다. 그리고 그 숫자를 믿을지는 기준선, 검증, 근거, 사람이 정한다."),
]

def body():
    quiz = f'''<section id="exam-quiz" class="band"><div class="wrap stack" style="display:flex;flex-direction:column;gap:18px"><h2>① 퀴즈 10문항 — 먼저 풀고, 답안지를 연다</h2>
<p class="note">문항마다 답을 고르면 표시만 해 둡니다. 다 고른 뒤 아래 <b>답안지 열기</b>를 누르면 정답·해설·흔한 오해와 시아판·모아판 하루의 답이 나옵니다.</p>
{quiz_html()}<div class="btns"><button type="button" class="btn" id="xq-open">답안지 열기</button><span id="xq-score" class="note" aria-live="polite"></span></div></div></section>'''
    tasks = '<section id="exam-tasks"><div class="wrap"><h2>② 현장 의뢰 세 건 — 함정 찾고 고치기</h2><p class="note">두 답안 모두 노트북에서 실제로 돌렸습니다. 이번에는 결과 숫자보다 <b>그 숫자를 믿을 수 있는지</b>를 보세요. 노트북 <a href="notebooks/w15_final_exam.ipynb">w15_final_exam.ipynb</a>를 Colab에서 열어 직접 고쳐 돌려 볼 수 있습니다.</p></div></section>' + "".join(task_html(T) for T in TASKS)
    check = f'''<section id="checklist"><div class="wrap"><h2>마지막 점검표 — 딥러닝을 업무에 쓰기 전에</h2><div class="scroll"><table class="tbl"><tr><th>점검</th><th>질문</th><th>이번 학기에 본 숫자</th></tr>
<tr><td>기준선</td><td>가장 단순한 방법보다 얼마나 나은가?</td><td>항공 승객 기준선 {f1(A['avg_base'])}명 → 모델 {f1(A['moa_real'])}명 (11·15주), 바이그램 1.036 → GPT 0.150 (14주)</td></tr>
<tr><td>나누기</td><td>학습·검증·시험이 섞이지 않았나? 시간 순서는?</td><td>섞은 검증 {f1(A['sia_rep'])}명 → 실제 {f1(A['sia_real'])}명 (15주)</td></tr>
<tr><td>표준화·문턱</td><td>기준을 학습용으로만 정했나?</td><td>표준화 누락 0.447 → 0.851 (8주), 문턱을 미리 정해 {f3(B['moa_new'])} (15주)</td></tr>
<tr><td>사용 조건</td><td>시험 조건이 실제 입력과 같은가?</td><td>비껴 찍힌 사진 0.558 → 증강 0.929 (8주), 새 카메라 0.981 → 0.806 (9주)</td></tr>
<tr><td>근거</td><td>사실을 모델 기억에 맡기지 않았나? 모를 때는?</td><td>질문만 {f3(C['moa_acc'])} → 검색해 넣기 {f3(C['sia_acc'])} (15주)</td></tr>
<tr><td>사람</td><td>좋은 답의 기준을 사람이 정하고 점검하나?</td><td>말이 안 되는 답도 채점 규칙 만점 (14주 보상 해킹)</td></tr></table></div></div></section>'''
    outro = f'''<section id="outro" class="band"><div class="wrap"><h2>하루의 대답 — 동의</h2><div class="dialog">{talk(CONSENT)}</div>
<p class="next"><a href="index.html">처음 화면에서 열다섯 주 다시 보기</a> · <a href="w14_gpt_chatgpt.html">← 14주</a> · <a href="answers_final.html">교수용 기말 정답·배점표</a> · <a href="answers.html">중간 정답·배점표</a></p></div></section>'''
    refs = WL.refs(dict(refs=["이 시험의 문항과 의뢰는 9~14주 페이지의 실험을 바탕으로 새로 만들었습니다.",
        "Kaufman, S., Rosset, S., Perlich, C., &amp; Stitelman, O. (2012). Leakage in data mining: Formulation, detection, and avoidance. ACM TKDD, 6(4), 1–21.",
        "Box, G. E. P., Jenkins, G. M., Reinsel, G. C., &amp; Ljung, G. M. (2015). Time series analysis: Forecasting and control (5th ed.). Wiley.",
        "Lewis, P., et al. (2020). Retrieval-augmented generation for knowledge-intensive NLP tasks. NeurIPS 33, 9459–9474."]))
    return HERO + MD.section(15) + WL.story(dict(story_title="근무 첫날 아침", story=STORY, story_note="최종 보스전에는 부품이 없습니다. 열세 부품이 진짜 하루 없이 제대로 작동하는지 점검합니다.")) + WL.cast() + quiz + tasks + grade_html() + check + outro + refs

def build():
    js = (ROOT / "engine_w15.js").read_text(encoding="utf-8")
    nav = [("#exam-quiz", "퀴즈"), ("#exam-tasks", "의뢰"), ("#grade", "채점"), ("#outro", "하루의 대답"), ("answers_final.html", "정답·배점")]
    return page(META, body(), js, ("W15", dict(P)), nav)

def build_answers():
    rows = "".join(f'<tr><td>{i + 1}</td><td>{wk}주</td><td>{esc(opts[a])}</td><td>{esc(exp)}</td><td>{"⭕" if s == a else "❌"}</td><td>{"⭕" if m == a else "❌"}</td></tr>'
                   for i, (wk, q, opts, a, exp, myth, s, m) in enumerate(QUIZ))
    trs = "".join(f'<tr><td>{esc(T["title"])}</td><td>{esc(T["opts"][T["ans"]])}</td><td>{T["exp"]}</td><td>{T["fix"]}</td></tr>' for T in TASKS)
    body = f'''<header class="hero"><div class="wrap"><p class="kicker">하루봇 2 · 두뇌 편 · 교수용</p><h1>15주 최종 보스 — 정답·배점표</h1>
<p class="lead">수업에서 학생에게 시험 페이지를 먼저 풀게 한 뒤 쓰는 정답과 배점입니다. 배점은 바꿔 쓰셔도 됩니다. 중간고사와 같은 틀(퀴즈 40 + 의뢰 3 × 20)입니다.</p></div></header>
<section><div class="wrap"><h2>퀴즈 10문항 (문항당 4점, 40점)</h2><div class="scroll"><table class="tbl"><tr><th>#</th><th>범위</th><th>정답</th><th>해설</th><th>시아판</th><th>모아판</th></tr>{rows}</table></div></div></section>
<section class="band"><div class="wrap"><h2>현장 의뢰 세 건 (의뢰당 20점 = 결과 12 + 과정·근거 8)</h2><div class="scroll"><table class="tbl"><tr><th>의뢰</th><th>함정</th><th>실행 숫자</th><th>고치는 법</th></tr>{trs}</table></div>
<ul><li><b>결과 12점</b>: 기준선을 넘고 의뢰서의 사용 조건(2년 뒤 입고량, 불량이 드문 라인, 틀리면 안 되는 배송일)에서 쓸 수 있는 성적.</li>
<li><b>과정·근거 8점</b>: 보고한 숫자를 믿을 수 있는가 — 시간 순서 검증, 시험용과 분리해 정한 문턱, 기준선 병기, 근거가 없을 때의 처리.</li>
<li>부분 점수: A 시아판 8(결과 8 · 근거 0 — 실제 성적은 기준선을 조금 넘었으나 보고가 1.6배 부풀려짐, 기준선 없음), B 시아판 14(결과 12 · 근거 2), C 모아판 4(결과 0 · 확신과 '모른다' 비율을 숨기지 않고 보고한 근거 4).</li>
<li>설계 메모: 기말은 중간(시아판 82 · 모아판 68)과 승자가 바뀌도록 했습니다. 모아판은 중간의 약점(과정·근거)을 고쳐 이기고, 시아판은 '좋은 숫자를 의심하지 않는' 새 약점을 보입니다. 의뢰 B의 부풀림이 작았던 것도 실제로 돌린 그대로이며, 수업에서 '이번엔 운이 좋았다'는 토론 거리로 쓰세요.</li></ul></div></section>
<section><div class="wrap"><h2>합계</h2><table class="tbl"><tr><th></th><th>퀴즈</th><th>A</th><th>B</th><th>C</th><th>합계</th></tr>
<tr><td>시아판</td>{"".join(f"<td>{v}</td>" for v in SCORE["sia"].values())}<td><b>{TS}</b></td></tr>
<tr><td>모아판</td>{"".join(f"<td>{v}</td>" for v in SCORE["moa"].values())}<td><b>{TM}</b></td></tr></table>
<p class="note"><a href="w15_final_boss.html">← 시험 페이지로</a> · <a href="answers.html">중간 정답·배점표</a></p></div></section>'''
    meta = dict(week=15, title="15주 최종 보스 정답·배점표 · 하루봇 2 두뇌 편", desc="교수용 15주 기말고사 정답과 배점 기준.", foot="배점 기준은 이 수업을 위해 정한 것입니다.")
    return page(meta, body, "", None, [("w15_final_boss.html", "시험 페이지"), ("index.html", "처음 화면")])
