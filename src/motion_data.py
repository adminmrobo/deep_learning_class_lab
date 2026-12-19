# -*- coding: utf-8 -*-
"""주차별 애니메이션 대시보드 장면 (motion.js가 그림).
숫자가 들어간 장면은 out/wNN.json·out/wNN_panel.json(노트북에서 실제로 돌린 값)이나 data/*.csv에서 빌드 때 계산합니다.
식으로 원리만 보여 주는 장면(등고선, 분포 그림 등)은 캡션에 '예시'라고 밝힙니다."""
import csv, json, math, random
import numpy as np
from build import ROOT, REPO

def P(w):
    try: return json.loads((ROOT / "out" / f"w{w:02d}_panel.json").read_text(encoding="utf-8"))
    except FileNotFoundError: return {}
def r(v, d=3): return round(float(v), d)
def down(a, n=60):
    a = list(a)
    g = lambda x: float(f"{float(x):.4g}")
    if len(a) <= n: return [g(x) for x in a]
    return [g(a[int(round(i * (len(a) - 1) / (n - 1)))]) for i in range(n)]
SP = {"Bream": "도미", "Roach": "로치", "Whitefish": "화이트피시", "Parkki": "파르키", "Perch": "농어", "Pike": "강꼬치", "Smelt": "빙어"}

def fish():
    with open(REPO / "data" / "fish_market_full.csv", encoding="utf-8") as f:
        return list(csv.DictReader(f))

def digit8(k=0):
    from sklearn.datasets import load_digits
    d = load_digits(); return d.images[k] / 16.0, d.images

def kicker(): return "하루봇 2 · 두뇌 편 · 한눈에 보기"

# ---------------------------------------------------------------- 1주
def w01():
    F = fish(); raw = np.array([[float(x["length2_cm"]), float(x["height_cm"])] for x in F])
    X = (raw - raw.mean(0)) / raw.std(0); y = np.array([1 if x["species"] == "Bream" else 0 for x in F])
    w = np.zeros(2); b = 0.0; hist = [[0, 0, 0, 1, 0]]; fixes = 0
    for ep in range(1, 101):
        nf = 0
        for xk, yk in zip(X, y):
            d = (1 if xk @ w + b >= 0 else 0) - yk
            if d:
                w = w - 0.1 * d * xk; b = b - 0.1 * d; nf += 1; fixes += 1
                hist.append([r(w[0], 4), r(w[1], 4), r(b, 4), ep, fixes])
        if nf == 0: break
    pts = [[r(a, 3), r(c, 3), int(t)] for (a, c), t in zip(X, y)]
    return dict(title="1주 — 뉴런 하나가 배우기까지", kicker=kicker(), scenes=[
     dict(t="pair", name="동물의 뉴런과 인공 뉴런", lv=2, dur=8, tt="동물의 뉴런", bt="인공 뉴런",
          top=[["가지돌기", "신호를 받는 곳"], ["시냅스", "연결의 세기"], ["세포체", "모아서 더함"], ["축삭", "문턱을 넘으면 발사"]],
          bot=[["입력 x", "숫자 신호"], ["가중치 w", "곱하는 세기"], ["Σ + b", "가중합"], ["φ(u)", "활성함수 → 출력"]],
          cap=[[0, "동물의 뉴런은 여러 곳에서 신호를 받아 <b>세기만큼</b> 모으고, 문턱을 넘으면 다음으로 보냅니다."], [.55, "인공 뉴런은 이 흐름을 숫자로 바꿉니다: <b>곱하고 → 더하고 → 문턱 함수</b>. 규칙을 적는 대신 세기(가중치)를 배웁니다."]]),
     dict(t="neuron", name="뉴런 하나 — 곱하고, 더하고, 문턱", lv=3, dur=9, xs=[1.0, 0.5], ws=[0.8, -0.4], b=-0.3, act="step",
          names=["길이 x₁", "높이 x₂"], out=["0 (도미 아님)", "1 (도미)"],
          cap=[[0, "표준화한 길이 1.0, 높이 0.5인 물고기가 들어옵니다."], [.3, "입력마다 가중치를 곱합니다: 1.0×0.8 = 0.8, 0.5×(−0.4) = −0.2"], [.55, "모두 더하고 편향 −0.3을 더하면 <b>u = 0.3</b>"], [.7, "계단 함수 φ는 u ≥ 0이면 1 — 문턱을 넘었습니다."], [.85, "출력 <b>y = 1</b>. 노트북 1주 셀 'neuron'의 실행 결과와 같습니다."]]),
     dict(t="actfn", name="활성함수 도감", lv=4, dur=9, fns=["step", "sigmoid", "tanh", "relu", "gelu", "silu"],
          cap=[[0, "같은 가중합 u라도 활성함수에 따라 출력이 다릅니다."], [.3, "노란 점이 u를 −3.5에서 3.5까지 옮깁니다. <b>계단</b>은 0 아니면 1, <b>시그모이드</b>는 0~1 사이로 부드럽게, <b>ReLU</b>는 음수를 0으로."], [.75, "요즘 큰 모델은 GELU·SiLU처럼 0 근처가 매끈한 함수를 많이 씁니다."]]),
     dict(t="scatter", name="퍼셉트론 — 틀릴 때마다 직선을 옮긴다", lv=5, dur=11, pts=pts, hist=hist, cls=["나머지 6종", "도미"],
          xl="길이(표준화)", yl="높이(표준화)", xr=[-2.4, 3.3], yr=[-2.1, 2.6],
          cap=[[0, "물고기 159마리. 주황 = 도미, 파랑 = 나머지. 처음 직선은 없습니다(w = 0)."], [.1, "한 마리씩 보며 <b>틀리면</b> w ← w − ηδx 로 직선을 옮깁니다. 빨간 테두리가 지금 틀린 물고기입니다."], [.88, f"고친 횟수 {fixes}번 만에 한 바퀴 동안 하나도 틀리지 않아 멈췄습니다 — 정확도 1.000(노트북과 같은 계산)."]]),
    ])

# ---------------------------------------------------------------- 2주
def w02():
    d = P(2); ac = [e["acc"] for e in d["perch"]["8"]]; eps = [e["ep"] for e in d["perch"]["8"]]
    # 학습 뒤 시험 물고기 중 확률이 가장 고르게 나뉜 한 마리
    pt = d["p_te"]["16"]; k = min(range(len(pt)), key=lambda i: max(pt[i])); probs = pt[k]; true = d["t_te"][k]
    order = sorted(range(7), key=lambda i: -probs[i])
    sm = [[SP[d["sp"][i]], r(probs[i], 3), "yellow" if i == true else "teal", "← 정답" if i == true else ""] for i in order]
    x, w_, b_ = 2.0, 0.5, 0.0; z = w_ * x + b_; a = 1 / (1 + math.exp(-z)); L = (a - 1) ** 2
    dLa = 2 * (a - 1); daz = a * (1 - a); dLz = dLa * daz; dLw = dLz * x
    mom = d["mom"]
    def path(key): return [[r(p[0], 3), r(p[1], 3)] for p in mom[key]]
    allp = sum((mom[k2] for k2 in ("0.0", "0.5", "0.9")), [])
    xs = [p[0] for p in allp]; ys = [p[1] for p in allp]
    return dict(title="2주 — 직선 여러 개를 겹치고, 틀린 책임을 거꾸로 나눈다", kicker=kicker(), scenes=[
     dict(t="gates", name="AND · OR는 되는데 XOR는?", lv=1, dur=10,
          cap=[[0, "AND와 OR는 직선 하나로 ●(1)과 ○(0)을 가를 수 있습니다."], [.4, "XOR(둘이 다를 때만 1)는 직선을 어떻게 돌려도 한쪽에 섞입니다."], [.74, "직선 두 개를 겹치면(= 은닉 뉴런 2개) 가운데 띠로 가를 수 있습니다. 이것이 <b>다층 퍼셉트론</b>의 출발점입니다."]]),
     dict(t="net", name="다층 퍼셉트론의 학습 — 농어 vs 나머지", lv=3, dur=12, layers=[2, 8, 1], labels=["길이·높이", "은닉 8", "농어?"], outs=["농어일 확률"],
          loss=[r(1 - v, 4) for v in ac], lossy="틀린 비율(1 − 정확도)", lossk="틀린 비율", lossx=f"에포크 0 → {eps[-1]}", cycles=3,
          cap=[[0, "입력(초록) → 은닉층 8개(파랑) → 출력(노랑). 원 안의 채움은 뉴런 출력의 크기를 나타낸 그림입니다."], [.18, "앞으로 계산하고(주황), 손실의 기울기를 <b>거꾸로</b> 흘려(빨강) 모든 가중치를 고칩니다."], [.6, f"오른쪽 곡선은 노트북에서 은닉 8개로 실제로 학습할 때의 틀린 비율입니다. 마지막 정확도 {r(ac[-1], 3)}."]]),
     dict(t="graph", name="역전파 손계산 — 연쇄법칙", lv=4, dur=10,
          nodes=[["x", "x", 70, 180], ["w", "w", 70, 290], ["z", "×", 220, 220, 0, "op"], ["a", "σ", 370, 220, 0, "op"], ["L", "(a−1)²", 530, 220]],
          edges=[["x", "z"], ["w", "z"], ["z", "a"], ["a", "L"]],
          fwd={"x": "x = 2", "w": "w = 0.5", "z": f"z = {z:.1f}", "a": f"a = {a:.3f}", "L": f"L = {L:.3f}"},
          bwd={"L": "∂L/∂L = 1", "a": f"∂L/∂a = {dLa:.3f}", "z": f"∂L/∂z = {dLz:.3f}", "w": f"∂L/∂w = {dLw:.3f}", "x": ""},
          cap=[[0, "작은 예: z = w·x, a = σ(z), 손실 L = (a − 1)². 값을 앞으로 계산합니다."], [.5, f"거꾸로: ∂L/∂a = 2(a−1) = {dLa:.3f}, σ′ = a(1−a) = {daz:.3f}을 곱해 ∂L/∂z = {dLz:.3f}, x = 2를 곱해 <b>∂L/∂w = {dLw:.3f}</b>."], [.9, "기울기가 음수이니 w를 <b>키우면</b> 손실이 줄어듭니다. 층이 많아도 이 곱하기를 층마다 이어 갈 뿐입니다."]]),
     dict(t="paths", name="모멘텀 — 관성을 더하면 더 빨리", lv=5, dur=10, xr=[min(xs) - .3, max(xs) + .3], yr=[min(ys) - .3, max(ys) + .3],
          series=[["모멘텀 0", "cyan", path("0.0"), f"목표 도달 {mom['0.0_first']}걸음"], ["모멘텀 0.5", "teal", path("0.5"), f"{mom['0.5_first']}걸음"], ["모멘텀 0.9", "orange", path("0.9"), f"{mom['0.9_first']}걸음"]],
          xl="가중치 하나", yl="다른 가중치 하나",
          cap=[[0, "노트북에서 실제로 기록한 가중치 두 개의 이동 경로입니다(점은 일부만 골라 그림)."], [.5, f"관성(모멘텀) 0.9를 더하면 목표 근처까지 {mom['0.9_first']}걸음 — 관성 없이 {mom['0.0_first']}걸음보다 약 {mom['0.0_first'] // max(1, mom['0.9_first'])}배 빠릅니다."]]),
     dict(t="bars", name="소프트맥스 — 7종의 확률", lv=6, dur=8, rows=sm, max=1, dec=3, title="학습한 7종 분류기가 시험 물고기 한 마리에 준 확률",
          cap=[[0, "출력층 7개의 점수를 소프트맥스로 바꾸면 모두 0~1이고 합이 1인 확률이 됩니다."], [.6, "교차 엔트로피 손실 = −log(정답 종의 확률). 정답 종의 확률을 키우도록 학습합니다. 시험 물고기 중 가장 헷갈린 한 마리를 골랐습니다."]]),
    ])

# ---------------------------------------------------------------- 3주
def w03():
    d = P(3); reg = d["reg"]
    pts = [[r(a, 1), r(b, 0)] for a, b in zip(reg["L"], reg["W"])]
    lin = [[r(a, 1), r(b, 1)] for a, b in zip(reg["xs"], reg["lin"]) if -300 <= b <= 1750]
    lg = [[r(a, 1), r(b, 1)] for a, b in zip(reg["xs"], reg["log"]) if b <= 1750]
    x, w, b, t = 3, 2, 1, 10; y = w * x + b; L = (y - t) ** 2
    return dict(title="3주 — 도구를 손에 쥔다", kicker=kicker(), scenes=[
     dict(t="tensor", name="텐서 — 숫자를 담는 상자", lv=2, dur=9,
          cap=[[0, "숫자 하나(스칼라)부터 시작해 줄(벡터), 표(행렬), 표를 겹친 상자(3차 텐서)로 늘어납니다."], [.85, "모양(shape)은 축마다 몇 개가 있는지 적은 것입니다. 딥러닝의 입력·가중치·출력은 모두 텐서입니다."]]),
     dict(t="graph", name="자동 미분 — 계산을 녹화해 거꾸로 재생", lv=4, dur=10,
          nodes=[["x", "x", 70, 150], ["w", "w", 70, 250], ["m", "×", 200, 200, 0, "op"], ["b", "b", 200, 310], ["y", "+", 330, 230, 0, "op"], ["L", "(y−t)²", 500, 230]],
          edges=[["x", "m"], ["w", "m"], ["m", "y"], ["b", "y"], ["y", "L"]],
          fwd={"x": "x = 3", "w": "w = 2", "m": "w·x = 6", "b": "b = 1", "y": "y = 7", "L": f"L = {L}"},
          bwd={"L": "1", "y": f"∂L/∂y = {2 * (y - t)}", "m": f"{2 * (y - t)}", "b": f"∂L/∂b = {2 * (y - t)}", "w": f"∂L/∂w = {2 * (y - t) * x}", "x": ""},
          cap=[[0, "GradientTape 안에서 계산하면 프레임워크가 연산 순서를 녹화합니다(정답 t = 10)."], [.5, f"녹화를 거꾸로 재생하며 연쇄법칙으로 곱합니다: ∂L/∂y = 2(y − t) = {2 * (y - t)}, ∂L/∂w = {2 * (y - t)}×x = {2 * (y - t) * x}."], [.9, "2주에 손으로 하던 역전파를 이제 <b>tape.gradient</b> 한 줄이 대신합니다."]]),
     dict(t="xy", name="자동 미분으로 회귀 — 길이로 무게", lv=5, dur=9, pts=pts, xr=[0, 70], yr=[-300, 1750], xl="길이(cm)", yl="무게(g)",
          fits=[["직선 w·x + b", "orange", lin], ["로그 공간에서 맞춘 곡선", "yellow", lg]],
          cap=[[0, "물고기 158마리의 길이와 무게(노트북 데이터)."], [.4, "자동 미분으로 직선을 맞추면 작은 물고기에서 무게가 음수가 됩니다."], [.6, "log 길이 → log 무게로 맞추면 곡선이 데이터를 따라갑니다. 두 곡선 모두 노트북에서 학습한 값입니다."]]),
     dict(t="flow", name="Keras Sequential — 2주 분류기를 몇 줄로", lv=6, dur=8,
          blocks=[["Input", "(6,)", .35, 1, "green"], ["Dense 16", "sigmoid · 112개", .75, 3, "cyan"], ["Dense 7", "softmax · 119개", .5, 2, "yellow"], ["출력", "7종 확률", .4, 1, "orange"]],
          note="매개변수 6×16+16 = 112, 16×7+7 = 119 → 합계 231개",
          cap=[[0, "층을 차례로 쌓기만 하면 됩니다: 입력 6개(무게·길이 셋·높이·너비) → 은닉 16 → 출력 7."], [.7, "compile(최적화기·손실) → fit(학습) → predict(추론). 나머지는 프레임워크가 맡습니다."]]),
    ])

# ---------------------------------------------------------------- 4주
def w04():
    d = P(4)
    def ser(dd, cols, n=30): return [[k, c, down(v, n)] for (k, v), c in zip(dd.items(), cols)]
    return dict(title="4주 — 내려가는 길을 고른다", kicker=kicker(), scenes=[
     dict(t="descent", name="학습률 — 너무 작게, 알맞게, 너무 크게", lv=1, dur=10, kind="convex", steps=12,
          runs=[[0.1, "cyan", 2.6, "η = 0.1 (느림)"], [0.7, "teal", -2.6, "η = 0.7 (알맞음)"], [2.05, "red", 2.4, "η = 2.05 (튐)"]],
          cap=[[0, "손실 J(w) = w²/2 위에서 기울기 반대로 걷습니다: w ← w − η·w. (식으로 계산한 예시)"], [.5, "η가 작으면 한참 걸리고, 2보다 크면 골짜기를 건너뛰며 점점 멀어집니다."]]),
     dict(t="descent", name="울퉁불퉁한 손실 — 출발점에 따라 다른 골짜기", lv=1, dur=9, kind="nonconvex",
          runs=[[0.1, "orange", -1.9, "왼쪽 출발"], [0.1, "teal", .5, "가운데 출발"]], steps=22,
          cap=[[0, "볼록하지 않은 손실은 골짜기가 여럿입니다(식으로 계산한 예시)."], [.5, "같은 학습률이라도 출발점이 다르면 다른 골짜기에 멈춥니다 — 깊은 신경망의 손실 면도 이렇게 울퉁불퉁합니다."]]),
     dict(t="contour", name="표준화 전 — 길쭉한 골짜기에서 지그재그", lv=2, dur=9, a=1, b=20, runs=[["sgd", .09, 0, "경사하강 η = 0.09"]], steps=40,
          cap=[[0, "특징의 눈금이 다르면 손실 면이 길쭉해집니다(식으로 계산한 예시)."], [.4, "가파른 방향에 맞춘 걸음은 완만한 방향으로는 거의 못 갑니다 — 지그재그."]]),
     dict(t="contour", name="표준화 후 — 둥근 골짜기로 곧장", lv=2, dur=7, a=1, b=1.3, runs=[["sgd", .5, 0, "경사하강 η = 0.5"]], steps=20, yr=[-3.5, 3.5],
          cap=[[0, "표준화하면 손실 면이 둥글어져 큰 걸음으로 곧장 내려갑니다. 노트북에서는 길쭉함이 861배 → 1배였습니다."]]),
     dict(t="lines", name="배치 · 미니배치 · 확률적", lv=3, dur=9, log=True, series=ser(d["batch"], ["cyan", "teal", "orange"]), xl="에포크", yl="손실(로그)",
          cap=[[0, "한 번에 몇 마리를 보고 고칠지에 따라 같은 30에포크의 손실이 달라집니다(노트북 실제 기록)."], [.6, "전체를 다 보고 한 번 고치는 배치는 느리고, 미니배치·확률적은 자주 고쳐 빨리 내려갑니다."]]),
     dict(t="lines", name="동적 학습률 — 처음엔 성큼, 나중엔 살살", lv=4, dur=8, series=ser(d["lr"], ["cyan", "teal", "orange", "yellow"]), xl="에포크", yl="학습률", dec=3,
          cap=[[0, "고정·계단·지수·코사인 일정(노트북 설정값). 학습이 진행될수록 걸음을 줄입니다."]]),
     dict(t="lines", name="깊어지면 사라지는 기울기", lv=5, dur=9, log=True, series=ser(d["grads"], ["red", "orange", "cyan", "teal", "yellow"], 11), xl="층(출력 → 입력)", yl="기울기 크기(로그)",
          cap=[[0, "10층 신경망에서 층마다 기울기 크기(노트북 실제 측정)."], [.6, "시그모이드는 도함수가 0.25 이하라 곱할수록 작아집니다. tanh + Glorot, ReLU + He는 크기가 유지됩니다."]]),
    ])

# ---------------------------------------------------------------- 5주
def w05():
    d = P(5); H = d["H"]; base = H["규제 없음"]; vl = base["val_loss"]; best = min(range(len(vl)), key=lambda i: vl[i])
    cols = ["cyan", "teal", "violet", "orange", "pink", "yellow"]
    J = [[k, c, down(v, 16)] for (k, v), c in zip(d["J"].items(), cols)]
    es = H["조기 종료"]
    return dict(title="5주 — 덜 외우고 더 맞힌다", kicker=kicker(), scenes=[
     dict(t="contour", name="최적화기 여섯 — 같은 골짜기, 다른 길", lv=1, dur=11, a=1, b=12, steps=60,
          runs=[["sgd", .08], ["momentum", .012], ["nag", .012], ["adagrad", 1.2], ["rmsprop", .12], ["adam", .25]],
          cap=[[0, "같은 길쭉한 골짜기에서 여섯 방법이 출발합니다(식으로 계산한 예시 — 학습률은 그림이 잘 보이게 고름)."], [.35, "모멘텀·네스테로프는 관성으로 빨리 가지만 지나쳤다 돌아오고, AdaGrad·RMSProp·Adam은 방향마다 걸음을 따로 맞춥니다."]]),
     dict(t="lines", name="최적화기 여섯 — 노트북의 실제 손실", lv=1, dur=9, log=True, series=J, xl="걸음(300)", yl="손실(로그)",
          cap=[[0, "물고기 회귀에서 저마다 가장 좋은 학습률로 300걸음 돌린 실제 손실입니다."], [.6, "모멘텀이 가장 먼저 목표에 닿고(66걸음), SGD·AdaGrad·RMSProp은 300걸음 안에 닿지 못했습니다."]]),
     dict(t="lines", name="외우기 시작하는 순간 — 학습 이력", lv=3, dur=10, series=[["학습 손실", "teal", down(base["loss"], 40)], ["검증 손실", "orange", down(vl, 40)]],
          mark=[round(best * 39 / (len(vl) - 1)), f"{best + 1}에포크: 검증 손실 최저 {vl[best]:.3f}"], xl="에포크(200)", yl="손실",
          cap=[[0, "손글씨 학습용 300장으로 200에포크 학습한 실제 기록입니다."], [.55, f"학습 손실은 계속 내려가지만 검증 손실은 {best + 1}에포크 뒤로 올라갑니다 — <b>과적합</b>. 학습용만 외우기 시작했습니다."]]),
     dict(t="net", name="드롭아웃 — 학습 때마다 뉴런을 무작위로 끈다", lv=5, dur=10, layers=[6, 8, 8, 4], drop=.5, cycles=4, back=False,
          labels=["입력", "은닉 1", "은닉 2", "출력"],
          cap=[[0, "학습 한 번마다 은닉 뉴런 절반을 무작위로 끕니다(× 표시, p = 0.5)."], [.3, "어느 뉴런이 꺼져도 맞히도록 배우니 한 뉴런에 기대지 않습니다. 남은 뉴런 출력은 1/(1−p) = 2배로 키웁니다."], [.75, "판정(추론) 때는 모두 켭니다."]]),
     dict(t="lines", name="나빠지면 멈춘다 — 조기 종료", lv=6, dur=9, series=[["규제 없음 · 검증 손실", "orange", down(vl, 30)], ["조기 종료 · 검증 손실", "teal", down(es["val_loss"], 6) + [None] * 24]],
          mark=[5, f"{len(es['val_loss'])}에포크에서 멈춤"], xl="에포크(200)", yl="검증 손실",
          cap=[[0, "검증 손실이 15에포크 연속 나아지지 않으면 멈추고, 가장 좋았던 가중치로 되돌립니다(실제 기록)."], [.7, "학습 시간도 줄고, 외우기 전에 멈춥니다."]]),
     dict(t="dist", name="배치 정규화 — 층마다 눈금을 다시 맞춘다", lv=7, dur=9,
          cap=[[0, "층을 지날 때마다 출력의 평균과 퍼짐이 제각각입니다(그림으로 본 원리)."], [.5, "미니배치마다 평균 0, 표준편차 1로 맞춘 뒤 γ·β로 다시 조절합니다. 10층 시그모이드가 0.094 → 0.928로 학습됐습니다."]]),
    ])

# ---------------------------------------------------------------- 6주
def w06():
    d = P(6); x0 = d["x0"]
    img = [[int(v) for v in row] for row in x0]
    hi = max(max(rw) for rw in img)
    small = [[1, 2, 0, 1, 3], [0, 1, 3, 2, 1], [2, 0, 1, 1, 0], [1, 3, 2, 0, 2], [0, 1, 1, 2, 1]]
    pool = [[1, 3, 2, 0], [4, 6, 1, 2], [0, 2, 5, 7], [1, 1, 3, 4]]
    return dict(title="6주 — 훑어보는 필터", kicker=kicker(), scenes=[
     dict(t="conv", name="합성곱 — 작은 창을 밀며 곱해 더한다", lv=2, dur=13, img=img, k=[[-1, 0, 1], [-1, 0, 1], [-1, 0, 1]], lo=0, hi=hi,
          cap=[[0, "손글씨 8×8(밝기 0~16, 노트북의 실제 사진)에 세로 경계를 찾는 3×3 필터를 겹칩니다."], [.15, "창 안의 숫자 <b>9개</b>를 필터와 하나씩 곱해 더한 값이 출력 한 자리가 됩니다. 창을 한 자리씩 밀며 반복합니다."], [.8, "출력 6×6에서 크게 나온 자리가 '왼쪽은 어둡고 오른쪽은 밝은' 세로 경계입니다."]]),
     dict(t="conv", name="패딩과 보폭 — 출력 크기 정하기", lv=3, dur=9, img=small, k=[[1, 0, 1], [0, 1, 0], [1, 0, 1]], pad=1, stride=2, lo=0, hi=3,
          cap=[[0, "가장자리에 0을 한 겹(패딩 1) 두르고, 창을 두 자리씩(보폭 2) 옮깁니다."], [.5, "출력 크기 = (N + 2P − K) / S + 1 = (5 + 2 − 3) / 2 + 1 = <b>3</b>."]]),
     dict(t="conv", name="최대 풀링 — 4×4를 2×2로 요약", lv=5, dur=7, img=pool, ks=2, stride=2, mode="max", lo=0, hi=7,
          cap=[[0, "2×2 창마다 가장 큰 값 하나만 남깁니다. 무늬가 한 자리쯤 움직여도 같은 값이 남기 쉽습니다."]]),
     dict(t="conv", name="평균 풀링", lv=5, dur=6, img=pool, ks=2, stride=2, mode="avg", lo=0, hi=7,
          cap=[[0, "평균 풀링은 창 안의 평균을 남깁니다(1998년 LeNet-5가 쓴 방식)."]]),
     dict(t="flow", name="작은 CNN 한 대 — 모양과 매개변수", lv=6, dur=9,
          blocks=[["입력", "8×8×1", .4, 1, "green"], ["합성곱 8", "8×8×8 · 80", .4, 6, "cyan"], ["풀링", "4×4×8", .22, 6, "teal"], ["합성곱 16", "4×4×16 · 1,168", .22, 6, "cyan"], ["풀링", "2×2×16", .12, 6, "teal"], ["펴기 → 10", "64 → 10 · 650", .5, 1, "yellow"]],
          note="합계 1,898개 — 같은 일을 Dense로 하면 수만 개",
          cap=[[0, "합성곱과 풀링을 번갈아 쌓아 사진을 점점 작고 깊게 만든 뒤, 마지막에 펴서 10종을 고릅니다(6주 실습 모델)."], [.6, "필터를 사진 어디서나 다시 쓰니(가중치 공유) 매개변수가 적습니다."]]),
    ])

# ---------------------------------------------------------------- 7주
def w07():
    d = P(7); H = d["H"]; cols = ["orange", "teal", "cyan", "violet"]
    g = d["grow"]
    return dict(title="7주 — 첫 CNN, LeNet-5", kicker=kicker(), scenes=[
     dict(t="flow", name="LeNet-5 — 층마다 모양", lv=2, dur=11, gap=10,
          blocks=[["입력", "32×32×1", .95, 1, "green"], ["C1", "28×28×6", .85, 6, "cyan"], ["S2", "14×14×6", .45, 6, "teal"], ["C3", "10×10×16", .34, 6, "cyan"], ["S4", "5×5×16", .2, 6, "teal"], ["C5", "120", .62, 1, "yellow"], ["F6", "84", .45, 1, "yellow"], ["출력", "10", .2, 1, "orange"]],
          cap=[[0, "합성곱(C)과 풀링(S)을 두 번 거치며 32×32 사진이 5×5×16으로 작아지고 깊어집니다."], [.6, "C5부터는 120 → 84 → 10으로 완전 연결되어 숫자 10개 중 하나를 고릅니다."]]),
     dict(t="bars", name="어디에 매개변수가 많나", lv=2, dur=8, fmt="big", unit="",
          rows=[["C1 (5×5×1+1)×6", 156, "cyan"], ["C3 (5×5×6+1)×16", 2416, "cyan"], ["C5 (5×5×16+1)×120", 48120, "yellow", "78%"], ["F6 120×84+84", 10164, "yellow"], ["출력 84×10+10", 850, "orange"]], lw=210,
          cap=[[0, "층마다 매개변수 수를 손으로 세면 합계 61,706개 — 노트북의 model.summary()와 같습니다."], [.6, "C5 한 층이 78%를 차지합니다. 합성곱 층(C1·C3)은 필터를 다시 쓰니 작습니다."]]),
     dict(t="lines", name="1998년식 대 요즘식 — 검증 정확도", lv=3, dur=9, series=[[k.split(" ")[0] if "(" not in k else k, c, down(v["val_accuracy"], 64)] for (k, v), c in zip(list(H.items())[:2], cols)], xl="에포크", yl="검증 정확도", dec=2,
          cap=[[0, "tanh·평균 풀링(1998년식)과 ReLU·최대 풀링(요즘식)의 실제 학습 기록입니다."], [.6, "이 작은 데이터에서는 둘이 비슷합니다(시험 0.952 대 0.942). 새 방식이 늘 이기지는 않습니다."]]),
     dict(t="bars", name="학습용을 늘리면 누가 더 자라나", lv=5, dur=8, max=1, dec=3,
          rows=[["MLP · 300장", r(g["MLP|300"]), "cyan"], ["MLP · 700장", r(g["MLP|700"]), "cyan"], ["LeNet-5 · 300장", r(g["LeNet-5|300"]), "teal"], ["LeNet-5 · 700장", r(g["LeNet-5|700"]), "yellow"]],
          cap=[[0, "학습용 사진을 300장에서 700장으로 늘린 실제 시험 정확도입니다."], [.6, f"MLP는 +{g['MLP|700'] - g['MLP|300']:.3f}, LeNet-5는 +{g['LeNet-5|700'] - g['LeNet-5|300']:.3f}. 구조가 클수록 데이터가 늘 때 더 자랍니다."]]),
    ])

# ---------------------------------------------------------------- 8주 · 15주 (시험)
def exam_flow(note):
    return dict(t="flow", name="시험 순서", dur=9, gap=8,
                blocks=[["퀴즈 10", "40점", .5, 1, "cyan"], ["의뢰 A", "20점", .5, 1, "teal"], ["의뢰 B", "20점", .5, 1, "teal"], ["의뢰 C", "20점", .5, 1, "teal"], ["평가단", "주판봇", .5, 1, "orange"], ["기록표", "하루", .5, 1, "yellow"], ["검증", "초파리", .5, 1, "red"], ["판정", "박사", .5, 1, "violet"]],
                note=note, cap=[[0, "퀴즈 → 현장 의뢰 세 건(한쪽 답안에 함정) → 평가단 → 하루 기록표 → 초파리 검증 → 박사 판정 순서입니다."], [.6, "의뢰는 결과 12점 + 과정·근거 8점. 함정 버전도 실제로 돌린 숫자입니다."]])
def w08():
    return dict(title="8주 — 중간 보스: 첫 출근 시험", kicker="하루봇 2 · 두뇌 편 · 중간 보스", scenes=[
     exam_flow("감각 영역 1~7주 범위"),
     dict(t="bars", name="의뢰 A — 표준화를 빠뜨리면", dur=8, max=1, dec=3, rows=[["시아판(표준화 없음)", .447, "orange"], ["모아판(표준화)", .851, "teal"]], ref=[.362, "기준선 0.362"],
          cap=[[0, "같은 구조·같은 학습률. 표준화 두 줄의 차이가 시험 정확도 0.447 대 0.851을 만들었습니다."]]),
     dict(t="bars", name="의뢰 C — 비껴 찍힌 고객 사진", dur=8, max=1, dec=3, rows=[["모아판(증강 없음)", .558, "orange"], ["시아판(좌우 이동 증강)", .929, "teal"]],
          cap=[[0, "고객 사진 4,985장에서의 실제 정확도. 시험 조건을 실제 사용 조건과 같게 만들어야 현장 성적을 압니다."]]),
     dict(t="bars", name="합계 — 시아판 승", dur=7, max=100, dec=0, unit="점", rows=[["시아판 하루", 82, "teal"], ["모아판 하루", 68, "pink"]],
          cap=[[0, "퀴즈 36 + 6 + 20 + 20 = 82점 대 28 + 20 + 14 + 6 = 68점. 결과가 비슷해도 과정에서 갈렸습니다."]]),
    ])

def w15():
    d = json.loads((ROOT / "out" / "w15_panel.json").read_text(encoding="utf-8")); A, B, Cc = d["a"], d["b"], d["c"]
    return dict(title="15주 — 최종 보스: 혼자 하루 근무", kicker="하루봇 2 · 두뇌 편 · 최종 보스", scenes=[
     exam_flow("인지 영역 9~14주 범위"),
     dict(t="bars", name="의뢰 A — 보고한 오차 대 실제 미래", dur=10, unit="명", dec=1, max=36,
          rows=[["시아판 보고(섞은 검증)", r(A["sia_rep"], 1), "#fdba74"], ["시아판 실제 미래", r(A["sia_real"], 1), "orange"], ["모아판 보고(1958년)", r(A["moa_val"], 1), "#5eead4"], ["모아판 실제 미래", r(A["moa_real"], 1), "teal"], ["기준선 작년×평균 변화", r(A["avg_base"], 1), "#64748b"]], lw=190,
          cap=[[0, "달을 무작위로 섞어 검증하면 미래 정보가 새어 들어가 오차가 작게 보고됩니다."], [.6, f"실제로 온 2년에서는 두 모델 모두 15명대 — 기준선 {A['avg_base']:.1f}명보다 1명 남짓 나을 뿐입니다. <b>복잡한 모델은 기준선을 넘었을 때만 의미가 있습니다.</b>"]]),
     dict(t="hist", name="의뢰 B — 문턱은 미리 정한다", dur=10, a=B["eok"], b=B["ebad"], hi=.08, an="정상 제품 297장", bn="불량 297장", xl="복원 오차(처음 보는 자료)",
          th=[[B["th_sia"], f"시아 문턱 {B['th_sia']:.4f}", "orange"], [B["th_moa"], f"모아 문턱 {B['th_moa']:.4f}", "teal"]],
          cap=[[0, "오토인코더가 되살리지 못한 정도(복원 오차)의 실제 분포입니다."], [.6, f"시아판은 시험 정답을 보고 문턱을 골랐고(보고 {B['sia_rep']:.3f} → 새 자료 {B['sia_new']:.3f}), 모아판은 정상 학습용의 95% 지점으로 미리 정했습니다({B['moa_new']:.3f})."]]),
     dict(t="bars", name="의뢰 C — 근거를 넣었나", dur=8, max=1, dec=3, rows=[["모아판: 질문만 넣기", r(Cc["moa_acc"]), "orange"], ["시아판: 기록 찾아 넣기(RAG)", r(Cc["sia_acc"]), "teal"]], lw=200,
          cap=[[0, f"같은 작은 GPT. 근거 없이 물으면 200건 모두 날짜를 지어냈고, 기록을 찾아 넣으면 모두 맞았습니다. 기록 없는 {Cc['missing']}건은 '확인 후 안내'."]]),
     dict(t="bars", name="합계 — 모아판 승", dur=7, max=100, dec=0, unit="점", rows=[["시아판 하루", 74, "teal"], ["모아판 하루", 80, "pink"]],
          cap=[[0, "중간고사의 약점(과정·근거)을 고친 모아판이 이겼습니다. 하루는 네 가지 조건으로 동의합니다."]]),
    ])

# ---------------------------------------------------------------- 9주
def w09():
    d = P(9); fam = d["family"]; TL = d["TL"]
    _, imgs = digit8(); im = imgs[3] / 16.0
    from scipy.signal import convolve2d
    ker = [np.array([[-1, 0, 1]] * 3), np.array([[-1, -1, -1], [0, 0, 0], [1, 1, 1]]), np.array([[0, 1, 1], [-1, 0, 1], [-1, -1, 0]]), np.ones((3, 3)) / 9]
    chs = []
    for k in ker:
        m = np.abs(convolve2d(im, k, mode="same")); m = m / (m.max() or 1); chs.append([[r(v, 2) for v in row] for row in m])
    return dict(title="9주 — 경험을 빌려 본다: CNN 계보와 전이학습", kicker=kicker(), scenes=[
     dict(t="bars", name="ImageNet 대회 — 오류율이 내려온 길", lv=1, dur=10, unit="%", dec=1, max=30,
          rows=[["2010 (CNN 이전)", 28.2, "#64748b"], ["2011 (CNN 이전)", 25.8, "#64748b"], ["2012 AlexNet", 16.4, "cyan"], ["2013 ZFNet", 11.7, "cyan"], ["2014 VGG", 7.3, "teal"], ["2014 GoogLeNet", 6.7, "teal"], ["2015 ResNet", 3.6, "yellow"]], ref=[5.1, "사람 약 5.1%"], lw=150,
          cap=[[0, "ILSVRC 상위 5개 오류율(각 대회·논문 보고값). 2012년 CNN이 들어오며 한 번에 크게 내려갔습니다."], [.7, "2015년 ResNet은 사람이 직접 분류한 실험값(약 5.1%)보다 낮아졌습니다."]]),
     dict(t="bars", name="네 모델의 매개변수", lv=1, dur=8, fmt="big", log=True, rows=[[k, v[0], c] for (k, v), c in zip(fam.items(), ["cyan", "orange", "yellow", "teal"])],
          cap=[[0, "Keras로 직접 세어 본 매개변수 수(로그 눈금). VGG16이 1억 3,800만 개로 가장 큽니다."], [.6, "ResNet50은 VGG16의 약 1/5, MobileNetV2는 1/39로도 더 좋은 성적을 냅니다 — 크기보다 설계."]]),
     dict(t="rf", name="VGG — 3×3을 겹치면 넓게 본다", lv=2, dur=9,
          cap=[[0, "작은 3×3 필터 두 장을 겹치면 입력의 5×5를 보는 것과 같습니다."], [.78, "가중치는 더 적고(18C² 대 25C²) 비선형 함수는 한 번 더 들어갑니다."]]),
     dict(t="layers3d", name="1×1 합성곱 — 넓게가 아니라 깊게 본다", lv=3, dur=12, chs=chs, ws=[.6, -.3, .5, .4], names=["C1 세로", "C2 가로", "C3 대각", "C4 흐림"],
          cap=[[0, "채널 4장(손글씨에 필터 넷을 씌운 실제 특징 지도)을 겹쳐 놓았습니다."], [.12, "1×1 필터는 한 자리를 <b>깊이 방향으로</b> 꿰뚫어 채널 값마다 가중치를 곱해 더합니다."], [.6, "크기는 8×8 그대로, 채널 4장이 1장으로 합쳐집니다. GoogLeNet은 이렇게 채널을 먼저 줄여 계산을 9.7배 아꼈습니다."]]),
     dict(t="flow", name="ResNet — 입력을 출력에 더하는 지름길", lv=4, dur=9, blocks=[["x", "입력", .35, 1, "green"], ["3×3 합성곱", "F의 첫 층", .55, 2, "cyan"], ["ReLU", "", .3, 1, "teal"], ["3×3 합성곱", "F의 둘째 층", .55, 2, "cyan"], ["F(x) + x", "더하기", .4, 1, "yellow"], ["ReLU", "출력", .3, 1, "teal"]],
          skip=[[0, 4, "+ x (지름길)"]],
          cap=[[0, "층이 배울 것은 '입력과의 차이' F(x)뿐이고, 입력 x는 지름길로 그대로 더해집니다."], [.5, "기울기도 지름길로 바로 흐르니, 노트북에서 50층 일반 신경망은 학습 정확도 0.117, 잔차 신경망은 1.0이었습니다."]]),
     dict(t="bars", name="전이학습 — 정답 20장으로", lv=6, dur=8, max=1, dec=3, rows=[["처음부터 학습", TL["처음부터|20"], "#64748b"], ["눈 고정(옛 카메라 경험)", TL["눈 고정|20"], "teal"], ["미세 조정", TL["미세 조정|20"], "yellow"]], ref=[.806, "옛 모델 그대로 0.806"], lw=190,
          cap=[[0, "새 카메라 사진에 정답 20장만 있을 때의 실제 정확도입니다."], [.6, "빌린 경험이 처음부터보다 훨씬 낫지만, 20장에서는 옛 모델을 그대로 쓰는 것(0.806)보다도 낮았습니다 — 비교 기준을 꼭 함께 봅니다."]]),
    ])

# ---------------------------------------------------------------- 10주
def w10():
    d = P(10); orig = d["orig"][0]; rec = d["rec"]["2"][0]
    ms = d["mse"]
    return dict(title="10주 — 요약해 기억하고 떠올린다", kicker=kicker(), scenes=[
     dict(t="ae", name="오토인코더 — 64개를 2개로 줄였다 되살리기", lv=1, dur=10, orig=[r(v, 2) for v in orig], rec=[r(v, 2) for v in rec], code=2, mse=None,
          cap=[[0, "8×8 손글씨(숫자 64개)를 인코더가 점점 줄입니다."], [.4, "가운데 <b>요약 2개</b>만 남깁니다. 이것이 잠재 공간의 좌표입니다."], [.55, "디코더가 요약 2개만으로 64개를 되살립니다. 오른쪽은 노트북에서 실제로 되살린 그림이라 흐릿합니다."]]),
     dict(t="bars", name="요약을 몇 개로 할까", lv=2, dur=8, dec=4, max=.08, rows=[["요약 2개", r(ms["2"], 4), "orange"], ["요약 4개", r(ms["4"], 4), "yellow"], ["요약 8개", r(ms["8"], 4), "teal"], ["요약 16개", r(ms["16"], 4), "cyan"]], ref=[r(d["base"], 4), "평균 그림 하나 0.0738"],
          cap=[[0, "요약 크기별 복원 오차(평균 제곱 오차, 실제 값). 작을수록 잘 되살린 것입니다."], [.6, "요약이 클수록 잘 되살리지만, 너무 크면 '요약'이 아니게 됩니다."]]),
     dict(t="hist", name="불량 찾기 — 되살리지 못하면 이상하다", lv=3, dur=10, a=d["eok"], b=d["ebad"], hi=.08, an="정상 597장", bn="덧칠한 불량 597장", xl="복원 오차",
          th=[[d["th"], f"문턱 {d['th']:.4f}", "yellow"]],
          cap=[[0, "정상만 보고 배운 오토인코더는 불량을 잘 되살리지 못합니다(실제 복원 오차 분포)."], [.6, "문턱을 넘으면 불량으로 판정: 불량 잡기 0.826, 정상을 불량으로 잘못 부름 0.077."]]),
     dict(t="gan", name="GAN — 위조범과 감별사의 경쟁", lv=5, dur=12, rounds=4,
          cap=[[0, "G는 무작위 숫자로 가짜를 만들고, D는 진짜와 가짜를 가립니다(그림으로 본 원리)."], [.5, "번갈아 배울수록 가짜의 분포가 진짜 쪽으로 옮겨 갑니다."], [.85, "끝내 겹치면 D는 가짜에도 0.5를 줍니다. 그래서 가짜를 가리는 일은 따로 정답이 있는 판별기로 합니다."]]),
    ])

# ---------------------------------------------------------------- 11주
def w11():
    d = P(11); y = d["y"]; sp = d["split"]; pd_ = d["PD"]["창 회귀"]
    pred = [None] * sp + [r(v, 1) for v in pd_]
    vals = [112, 118, 132, 129]; z = [(v - 120) / 10 for v in vals]; h = 0.0; hs = []
    for v in z:
        h = math.tanh(0.5 * v + 0.8 * h); hs.append([r(h, 2), r(-h * .6, 2), r(math.tanh(v), 2)])
    G = d["G"]
    f_, i_, g_, o_, c0 = .9, .3, .8, .7, 1.2; c1 = f_ * c0 + i_ * g_; h1 = o_ * math.tanh(c1)
    M = d["MEM"]
    return dict(title="11주 — 시간 속에서 기억하고 잊는다", kicker=kicker(), scenes=[
     dict(t="rnn", name="순환 한 걸음 — 어제 기억 + 오늘 입력", lv=1, dur=10, words=["1949.1 · 112", "1949.2 · 118", "1949.3 · 132", "1949.4 · 129"], h=hs,
          cap=[[0, "같은 셀을 시점마다 다시 씁니다. 오늘 입력 xₜ와 어제 기억 hₜ₋₁을 섞어 새 기억 hₜ를 만듭니다."], [.5, "셀 안의 작은 막대는 기억 hₜ의 값입니다(항공 승객 첫 4달을 작은 예시 가중치로 계산)."]]),
     dict(t="rnntypes", name="입력과 출력의 개수에 따라", lv=1, dur=10, cap=[[0, "순환 신경망은 입력·출력 개수에 따라 분류, 문장 만들기, 번역 등에 씁니다. 이번 주 승객 예측은 '다대일'입니다."]]),
     dict(t="lines", name="항공 승객 — 처음 보는 2년 예측", lv=3, dur=10, series=[["실제 승객", "cyan", y], ["창 회귀 (지난 12달 → 다음 달)", "orange", pred]], mark=[sp, "여기부터 처음 보는 2년"], xl="1949 → 1960 (144달)", yl="승객(천 명)", dec=0,
          cap=[[0, "1949~1960년 월별 승객. 앞 10년으로 배우고 마지막 2년을 맞힙니다."], [.7, "계절 차분을 쓴 창 회귀의 실제 예측(주황)입니다. 오차 15.2명 — 기준선 15.9명을 조금 넘습니다."]]),
     dict(t="rnn", name="시간 역전파 — 기울기가 바래 간다", lv=6, dur=11, mode="bptt", decay=.45, words=["t−4", "t−3", "t−2", "t−1", "t"],
          cap=[[0, "앞으로 계산한 뒤 손실의 기울기를 시간을 거슬러 보냅니다."], [.5, "한 걸음마다 1보다 작은 값이 곱해지면 몇 걸음 만에 거의 0 — 먼 과거를 배우지 못합니다(×0.45는 예시 값)."]]),
     dict(t="lines", name="실제로 잰 기울기 — RNN 대 LSTM", lv=6, dur=8, log=True, series=[["SimpleRNN", "red", G["SimpleRNN"]], ["LSTM", "teal", G["LSTM"]]], xl="입력한 날 (왼쪽 39일 전 → 오른쪽 마지막 날)", yl="기울기 크기(로그)",
          cap=[[0, "학습 전 신경망에서 실제로 잰, 마지막 출력에 대한 날마다의 기울기 크기입니다. 오른쪽이 마지막 날입니다."], [.6, "둘 다 거슬러 오를수록 수십~수백 분의 1로 줄어듭니다. LSTM의 장점은 학습하며 잊기 문을 1 가까이 배울 수 있는 구조에 있습니다 — 다음 장면."]]),
     dict(t="lstm", name="LSTM — 잊기 · 쓰기 · 내보내기 문", lv=7, dur=12, v=dict(f=f_, i=i_, g=g_, o=o_, c0=c0, c1=r(c1, 3), h1=r(h1, 3)),
          cap=[[0, "기억 띠 cₜ(노랑)는 곱하기 한 번과 더하기 한 번만 지나 거의 그대로 흐릅니다."], [.5, "문(σ)은 0~1 사이 값으로 얼마나 잊고, 쓰고, 내보낼지 정합니다(예시 값으로 계산)."]]),
     dict(t="bars", name="60걸음 떨어진 두 숫자 더하기", lv=7, dur=8, dec=4, max=.2,
          rows=[["기준선(늘 평균)", r(M["기준선|60"], 4), "#64748b"], ["SimpleRNN", r(M["SimpleRNN|60"], 4), "red"], ["LSTM", r(M["LSTM|60"], 4), "teal"], ["GRU", r(M["GRU|60"], 4), "yellow"]],
          cap=[[0, "평균 제곱 오차(작을수록 좋음, 실제 값). SimpleRNN은 기준선과 거의 같아 아무것도 기억하지 못했습니다."], [.6, "LSTM·GRU는 문 덕분에 60걸음 전 숫자를 기억해 오차가 20배 이상 작습니다."]]),
    ])

# ---------------------------------------------------------------- 12주
def w12():
    d = P(12); A = d["A"]
    q = list(d["said"]); src = list(str(305207))
    pl, at = d["plain"], d["attn"]
    return dict(title="12주 — 듣고 이해한 뒤 말한다", kicker=kicker(), scenes=[
     dict(t="cycle", name="파이토치 학습 반복문", lv=2, dur=10, turns=2, center="한 번 돌 때마다", center2="가중치가 조금씩 나아짐",
          steps=[["model(x)", "앞으로 계산", 1], ["loss_fn", "손실 계산", 1], ["zero_grad()", "기울기 비우기", 1], ["backward()", "역전파", 1], ["step()", "가중치 고치기", 1]],
          cap=[[0, "Keras의 fit 한 줄 안에 숨어 있던 반복을 파이토치는 직접 씁니다."], [.5, "기울기는 쌓이므로 매번 비우고(zero_grad), 거꾸로 구하고(backward), 고칩니다(step)."]]),
     dict(t="flow", name="인코더-디코더 — 다 듣고 한 줄로 요약해 말하기", lv=6, dur=10, gap=10,
          blocks=[["3", "", .25, 1, "cyan"], ["0", "", .25, 1, "cyan"], ["5", "", .25, 1, "cyan"], ["…", "인코더 GRU", .25, 1, "cyan"], ["요약 벡터", "병목", .45, 1, "yellow"], ["삼", "", .25, 1, "orange"], ["십", "", .25, 1, "orange"], ["만…", "디코더 GRU", .25, 1, "orange"]],
          cap=[[0, "인코더가 숫자를 끝까지 읽고 마지막 기억 하나(요약 벡터)를 넘깁니다."], [.55, f"디코더는 그 하나만 보고 한국어로 읽습니다. 숫자가 길면 요약에 다 담지 못해 6자리 정확도가 {pl['6']:.3f}로 떨어졌습니다."]]),
     dict(t="attn", name="어텐션 — 말할 때마다 어디를 볼지", lv=7, dur=12, toks=src, q=q, _raw=["q"], W=[[r(v, 2) for v in row] for row in A], map=True, mapt="실제 어텐션 지도 (말한 글자 × 입력 숫자)",
          note="305207 → 삼십만오천이백칠",
          cap=[[0, "디코더가 글자 하나를 말할 때마다 입력 숫자 여섯 개에 가중치를 다시 줍니다(노트북 모델의 실제 값)."], [.4, "'삼'을 말할 때 3을, '오'를 말할 때 5를 봅니다. 자리 이름(십·만·천)은 그 자리 숫자 근처를 봅니다."], [.8, f"어텐션을 더하자 6자리 정확도가 {pl['6']:.3f} → {at['6']:.3f}이 되었습니다."]]),
     dict(t="lines", name="자릿수별 정확도 — 어텐션의 효과", lv=7, dur=8, series=[["어텐션 없음", "orange", [pl[str(k)] for k in range(2, 7)]], ["어텐션", "teal", [at[str(k)] for k in range(2, 7)]]], xt=[[0, "2자리"], [1, "3"], [2, "4"], [3, "5"], [4, "6자리"]], xl="숫자 자릿수", yl="정확도", lo=.7, hi=1.02, dec=2,
          cap=[[0, "시험 숫자의 자릿수별 실제 정확도입니다(1자리는 시험에 2개뿐이라 뺐습니다)."]]),
    ])

# ---------------------------------------------------------------- 13주
def w13():
    d = P(13); qk = d["qkv"]; X = [[1.0, 0.0], [0.0, 1.0], [1.0, 1.0]]
    toks = ["도미", "큼", "무거움"]
    PE = [[r(v, 2) for v in row] for row in d["PE"]]
    H0 = d["heads"]
    causal = []
    for i in range(6):
        sc = [math.exp(-0.3 * (i - j)) for j in range(i + 1)]; s = sum(sc); causal.append([r(v / s, 2) for v in sc] + [None] * (5 - i))
    def m(M): return [[r(v, 2) for v in row] for row in M]
    return dict(title="13주 — 필요한 곳에 주의를 기울인다: 트랜스포머", kicker=kicker(), scenes=[
     dict(t="mats", name="셀프 어텐션 손계산 — Q · K · V", lv=1, dur=13,
          steps=[["X (단어 3개)", 30, 50, X, "cyan"], ["Q = XW_Q", 170, 50, m(qk["Q"]), "yellow"], ["K = XW_K", 290, 50, m(qk["K"]), "orange"], ["V = XW_V", 410, 50, m(qk["V"]), "violet"],
                 ["점수 S = QKᵀ/√2", 40, 200, m(qk["S"]), "orange", 24, [300, 130, 150, 195]], ["A = softmax(S)", 250, 200, m(qk["A"]), "yellow", 24, [215, 235, 245, 235]], ["Z = AV", 460, 200, m(qk["Z"]), "teal", 24, [425, 235, 455, 235]]],
          caps=["단어 세 개(도미 · 큼 · 무거움)를 2차원 벡터로 둡니다.", "가중치 행렬을 곱해 질문(Q)을 만듭니다.", "열쇠(K)도 만듭니다.", "값(V)도 만듭니다.", "질문과 열쇠의 내적을 √2로 나눈 점수", "행마다 소프트맥스 → 주의 가중치(합 1)", "가중치로 값을 섞은 결과 Z — 노트북 손계산과 같습니다."],
          cap=[[0, "셀프 어텐션은 단어마다 질문·열쇠·값 세 벡터를 만들고, 질문과 열쇠가 잘 맞는 단어의 값을 많이 섞습니다."]]),
     dict(t="attn", name="누가 누구를 보나", lv=1, dur=9, toks=toks, W=m(qk["A"]), map=True, mapt="A = softmax(QKᵀ/√d)",
          cap=[[0, "위의 A를 그림으로 보면, '무거움'은 자기 자신(0.673)을 가장 많이 봅니다."], [.4, "단어마다 다른 단어를 얼마나 볼지가 다르고, 모든 단어가 <b>한꺼번에</b> 계산됩니다(순환 신경망처럼 차례로 읽지 않음)."]]),
     dict(t="posenc", name="위치 표시 — 사인과 코사인의 무늬", lv=2, dur=10, PE=PE,
          cap=[[0, "셀프 어텐션은 순서를 모르므로 위치마다 다른 무늬를 더해 줍니다(노트북에서 계산한 12위치 × 16차원)."]]),
     dict(t="attn", name="멀티헤드 — 머리 하나의 주의", lv=3, dur=9, toks=["첫째", "둘째", "셋째", "넷째", "다섯째", "여섯째"], W=m(H0[0]), map=True, mapt="머리 1의 실제 주의 지도",
          cap=[[0, "학습한 모델의 머리 네 개 중 하나입니다. 머리마다 서로 다른 관계를 봅니다."], [.6, "여러 머리의 결과를 이어 붙여 한 번 더 섞습니다."]]),
     dict(t="flow", name="인코더 층 한 개", lv=4, dur=10, dir="v", width=330,
          blocks=[["입력 + 위치 표시", "", 1, 1, "green"], ["멀티헤드 셀프 어텐션", "", 1, 1, "yellow"], ["더하기 · 층 정규화", "", 1, 1, "orange"], ["앞먹임 신경망", "", 1, 1, "cyan"], ["더하기 · 층 정규화", "", 1, 1, "orange"]],
          skip=[[0, 2, "지름길"], [2, 4, "지름길"]],
          cap=[[0, "주의 → 지름길로 더하고 정규화 → 앞먹임 → 다시 더하고 정규화. 이 층을 여러 번 쌓습니다."], [.5, "9주 ResNet의 지름길과 5주의 정규화가 여기서 다시 쓰입니다."]]),
     dict(t="attn", name="가린 어텐션 — 디코더는 앞만 본다", lv=6, dur=9, toks=["<시작>", "삼", "십", "만", "오", "천"], _raw=["toks"], W=causal, map=True, mapt="미래 자리는 가림(회색)",
          cap=[[0, "말을 만들 때는 아직 말하지 않은 뒷글자를 보면 안 됩니다. 그래서 위쪽 삼각형을 가립니다(그림으로 본 원리)."]]),
     dict(t="lines", name="위치 표시를 빼면", lv=7, dur=8, series=[["위치 표시 있음", "teal", [d["R_tf"][str(k)] for k in range(2, 7)]], ["위치 표시 없음", "red", [r(d["R_np"][str(k)], 3) for k in range(2, 7)]]], xt=[[0, "2자리"], [2, "4"], [4, "6자리"]], xl="숫자 자릿수", yl="정확도", lo=0, hi=1, dec=1,
          cap=[[0, "같은 트랜스포머에서 위치 표시만 뺀 실제 정확도입니다."], [.6, "순서를 모르니 305와 503을 같은 답으로 읽습니다. 위치 표시가 있으면 모든 자릿수에서 1.000."]]),
    ])

# ---------------------------------------------------------------- 14주
def w14():
    d = P(14)
    rnd = random.Random(0)
    ITEMS = ["고등어", "갈치", "오징어", "새우", "전복", "광어", "연어", "꽃게"]
    Q = {"배송": ["{} 언제 와요?", "{} 배송이 늦어요", "{} 택배 조회가 안 돼요"], "환불": ["{} 환불해 주세요", "{} 반품하고 싶어요", "{} 결제 취소해 주세요"], "품질": ["{} 냄새가 나요", "{} 상해서 왔어요", "{} 포장이 터졌어요"]}
    A = {"배송": ["{}는 내일 도착합니다.", "{} 배송 번호를 문자로 보냈습니다."], "환불": ["{} 환불을 접수했습니다. 사흘 안에 처리됩니다.", "{} 반품 수거를 내일 갑니다."], "품질": ["죄송합니다. {} 사진을 보내 주시면 바꿔 드립니다.", "불편을 드려 죄송합니다. {} 새 상품을 보내 드립니다."]}
    def dialog():
        c = rnd.choice(list(Q)); it = rnd.choice(ITEMS)
        return f"문의: {rnd.choice(Q[c]).format(it)}\n답변: {rnd.choice(A[c]).format(it)}\n"
    text = "".join(dialog() for _ in range(3000)); n = int(len(text) * .9); tr = text[:n]
    chars = sorted(set(text)); V = len(chars); idx = {c: i for i, c in enumerate(chars)}
    cnt = np.ones((V, V))
    for a, b in zip(tr[:-1], tr[1:]): cnt[idx[a], idx[b]] += 1
    Pm = cnt / cnt.sum(1, keepdims=True)
    prompt = "답변: 갈치"; follow = "는 내일 도착"
    steps = []; prev = prompt[-1]
    for ch in follow:
        row = Pm[idx[prev]]; top = list(np.argsort(-row)[:5])
        if idx[ch] not in top: top[-1] = idx[ch]
        cand = [[chars[j], float(f"{row[j]:.4g}")] for j in top]
        rest = [float(f"{row[j]:.3g}") for j in range(V) if j not in top]
        steps.append([ch, cand, rest]); prev = ch
    sc = d["scale"]; icl = d["icl"]
    return dict(title="14주 — 다음 말을 예상하며 대화한다", kicker=kicker(), scenes=[
     dict(t="tokens", name="다음 글자 맞히기 — 바이그램", lv=2, dur=12, prompt=prompt, steps=steps,
          cap=[[0, "상담 말뭉치(학습용)에서 '앞 글자 → 다음 글자' 짝을 세어 만든 실제 확률입니다(노트북 2단계와 같은 계산)."], [.5, "바로 앞 한 글자만 보니 '갈치'를 금세 잊습니다. GPT는 앞의 64글자를 모두 봅니다."]]),
     dict(t="flow", name="작은 GPT — 가린 디코더만 쌓는다", lv=3, dur=10, dir="v", width=330,
          blocks=[["글자 임베딩 + 위치 임베딩", "", 1, 1, "green"], ["가린 셀프 어텐션 (머리 4)", "", 1, 1, "yellow"], ["앞먹임", "", 1, 1, "cyan"], ["× 2층", "", 1, 1, "teal"], ["다음 글자 확률 (97종)", "", 1, 1, "orange"]],
          cap=[[0, f"13주 트랜스포머에서 디코더만 남겼습니다. 매개변수 {d['nparam']:,}개, 검증 손실 {d['val']:.3f}(바이그램 {d['bigram']:.3f})."]]),
     dict(t="tokens", name="온도 — 같은 확률, 다른 말투", lv=4, dur=15, prompt=prompt, steps=steps[:3], temps=[0.3, 1, 2],
          cap=[[0, "같은 확률에 온도 τ를 적용합니다: 확률을 1/τ제곱한 뒤 다시 합이 1이 되게 맞춥니다."], [.34, "τ = 1이면 원래 확률 그대로."], [.67, "τ = 2면 드문 글자도 자주 뽑혀 말이 흐트러집니다. 업무용은 낮게."]]),
     dict(t="bars", name="키우면 나아질까", lv=5, dur=9, dec=3, max=.25, rows=[[f"매개변수 {p:,}개", r(l, 3), c] for (p, l), c in zip(sc, ["cyan", "cyan", "teal", "yellow", "orange"])], lw=200,
          cap=[[0, "같은 800걸음 학습 뒤 검증 손실(작을수록 좋음, 실제 값)."], [.6, "처음엔 크게 줄지만 11만 → 36만 개로 세 배 키워도 0.002만 줄었습니다. 데이터가 작으면 크기만으로는 한계가 있습니다."]]),
     dict(t="bars", name="문맥 속 예시 따라 하기와 지어내기", lv=6, dur=9, max=1, dec=3,
          rows=[["예시 1개", icl["1"][0], "teal"], ["예시 2개", icl["2"][0], "cyan"], ["예시 4개", icl["4"][0], "cyan"], ["예시 6개", icl["6"][0], "cyan"], ["예시에 없는 것 묻기", d["hal"][0], "red", f"확신 {d['hal'][1]:.3f}"]], lw=170,
          cap=[[0, "작은 GPT가 문맥 속 짝을 찾아 답한 실제 정확도입니다. 예시가 늘수록 오히려 헷갈렸습니다."], [.6, "근거가 없는 질문에는 정확도 0인데도 확신 0.486으로 답했습니다 — <b>환각</b>."]]),
     dict(t="flow", name="GPT에서 ChatGPT까지", lv=7, dur=10, gap=12,
          blocks=[["사전학습", "다음 단어 맞히기", .5, 3, "cyan"], ["지시 미세조정", "질문 → 좋은 답", .5, 2, "teal"], ["보상 모델", "사람이 매긴 순위", .5, 2, "yellow"], ["강화학습", "보상 높은 답으로", .5, 2, "orange"]],
          cap=[[0, "인터넷 글로 다음 단어 맞히기 → 사람이 쓴 모범 답으로 미세조정 → 사람이 매긴 순위로 보상 모델 → 보상이 높게 나오도록 다듬기."], [.6, "이번 주 7단계는 보상 모델 대신 채점 규칙으로 8개 중 고르기만 한 가장 단순한 판입니다."]]),
     dict(t="bars", name="크기 비교 — 논문 보고값과 우리 모델", lv=7, dur=8, fmt="big", log=True, rows=[["우리 작은 GPT", d["nparam"], "teal"], ["GPT (2018)", 117e6, "cyan"], ["GPT-2 (2019)", 1.5e9, "yellow"], ["GPT-3 (2020)", 175e9, "orange"]],
          cap=[[0, "로그 눈금. GPT-3는 우리 모델의 약 150만 배입니다(GPT 계열은 각 논문의 보고값)."]]),
    ])

# ---------------------------------------------------------------- 처음 화면 카드판
CARDS = [
 (1, "왜 딥러닝인가", "뉴런 하나와 퍼셉트론", "neuron", "w01_why_deep_learning.html"), (2, "직선 하나로는 부족하다", "다층 퍼셉트론과 역전파", "mlp", "w02_mlp_backprop.html"),
 (3, "도구를 손에 쥔다", "텐서 · 자동 미분 · Keras", "tensor", "w03_tensor_framework.html"), (4, "내려가는 길을 고른다", "경사하강 · 학습률 · 초기화", "descent", "w04_gradient_descent.html"),
 (5, "덜 외우고 더 맞힌다", "최적화기 · 규제 · 조기 종료", "optim", "w05_optimizer_regularization.html"), (6, "훑어보는 필터", "합성곱과 풀링", "conv", "w06_convolution.html"),
 (7, "첫 CNN — LeNet-5", "층마다 모양과 매개변수", "lenet", "w07_lenet5.html"), (8, "중간 보스", "시아판 대 모아판 · 첫 출근 시험", "boss", "w08_midterm_boss.html"),
 (9, "경험을 빌려 본다", "VGG · 1×1 · ResNet · 전이학습", "resnet", "w09_cnn_family_transfer.html"), (10, "요약하고 떠올린다", "오토인코더와 GAN", "ae", "w10_autoencoder_gan.html"),
 (11, "시간 속의 기억", "RNN · LSTM · GRU", "rnn", "w11_rnn_lstm_gru.html"), (12, "듣고 이해한 뒤 말한다", "PyTorch · seq2seq · 어텐션", "attn", "w12_pytorch_text_seq2seq.html"),
 (13, "주의를 기울인다", "트랜스포머", "transformer", "w13_transformer.html"), (14, "다음 말을 예상한다", "GPT에서 ChatGPT까지", "gpt", "w14_gpt_chatgpt.html"),
 (15, "최종 보스", "혼자 하루 근무 · 하루의 동의", "boss", "w15_final_boss.html")]
def cards():
    return dict(kicker="하루봇 2 · 두뇌 편 · 15주 한 장 요약", title="15주, 두뇌 부품 열세 개", sub="카드에 마우스를 올리거나 누르면 그 주로 갑니다",
                cards=[dict(w=w, h=h, s=s, icon=i, href=u, boss=i == "boss") for w, h, s, i, u in CARDS])

WEEKS = {1: w01, 2: w02, 3: w03, 4: w04, 5: w05, 6: w06, 7: w07, 8: w08, 9: w09, 10: w10, 11: w11, 12: w12, 13: w13, 14: w14, 15: w15}
_cache = {}
def get(week):
    if week not in _cache: _cache[week] = WEEKS[week]()
    return _cache[week]
# ---------------------------------------------------------------- 번역 가능한 JSON 블록 + 엔진 화면 글
import re as _re
HANGUL = _re.compile(r"[가-힣]")
def _js_strings(src):
    """'…' "…" 문자열 위치(주석 건너뜀) — 언어팩과 같은 규칙의 간단판."""
    out, i, n = [], 0, len(src)
    while i < n:
        c = src[i]
        if c == "/" and i + 1 < n and src[i + 1] == "/":
            j = src.find("\n", i); i = n if j < 0 else j; continue
        if c == "/" and i + 1 < n and src[i + 1] == "*":
            j = src.find("*/", i + 2); i = n if j < 0 else j + 2; continue
        if c in "'\"":
            j = i + 1
            while j < n and src[j] != c and src[j] != "\n":
                j += 2 if src[j] == "\\" else 1
            out.append((i, j + 1, src[i + 1:j])); i = j + 1; continue
        i += 1
    return out
def engine():
    """src/motion.js의 한글 화면 글을 Z(번호)로 바꾼 assets/motion.js와 한글 원문 목록 KO.
    페이지의 JSON 블록 'str'에 같은 순서로 KO를 넣으면 외국어판에서는 번역된 목록을 읽는다."""
    src = (ROOT / "motion.js").read_text(encoding="utf-8")
    ko, out, pos = [], [], 0
    for a, b, raw in _js_strings(src):
        if not HANGUL.search(raw): continue
        val = json.loads('"' + raw.replace('\\"', '"').replace('"', '\\"') + '"') if "\\" in raw else raw
        if val not in ko: ko.append(val)
        out.append(src[pos:a]); out.append(f"Z({ko.index(val)})"); pos = b
    out.append(src[pos:])
    js = "".join(out).replace('"use strict";', '"use strict";\nvar KO=' + json.dumps(ko, ensure_ascii=False) + ',STR=null;function Z(i){return (STR&&STR[i])||KO[i]}', 1)
    return js, ko
RAW_KEYS = {"tokens": ["prompt", "steps"]}
def _split(M):
    pub, raw = json.loads(json.dumps(M)), {"scenes": []}
    for sc in pub.get("scenes", []):
        r = {}
        for k in RAW_KEYS.get(sc.get("t"), []) + sc.pop("_raw", []):
            if k in sc: r[k] = sc.pop(k)
        raw["scenes"].append(r)
    return pub, raw
def _blk(i, obj, skip=False):
    t = json.dumps(obj, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    return f'<script type="application/json" id="{i}"{" data-i18n-skip" if skip else ""}>{t}</script>'
def blocks(week=None, cards=False):
    _, ko = engine()
    if cards:
        return _blk("motion-data", dict(str=ko, **globals()["cards"]()))
    pub, raw = _split(get(week)); pub["str"] = ko
    return _blk("motion-data", pub) + _blk("motion-raw", raw, True)
def js(week):
    return "window.MOTION=" + json.dumps(get(week), ensure_ascii=False, separators=(",", ":")) + ";"
def section(week):
    M = get(week)
    return (f'<section id="motion" class="motionsec"><div class="wrap"><div class="mstage" data-set="main"></div>'
            f'<p class="note mnote">▶ 장면은 저절로 넘어갑니다. ◀ ▶로 넘기고, 아래 장면 이름을 눌러 골라 볼 수 있어요. 숫자는 노트북에서 실제로 돌린 값이고, 원리만 보여 주는 그림은 캡션에 그렇게 적었습니다.</p></div></section>')
def mini(week, lv):
    """그 단계(lv)에 붙은 장면들을 단계 안에 작은 재생기로."""
    M = get(week)
    return "".join(f'<div class="mstage" data-set="main" data-only="{i}"></div>' for i, s in enumerate(M["scenes"]) if s.get("lv") == lv)
