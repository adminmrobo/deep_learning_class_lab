# -*- coding: utf-8 -*-
TITLE = "1주 — 왜 딥러닝인가: 뉴런 하나와 단층 퍼셉트론"
NB_NAME = "w01_perceptron"
"""1주 노트북 셀. 페이지의 '식 ↔ 코드' 상자와 notebooks/w01_perceptron.ipynb가 이 코드를 함께 씁니다.
각 셀: (키, 제목, 코드, 대응표 [(식, 코드 줄 번호들, 뜻)])"""

CELLS = [
("data", "데이터 준비 — 특징 두 개와 이름표", '''import numpy as np
import pandas as pd

URL = "https://raw.githubusercontent.com/adminmrobo/deep_learning_class_lab/main/data/fish_market_full.csv"
fish = pd.read_csv(URL)                            # 물고기 159마리, 7종

FEATS = ["length2_cm", "height_cm"]               # 특징 x₁ = 길이, x₂ = 높이
raw = fish[FEATS].to_numpy()
X = (raw - raw.mean(axis=0)) / raw.std(axis=0)    # 표준화: (값 − 평균) ÷ 표준편차

def make_target(species):
    """고른 종은 1, 나머지는 0으로 이름표를 붙입니다."""
    return (fish["species"] == species).astype(int).to_numpy()

y = make_target("Bream")
print("X 모양:", X.shape, "| 도미", y.sum(), "마리, 나머지", len(y) - y.sum(), "마리")
print("길이 평균·표준편차:", raw[:, 0].mean().round(3), raw[:, 0].std().round(3))
print("높이 평균·표준편차:", raw[:, 1].mean().round(3), raw[:, 1].std().round(3))''',
 [("x = (x₁, x₂)", "FEATS = |raw = fish", "물고기 한 마리를 숫자 두 개(길이, 높이)로 나타냅니다"),
  ("x̃ = (x − 평균) ÷ 표준편차", "X = (raw - raw.mean", "두 특징의 단위(cm)와 크기를 맞춥니다"),
  ("y ∈ {0, 1}", "def make_target|return (fish", "정답 이름표: 고른 종이면 1, 아니면 0")]),

("neuron", "뉴런 하나 — 가중합과 계단 함수", '''def step(u):                       # φ(u) = 1 (u ≥ 0일 때), 0 (u < 0일 때)
    return np.where(u >= 0, 1, 0)

def neuron(x, w, b, phi=step):     # y = φ(u)
    u = np.dot(w, x) + b           # u = w₁x₁ + w₂x₂ + b = w·x + b
    return phi(u)

x = np.array([1.0, 0.5])           # 표준화한 길이 1.0, 높이 0.5
w = np.array([0.8, -0.4])          # 가중치(연결의 세기)
b = -0.3                           # 편향(문턱을 옮기는 값)
print("u =", round(np.dot(w, x) + b, 3), " → y =", neuron(x, w, b))''',
 [("φ(u) = 1 (u ≥ 0), 0 (u < 0)", "def step|return np.where", "계단 함수: 문턱 0을 넘으면 1"),
  ("u = Σ wᵢxᵢ + b = w·x + b", "u = np.dot", "입력마다 가중치를 곱해 더하고 편향을 더합니다"),
  ("y = φ(u)", "def neuron|return phi(u)", "가중합을 활성함수에 넣은 값이 뉴런의 출력")]),

("act", "활성함수 도감 — 같은 u, 다른 반응", '''from math import erf

def sigmoid(u):            return 1 / (1 + np.exp(-u))                 # σ(u)
def tanh(u):               return np.tanh(u)                           # (eᵘ − e⁻ᵘ)/(eᵘ + e⁻ᵘ)
def relu(u):               return np.maximum(0, u)                     # max(0, u)
def leaky_relu(u, a=0.01): return np.maximum(a * u, u)                 # max(αu, u)
def gelu(u):               return u * 0.5 * (1 + np.vectorize(erf)(u / np.sqrt(2)))  # u·Φ(u)
def silu(u, beta=1.0):     return u * sigmoid(beta * u)                # u·σ(βu), 스위시

u = np.array([-2.0, -0.5, 0.0, 0.5, 2.0])
print("u          ", u)
for f in [step, sigmoid, tanh, relu, leaky_relu, gelu, silu]:
    print(f"{f.__name__:<11}", np.round(f(u), 3))''',
 [("σ(u) = 1 / (1 + e⁻ᵘ)", "def sigmoid", "시그모이드: 0과 1 사이로 부드럽게"),
  ("tanh u = (eᵘ − e⁻ᵘ) / (eᵘ + e⁻ᵘ)", "def tanh", "−1과 1 사이, 0을 가운데로"),
  ("ReLU(u) = max(0, u)", "def relu", "음수는 0, 양수는 그대로"),
  ("LeakyReLU(u) = max(αu, u)", "def leaky_relu", "음수 쪽에 작은 기울기 α를 남김 (PReLU는 α도 학습)"),
  ("GELU(u) = u · Φ(u)", "def gelu", "Φ는 표준정규분포의 누적확률. erf로 계산"),
  ("SiLU(u) = u · σ(βu)", "def silu", "스위시. β = 1이면 SiLU")]),

("perceptron", "단층 퍼셉트론 — 틀리면 고친다", '''class Perceptron:
    def __init__(self, dim, phi=step, w=None, b=0.0):
        self.w = np.zeros(dim) if w is None else np.array(w, float)  # w(0)
        self.b = b                                                    # b(0)
        self.phi = phi

    def predict(self, X):
        return self.phi(X @ self.w + self.b)          # ŷ = φ(w·x + b)

    def fit(self, X, y, epochs=100, eta=0.1, verbose=True):
        for t in range(epochs):                       # 에포크 t = 1, 2, …
            fixes = 0
            for x_k, y_k in zip(X, y):                # 물고기 k를 한 마리씩
                delta = self.predict(x_k) - y_k       # δ = ŷ − y
                self.w = self.w - eta * delta * x_k   # w(t+1) = w(t) − ηδx
                self.b = self.b - eta * delta         # b(t+1) = b(t) − ηδ
                fixes += int(delta != 0)
            loss = np.mean((self.predict(X) - y) ** 2)   # 손실 = 틀린 비율
            if verbose and (t < 2 or fixes == 0 or t == epochs - 1):
                print(f"  에포크 {t+1:3d} | 고친 횟수 {fixes:2d} | 손실 {loss:.4f}")
            if fixes == 0:                            # 한 바퀴 동안 하나도 안 틀림 → 멈춤
                break
        return self''',
 [("w(0) = 0, b(0) = 0", "self.w = np.zeros|self.b = b  ", "처음 가중치와 편향"),
  ("ŷ = φ(w·x + b)", "return self.phi", "지금 가중치로 내린 판정"),
  ("δ = ŷ − y", "delta = self.predict", "판정과 정답의 차이: 맞으면 0, 틀리면 +1 또는 −1"),
  ("w(t+1) = w(t) − η δ x", "self.w = self.w -", "틀린 쪽 반대로 가중치를 조금 옮깁니다"),
  ("b(t+1) = b(t) − η δ", "self.b = self.b -", "편향도 같은 방향으로"),
  ("η", "def fit", "학습률: 한 번에 옮기는 크기 (여기서는 0.1)"),
  ("δ = 0이면 고칠 것이 없음", "if fixes == 0:|break", "한 바퀴 내내 δ = 0이면 학습이 멈춥니다")]),

("handcalc", "손계산 확인 — 첫 번째 고침", '''p = Perceptron(2)                    # w = (0, 0), b = 0에서 출발
y = make_target("Bream")
k = 35                               # 35번 물고기: 로치 (도미가 아니므로 y = 0)
x_k = X[k]
u = x_k @ p.w + p.b
delta = p.predict(x_k) - y[k]
print(fish.loc[k, ["species", "length2_cm", "height_cm"]].tolist())
print("x =", x_k.round(3), "| u =", u, "| ŷ =", p.predict(x_k), "| δ =", delta)
print("새 w =", (p.w - 0.1 * delta * x_k).round(3), "| 새 b =", p.b - 0.1 * delta)''',
 [("u = w·x + b", "u = x_k @", "처음엔 w = 0, b = 0이라 u = 0"),
  ("φ(0) = 1", "delta = p.predict", "u = 0도 문턱을 넘은 것으로 봅니다 → ŷ = 1"),
  ("δ = 1 − 0 = 1", "print(\"x =\"", "도미가 아닌데 도미라고 했으니 틀림"),
  ("w ← w − 0.1 · 1 · x", "print(\"새 w", "로치의 특징 반대쪽으로 가중치가 움직입니다")]),

("run3", "실습 — 세 종을 하나씩 '나머지'와 가르기", '''for sp, ko in [("Bream", "도미"), ("Pike", "강꼬치"), ("Perch", "농어")]:
    y = make_target(sp)
    print(f"[{ko} vs 나머지]")
    p = Perceptron(2).fit(X, y, epochs=100, eta=0.1)
    acc = (p.predict(X) == y).mean()
    base = max(y.mean(), 1 - y.mean())        # 기준선: 많은 쪽으로만 답하기
    print(f"  정확도 {acc:.3f} (기준선 {base:.3f}) | 경계: "
          f"{p.w[0]:+.3f}·x₁ {p.w[1]:+.3f}·x₂ {p.b:+.3f} = 0")''',
 [("w₁x₁ + w₂x₂ + b = 0", "경계: |f\"{p.w[0]", "학습이 끝난 뒤의 결정 경계(직선)"),
  ("기준선 = max(1의 비율, 0의 비율)", "base = max", "아무것도 배우지 않고 많은 쪽만 답할 때의 정확도"),
  ("정확도 = 맞힌 수 ÷ 전체", "acc = ", "ŷ와 y가 같은 비율")]),

("gen", "일반화 오류 — 학습용 100%, 시험용은?", '''rng = np.random.default_rng(3)
idx = rng.permutation(len(fish))
test, train = idx[:48], idx[48:]                    # 30%는 시험용으로 떼어 둠
mu, sd = raw[train].mean(axis=0), raw[train].std(axis=0)   # 기준은 학습용으로만
Xg = (raw - mu) / sd
y = make_target("Bream")

p = Perceptron(2, w=rng.normal(scale=1.0, size=2), b=rng.normal())   # 무작위로 시작
p.fit(Xg[train], y[train], epochs=100, eta=0.1, verbose=False)
tr = (p.predict(Xg[train]) == y[train]).mean()
te = (p.predict(Xg[test]) == y[test]).mean()
gap = np.abs(Xg[train] @ p.w + p.b) / np.linalg.norm(p.w)          # 직선까지의 거리
print(f"학습용 정확도 {tr:.3f} | 시험용 정확도 {te:.3f} ({int(round((1 - te) * 48))}마리 틀림)")
print(f"직선에서 가장 가까운 학습용 물고기까지 거리: {gap.min():.3f} (표준화 단위)")''',
 [("δ = ŷ − y = 0", "p.fit(Xg", "학습용을 모두 맞히는 순간 고침이 멈춥니다"),
  ("거리 = |w·x + b| ÷ ‖w‖", "gap = np.abs", "점에서 직선까지의 거리 (중학교 '점과 직선 사이 거리')"),
  ("오차 = 1 − 시험 정확도", "te = (p.predict|마리 틀림", "처음 보는 물고기에서 틀린 비율 = 일반화 오류")]),
]
