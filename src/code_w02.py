# -*- coding: utf-8 -*-
TITLE = "2주 — 직선 하나로는 부족하다: 다층 퍼셉트론과 역전파"
NB_NAME = "w02_mlp_backprop"
"""2주 노트북 셀 (키, 제목, 코드, [(식, 코드 조각, 뜻)])."""

CELLS = [
("xorline", "직선 하나로 XOR 가르기 — 퍼셉트론의 한계", '''import numpy as np
import pandas as pd

def step(u):
    return np.where(u >= 0, 1, 0)

X_xor = np.array([[0, 0], [0, 1], [1, 0], [1, 1]], dtype=float)
y_xor = np.array([0, 1, 1, 0])                     # XOR: 둘 중 하나만 1일 때 1

w, b = np.zeros(2), 0.0
for t in range(100):                               # 1주 퍼셉트론 규칙 그대로 100 에포크
    for x_k, y_k in zip(X_xor, y_xor):
        delta = step(x_k @ w + b) - y_k            # δ = ŷ − y
        w, b = w - 0.1 * delta * x_k, b - 0.1 * delta
print("퍼셉트론 판정:", step(X_xor @ w + b), "| 정답:", y_xor,
      "| 정확도:", (step(X_xor @ w + b) == y_xor).mean())''',
 [("δ = ŷ − y,  w ← w − ηδx", "delta = step|w, b = w -", "1주의 학습 규칙을 XOR에 그대로 적용"),
  ("w₁x₁ + w₂x₂ + b = 0", "step(X_xor @ w + b)", "직선 하나로는 네 점 중 최대 세 점만 맞힘")]),

("xorhand", "직선 두 개를 겹친다 — 손으로 정한 은닉층", '''def layer(X, W, b):                       # 층 하나 = 뉴런 여러 개를 한꺼번에
    return step(X @ W + b)                  # o = φ(XW + b)

W1 = np.array([[1.0,  -1.0],                # 은닉 뉴런 1: OR  (x₁ + x₂ − 0.4 ≥ 0)
               [1.0,  -1.0]])               # 은닉 뉴런 2: NAND(−x₁ − x₂ + 1.6 ≥ 0)
b1 = np.array([-0.4, 1.6])
W2 = np.array([[1.0], [1.0]])               # 출력 뉴런: AND (h₁ + h₂ − 1.6 ≥ 0)
b2 = np.array([-1.6])

H = layer(X_xor, W1, b1)                    # 은닉층 출력 h = (h₁, h₂)
Y = layer(H, W2, b2).ravel()                # 출력층
for x, h, yh in zip(X_xor, H, Y):
    print("x =", x.astype(int), "→ h =", h, "→ ŷ =", yh)''',
 [("h = φ(xW⁽¹⁾ + b⁽¹⁾)", "H = layer(X_xor, W1, b1)", "은닉층: 직선 두 개(OR, NAND)가 각각 판정"),
  ("ŷ = φ(hW⁽²⁾ + b⁽²⁾)", "Y = layer(H, W2, b2)", "출력층: 두 판정을 AND로 합침"),
  ("층 = 뉴런 여러 개의 행렬 곱", "def layer|return step(X @ W + b)", "뉴런마다 따로 계산하지 않고 행렬 하나로")]),

("mlp", "다층 퍼셉트론 — 시그모이드와 역전파", '''def sigmoid(u):
    return 1 / (1 + np.exp(-u))             # σ(u)

class MLP:
    """입력 → 은닉층(시그모이드) → 출력 1개(시그모이드). 손실 E = ½ Σ (ŷ − y)²"""
    def __init__(self, n_in, n_hid, seed=0):
        rng = np.random.default_rng(seed)
        self.W1 = rng.normal(0, 1, (n_in, n_hid)); self.b1 = np.zeros(n_hid)
        self.W2 = rng.normal(0, 1, (n_hid, 1));    self.b2 = np.zeros(1)
        self.v = [0, 0, 0, 0]                                   # 모멘텀 속도

    def forward(self, X):
        self.h = sigmoid(X @ self.W1 + self.b1)                 # h = σ(xW⁽¹⁾ + b⁽¹⁾)
        self.o = sigmoid(self.h @ self.W2 + self.b2)            # ŷ = σ(hW⁽²⁾ + b⁽²⁾)
        return self.o

    def backward(self, X, y):
        d2 = (self.o - y) * self.o * (1 - self.o)               # δ⁽²⁾ = (ŷ − y) · σ′
        d1 = (d2 @ self.W2.T) * self.h * (1 - self.h)           # δ⁽¹⁾ = (δ⁽²⁾W⁽²⁾ᵀ) · σ′
        return [X.T @ d1, d1.sum(0), self.h.T @ d2, d2.sum(0)]  # ∂E/∂W = (앞 층 출력)ᵀ · δ

    def fit(self, X, y, epochs, eta=0.5, mom=0.0):
        y = y.reshape(-1, 1).astype(float); losses = []
        for t in range(epochs):
            self.forward(X)
            losses.append(0.5 * np.sum((self.o - y) ** 2))       # E = ½ Σ (ŷ − y)²
            grads = self.backward(X, y)
            params = [self.W1, self.b1, self.W2, self.b2]
            for i, (p, g) in enumerate(zip(params, grads)):
                self.v[i] = mom * self.v[i] - eta * g           # v ← m·v − η·∂E/∂w
                p += self.v[i]                                  # w ← w + v
        return losses

net = MLP(2, 2, seed=1)
loss = net.fit(X_xor, y_xor, epochs=5000, eta=0.5)
print("처음 손실", round(loss[0], 4), "→ 5000번 뒤", round(loss[-1], 4))
print("출력 ŷ:", net.forward(X_xor).ravel().round(3), "→ 판정", (net.o.ravel() >= 0.5).astype(int))''',
 [("σ(u) = 1 / (1 + e⁻ᵘ)", "return 1 / (1 + np.exp(-u))", "계단 대신 매끈한 S자: 기울기가 0이 아니어서 고칠 방향을 알려 줌"),
  ("σ′(u) = σ(u)(1 − σ(u))", "self.o * (1 - self.o)|self.h * (1 - self.h)", "시그모이드의 미분은 자기 자신으로 계산"),
  ("E = ½ Σ (ŷ − y)²", "losses.append(0.5", "손실: 틀린 정도를 숫자 하나로"),
  ("δ⁽²⁾ = (ŷ − y) σ′(u⁽²⁾)", "d2 = (self.o - y)", "출력층의 책임"),
  ("δ⁽¹⁾ = (δ⁽²⁾ W⁽²⁾ᵀ) ⊙ σ′(u⁽¹⁾)", "d1 = (d2 @ self.W2.T)", "책임을 연결의 세기만큼 거꾸로 나눔 = 역전파"),
  ("∂E/∂W⁽ˡ⁾ = (o⁽ˡ⁻¹⁾)ᵀ δ⁽ˡ⁾", "return [X.T @ d1", "가중치마다 고칠 양 = 앞 층 출력 × 책임"),
  ("v ← m v − η ∂E/∂w,  w ← w + v", "self.v[i] = mom|p += self.v[i]", "모멘텀: 지난번 고친 방향을 m만큼 이어 감(m = 0이면 보통 경사하강)")]),

("onestep", "손계산 확인 — 역전파 한 번", '''tiny = MLP(2, 2)
tiny.W1 = np.array([[0.5, -0.4], [0.3, 0.8]]); tiny.b1 = np.array([0.1, -0.2])
tiny.W2 = np.array([[0.7], [-0.6]]);           tiny.b2 = np.array([0.05])
x1, y1 = np.array([[1.0, 0.0]]), np.array([[1.0]])      # XOR의 (1, 0) → 정답 1
o = tiny.forward(x1)
print("u⁽¹⁾ =", (x1 @ tiny.W1 + tiny.b1).round(4), " h =", tiny.h.round(4))
print("u⁽²⁾ =", (tiny.h @ tiny.W2 + tiny.b2).round(4), " ŷ =", o.round(4), " E =", round(0.5 * float(((o - y1) ** 2).sum()), 4))
g = tiny.backward(x1, y1)
d2 = (o - y1) * o * (1 - o)
print("δ⁽²⁾ =", d2.round(4), " δ⁽¹⁾ =", ((d2 @ tiny.W2.T) * tiny.h * (1 - tiny.h)).round(4))
print("∂E/∂W⁽²⁾ =", g[2].ravel().round(4), " ∂E/∂W⁽¹⁾ 첫 행 =", g[0][0].round(4))''',
 [("u⁽¹⁾ = xW⁽¹⁾ + b⁽¹⁾", "print(\"u⁽¹⁾", "은닉층 가중합"),
  ("δ⁽²⁾ = (ŷ − y)·ŷ(1 − ŷ)", "d2 = (o - y1)", "출력의 책임: 정답보다 작으면 음수"),
  ("∂E/∂W⁽²⁾ = hᵀ δ⁽²⁾", "print(\"∂E/∂W⁽²⁾", "출력층 가중치를 고칠 양")]),

("perch", "1주에 못 가른 '농어 vs 나머지'를 은닉층으로", '''fish = pd.read_csv("https://raw.githubusercontent.com/adminmrobo/deep_learning_class_lab/main/data/fish_market_full.csv")
raw2 = fish[["length2_cm", "height_cm"]].to_numpy()
X2 = (raw2 - raw2.mean(axis=0)) / raw2.std(axis=0)       # 1주와 같은 특징·같은 표준화
y_perch = (fish["species"] == "Perch").astype(int).to_numpy()

class MLPmean(MLP):                                      # 손실을 마리 수로 나눠 평균으로
    def backward(self, X, y):
        return [g / len(X) for g in super().backward(X, y)]

for H in [1, 2, 4, 8]:
    m = MLPmean(2, H, seed=0)
    m.fit(X2, y_perch, epochs=5000, eta=2.0, mom=0.9)
    acc = ((m.forward(X2).ravel() >= 0.5) == y_perch).mean()
    print(f"은닉 뉴런 {H}개: 정확도 {acc:.3f}  (1주 퍼셉트론 0.522, 기준선 0.648)")''',
 [("은닉 뉴런 수 H", "for H in", "직선(은닉 뉴런)을 몇 개 겹칠지"),
  ("ŷ ≥ 0.5 → 농어", "m.forward(X2).ravel() >= 0.5", "시그모이드 출력을 0.5에서 잘라 판정")]),

("momentum", "모멘텀 — 관성을 더하면 얼마나 빨라지나", '''for m_ in [0.0, 0.5, 0.9]:
    net = MLP(2, 2, seed=1)
    L = net.fit(X_xor, y_xor, epochs=5000, eta=0.5, mom=m_)
    first = next((t + 1 for t, e in enumerate(L) if e < 0.01), None)
    print(f"m = {m_}: 손실이 0.01 아래로 내려간 에포크 {first}, 5000번 뒤 손실 {L[-1]:.5f}")''',
 [("v ← m v − η ∂E/∂w", "mom=m_", "m은 지난 걸음을 얼마나 이어 갈지(0, 0.5, 0.9)")]),

("softmax", "여러 종을 한 번에 — 소프트맥스와 교차 엔트로피", '''def softmax(z):
    z = z - z.max(axis=1, keepdims=True)          # 큰 수 넘침 방지(값은 같음)
    e = np.exp(z)
    return e / e.sum(axis=1, keepdims=True)       # pₖ = e^{zₖ} / Σⱼ e^{zⱼ}

def cross_entropy(p, Y):
    return -np.mean(np.sum(Y * np.log(p + 1e-12), axis=1))   # L = −Σ yₖ log pₖ

z = np.array([[2.0, 1.0, -1.0]])                  # 세 종의 점수(로짓)
Y = np.array([[1, 0, 0]])                         # 원-핫: 정답은 첫째 종
p = softmax(z)
print("확률 p =", p.round(3), "| 합 =", p.sum().round(3))
print("교차 엔트로피 =", round(cross_entropy(p, Y), 4), "| 출력층 책임 p − y =", (p - Y).round(3))''',
 [("pₖ = e^{zₖ} / Σⱼ e^{zⱼ}", "return e / e.sum", "점수를 합이 1인 확률로"),
  ("L = − Σₖ yₖ log pₖ", "return -np.mean", "정답 종의 확률이 작을수록 손실이 커짐"),
  ("y = (1, 0, 0)", "Y = np.array([[1, 0, 0]])", "원-핫: 정답 자리만 1"),
  ("∂L/∂z = p − y", "(p - Y)", "소프트맥스 + 교차 엔트로피의 출력층 책임은 단순한 빼기")]),

("fish7", "실습 — 물고기 7종 분류기 만들고 추론하기", '''SP = sorted(fish["species"].unique())                     # 7종 이름
FEATS = ["weight_g", "length1_cm", "length2_cm", "length3_cm", "height_cm", "width_cm"]
raw6 = fish[FEATS].to_numpy(); t = np.array([SP.index(s) for s in fish["species"]])

rng = np.random.default_rng(42); tr, te = [], []
for k in range(7):                                       # 종마다 30%를 시험용으로
    idx = rng.permutation(np.where(t == k)[0]); n = round(len(idx) * 0.3)
    te += list(idx[:n]); tr += list(idx[n:])
tr, te = np.array(tr), np.array(te)
mu, sd = raw6[tr].mean(axis=0), raw6[tr].std(axis=0)     # 기준은 학습용으로만
X6 = (raw6 - mu) / sd
Y6 = np.eye(7)[t]                                        # 원-핫

def train7(H, epochs=3000, eta=0.1, mom=0.9, seed=0):
    r = np.random.default_rng(seed)
    P = ([r.normal(0, np.sqrt(1 / 6), (6, H)), np.zeros(H)] if H else []) + \\
        [r.normal(0, np.sqrt(1 / (H or 6)), (H or 6, 7)), np.zeros(7)]
    V = [np.zeros_like(p) for p in P]
    def run(X):
        h = sigmoid(X @ P[0] + P[1]) if H else X
        return h, softmax(h @ P[-2] + P[-1])
    for _ in range(epochs):
        h, p = run(X6[tr])
        d2 = (p - Y6[tr]) / len(tr)                      # 출력층 책임 = p − y
        G = [h.T @ d2, d2.sum(axis=0)]
        if H:
            d1 = (d2 @ P[2].T) * h * (1 - h)             # 역전파
            G = [X6[tr].T @ d1, d1.sum(axis=0)] + G
        for i in range(len(P)):
            V[i] = mom * V[i] - eta * G[i]; P[i] += V[i]
    return lambda X: run(X)[1]

base = np.bincount(t[tr]).max() / len(tr)
print(f"학습용 {len(tr)}마리, 시험용 {len(te)}마리 | 기준선(가장 많은 농어로만 답하기) {np.mean(t[te] == SP.index('Perch')):.3f}")
models = {}
for H in [0, 16]:
    predict = train7(H); models[H] = predict
    a_tr = (predict(X6[tr]).argmax(1) == t[tr]).mean(); a_te = (predict(X6[te]).argmax(1) == t[te]).mean()
    print(f"은닉 뉴런 {H:2d}개: 학습용 {a_tr:.3f} | 시험용 {a_te:.3f}")

p_te = models[16](X6[te])
conf = np.zeros((7, 7), int)
for a, b in zip(t[te], p_te.argmax(1)): conf[a, b] += 1
print("혼동 행렬(행 = 정답, 열 = 판정):", SP); print(conf)''',
 [("y = 원-핫(종)", "Y6 = np.eye(7)[t]", "7종 정답을 7자리 0/1로"),
  ("p = softmax(hW + b)", "softmax(h @ P[-2]", "출력층: 7종 각각의 확률"),
  ("δ⁽²⁾ = p − y", "d2 = (p - Y6[tr])", "출력층 책임"),
  ("δ⁽¹⁾ = (δ⁽²⁾W⁽²⁾ᵀ) ⊙ h(1 − h)", "d1 = (d2 @ P[2].T)", "은닉층 책임(역전파)"),
  ("v ← m v − η ∇,  w ← w + v", "V[i] = mom * V[i]", "모멘텀 0.9로 고치기"),
  ("기준선", "np.mean(t[te] == SP.index", "가장 많은 종으로만 답할 때")]),

("infer", "추론 — 자신 없으면 사람에게 넘기기", '''conf_max = p_te.max(axis=1)                         # 가장 큰 확률 = 확신
correct = p_te.argmax(axis=1) == t[te]
for th in [0.0, 0.6, 0.8, 0.9]:
    auto = conf_max >= th                             # 확신이 문턱 이상이면 기계가 판정
    print(f"문턱 {th:.1f}: 기계가 맡은 {auto.mean():.3f} | 그중 정확도 {correct[auto].mean():.3f} | 사람에게 {(~auto).sum()}마리")
k = te[0]
print("시험용 첫 물고기:", fish.loc[k, "species"], "→", {s: float(v) for s, v in zip(SP, models[16](X6[[k]])[0].round(3))})''',
 [("확신 = maxₖ pₖ", "conf_max = p_te.max", "가장 큰 확률"),
  ("확신 ≥ 문턱 → 자동 판정", "auto = conf_max >= th", "아니면 작업자에게 넘김")]),
]
