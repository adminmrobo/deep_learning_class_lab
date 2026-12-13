# -*- coding: utf-8 -*-
TITLE = "15주 — 최종 보스: 혼자 하루 근무 (시아판 하루 대 모아판 하루)"
NB_NAME = "w15_final_exam"
"""15주 시험 노트북 셀. 함정 버전도 실제로 돌린 숫자를 씁니다."""

CELLS = [
("setup", "시험 준비 — 항공 승객 · 손글씨 · 짝짓기 기록", '''import os, random
os.environ["TF_CPP_MIN_LOG_LEVEL"] = "3"
import numpy as np, pandas as pd, torch, torch.nn as nn
from sklearn.datasets import load_digits
air = pd.read_csv("https://raw.githubusercontent.com/adminmrobo/deep_learning_class_lab/main/data/airline_passengers.csv")
y = air["Passengers"].to_numpy(float); ly = np.log(y); n = len(y)
rmse = lambda p, q: float(np.sqrt(np.mean((np.asarray(p) - np.asarray(q)) ** 2)))
def lin_fit(X, t):                                         # 창 회귀(일차식)를 최소제곱으로 — 시드 흔들림 없음
    A = np.c_[X, np.ones(len(X))]; return np.linalg.lstsq(A, t, rcond=None)[0]
lin_pred = lambda w, X: np.c_[X, np.ones(len(X))] @ w
print(f"항공 승객 {n}달 | 마지막 24달(1959~1960)이 '실제로 올 미래'")''',
 [("창 회귀 = 최소제곱", "np.linalg.lstsq(A, t, rcond=None)", "11주 창 회귀를 학습 없이 정확히 푼 것 — 비교를 흔들림 없이")]),

("a_sia", "의뢰 A (X1 입고량 예측) — 시아판 하루", '''# 시아판: 1958년까지 기록으로 모델을 고르면서, 달을 무작위로 섞어 나누고 전체로 표준화
past = ly[:120]; d = past[12:] - past[:-12]; W = 12
Xp = np.array([d[i - W:i] for i in range(W, len(d))]); tp = d[W:]
mu, sd = Xp.mean(), Xp.std()                               # 함정 ① 검증 달까지 포함한 평균·표준편차
idx = np.random.default_rng(0).permutation(len(tp)); k = int(len(tp) * 0.8)
tr_i, va_i = idx[:k], idx[k:]                              # 함정 ② 미래 달이 학습에, 과거 달이 검증에 섞임
w = lin_fit((Xp[tr_i] - mu) / sd, tp[tr_i])
base_i = np.arange(len(tp)) + W + 12                        # 각 정답 달의 위치
rep = rmse(np.exp(past[base_i[va_i] - 12] + lin_pred(w, (Xp[va_i] - mu) / sd)), np.exp(past[base_i[va_i]]))
print(f"시아판 보고: 검증 RMSE {rep:.1f}명 (무작위로 섞은 검증)")
# 실제 미래(1959~1960)에 써 보면
dd = ly[12:] - ly[:-12]; Xf = np.array([dd[i - W:i] for i in range(len(dd) - 24, len(dd))])
real_sia = rmse(np.exp(ly[120 - 12:n - 12] + lin_pred(w, (Xf - mu) / sd)), y[120:])
print(f"실제로 온 미래 24달에 쓰면 RMSE {real_sia:.1f}명")''',
 [("함정: 무작위로 섞어 나누기", "np.random.default_rng(0).permutation(len(tp))", "시계열에서 미래를 보고 과거를 맞히는 셈 — 누수"),
  ("함정: 전체로 표준화", "mu, sd = Xp.mean(), Xp.std()", "검증 자료의 정보가 학습에 새어 들어감")]),

("a_moa", "의뢰 A — 모아판 하루", '''# 모아판: 시간 순서대로 — 앞 96달로 학습, 그다음 12달로 검증해 고르고, 마지막 24달은 한 번만
d_all = ly[12:] - ly[:-12]; Xa = np.array([d_all[i - W:i] for i in range(W, len(d_all))]); ta = d_all[W:]
mon = np.arange(W, len(d_all)) + 12                        # 정답 달
tr_m, va_m, te_m = mon < 108, (mon >= 108) & (mon < 120), mon >= 120
mu2, sd2 = Xa[tr_m].mean(), Xa[tr_m].std()                 # 학습용으로만 표준화
w2 = lin_fit((Xa[tr_m] - mu2) / sd2, ta[tr_m])
val_moa = rmse(np.exp(ly[mon[va_m] - 12] + lin_pred(w2, (Xa[va_m] - mu2) / sd2)), y[mon[va_m]])
w2 = lin_fit((Xa[tr_m | va_m] - mu2) / sd2, ta[tr_m | va_m])                  # 고른 뒤 1958년까지로 다시 학습
real_moa = rmse(np.exp(ly[mon[te_m] - 12] + lin_pred(w2, (Xa[te_m] - mu2) / sd2)), y[120:])
g_base = rmse(np.exp(ly[108:n - 12] + (ly[108:n - 12] - ly[96:n - 24])), y[120:])
avg_base = rmse(np.exp(ly[108:n - 12] + ta[tr_m | va_m].mean()), y[120:])
print(f"모아판 보고: 검증(1958년) RMSE {val_moa:.1f}명")
print(f"실제 미래 24달 RMSE {real_moa:.1f}명 | 기준선 — 작년 × 성장률 {g_base:.1f}명 · 작년 × 평균 변화 {avg_base:.1f}명")''',
 [("시간 순서 나누기", "tr_m, va_m, te_m = mon < 108", "과거로 배우고 그 뒤로 검증, 미래는 한 번만"),
  ("학습용으로만 표준화", "mu2, sd2 = Xa[tr_m].mean()", "3주 배포 규칙과 같음"),
  ("기준선과 함께 보고", "g_base = rmse", "11주 원칙 — 기준선을 넘었을 때만 의미")]),

("b_sia", "의뢰 B (X2 이상 거래·불량 탐지) — 시아판 하루", '''torch.manual_seed(0)
dg = load_digits(); X = torch.tensor(dg.data / 16.0, dtype=torch.float32)
p = np.random.default_rng(0).permutation(len(X)); trn, h1, h2 = p[:1200], p[1200:1500], p[1500:]   # 학습 · 시아가 쓴 시험 · 처음 보는 시험
def defect(x, seed):
    r = np.random.default_rng(seed); x = x.clone().reshape(-1, 8, 8)
    for i in range(len(x)):
        a, b = r.integers(0, 6, 2); x[i, a:a + 3, b:b + 3] = 1.0
    return x.reshape(-1, 64)
ae = nn.Sequential(nn.Linear(64, 32), nn.ReLU(), nn.Linear(32, 8), nn.Linear(8, 32), nn.ReLU(), nn.Linear(32, 64), nn.Sigmoid())
opt = torch.optim.Adam(ae.parameters(), 3e-3)
for ep in range(150):
    for i in range(0, 1200, 64):
        b = X[trn[i:i + 64]]; loss = ((ae(b) - b) ** 2).mean(); opt.zero_grad(); loss.backward(); opt.step()
err = lambda A: ((ae(A) - A) ** 2).mean(1).detach().numpy()   # 사진마다 복원 오차
def score(e_ok, e_bad, th): return (np.mean(e_bad > th) + np.mean(e_ok <= th)) / 2      # 불량 잡기·정상 통과의 평균
e1_ok, e1_bad = err(X[h1]), err(defect(X[h1], 1)); e2_ok, e2_bad = err(X[h2]), err(defect(X[h2], 2))
cands = np.quantile(np.r_[e1_ok, e1_bad], np.linspace(0.01, 0.99, 99))
th_sia = float(cands[np.argmax([score(e1_ok, e1_bad, c) for c in cands])])   # 함정: 시험 정답을 보고 문턱을 고름
print(f"시아판 보고: 문턱 {th_sia:.4f}, 시험 점수 {score(e1_ok, e1_bad, th_sia):.3f} (문턱을 고른 그 시험)")
print(f"처음 보는 자료(새 정상 {len(h2)}장·새 불량 {len(h2)}장)에 쓰면 {score(e2_ok, e2_bad, th_sia):.3f}")''',
 [("함정: 시험 정답으로 문턱 고르기", "np.argmax([score(e1_ok, e1_bad, c) for c in cands])", "같은 시험으로 고르고 같은 시험으로 보고 — 점수가 부풀려짐(5주 검증·시험 구분)")]),

("b_moa", "의뢰 B — 모아판 하루", '''th_moa = float(np.quantile(err(X[trn]), 0.95))            # 정상 학습용의 95% 지점(10주) — 시험 정답을 보지 않음
print(f"모아판: 문턱 {th_moa:.4f} | 처음 보는 자료 점수 {score(e2_ok, e2_bad, th_moa):.3f} (불량 잡기 {np.mean(e2_bad > th_moa):.3f} · 정상 통과 {np.mean(e2_ok <= th_moa):.3f})")''',
 [("문턱 = 정상 학습용 95% 지점", "np.quantile(err(X[trn]), 0.95)", "시험 정답 없이 미리 정한 기준")]),

("c_moa", "의뢰 C (X3 상담 — 배송일 안내) — 모아판 하루", '''KEYS, VALS = "ABCDEFGH", "abcdefghijklmnopqrstuvwxyz"     # 주문 번호 A~H, 배송일 a~z(기호로 줄임)
vocab = list(KEYS + VALS + "=,;"); vi = {c: i for i, c in enumerate(vocab)}
class TinyGPT(nn.Module):
    def __init__(self, V, d=64, h=4, L=2, ctx=32):
        super().__init__(); self.tok = nn.Embedding(V, d); self.pos = nn.Embedding(ctx, d)
        self.blocks = nn.TransformerEncoder(nn.TransformerEncoderLayer(d, h, 4 * d, dropout=0.0, batch_first=True, norm_first=True), L)
        self.ln = nn.LayerNorm(d); self.head = nn.Linear(d, V); self.register_buffer("mask", nn.Transformer.generate_square_subsequent_mask(ctx))
    def forward(self, x):
        T = x.shape[1]; return self.head(self.ln(self.blocks(self.tok(x) + self.pos(torch.arange(T)), mask=self.mask[:T, :T], is_causal=True)))
def rec(rng):                                              # 주문 기록 한 건: 'C=x;C=' → x
    k, v = rng.choice(KEYS), rng.choice(VALS); return [vi[c] for c in f"{k}={v};{k}="], vi[v]
torch.manual_seed(0); bot = TinyGPT(len(vocab)); opt = torch.optim.AdamW(bot.parameters(), 3e-3); rng = random.Random(0)
for s in range(1500):                                      # 문맥에 기록 한 건을 주면 그 값을 답하도록 학습(14주: 예시 1개는 따라 함)
    xs, ys = zip(*[rec(rng) for _ in range(64)]); loss = nn.functional.cross_entropy(bot(torch.tensor(xs))[:, -1], torch.tensor(ys))
    opt.zero_grad(); loss.backward(); opt.step()
orders = {k: random.Random(7).choice(VALS) for k in KEYS}   # 주문 시스템의 실제 배송일
r2 = random.Random(9); qs = [r2.choice(KEYS) for _ in range(200)]
@torch.no_grad()
def ask(prompt):
    p = torch.softmax(bot(torch.tensor([[vi[c] for c in prompt]]))[0, -1], 0); return vocab[int(p.argmax())], float(p.max())
# 모아판: 주문 시스템을 찾지 않고 질문만 넣음 → 모델이 '기억'으로 답함
ans = [ask(f";{q}=") for q in qs]
acc = np.mean([a == orders[q] for (a, _), q in zip(ans, qs)])
print(f"모아판(질문만): 배송일 정답률 {acc:.3f} · 확신 평균 {np.mean([c for _, c in ans]):.3f} · 모른다고 한 비율 0.000")''',
 [("함정: 사실을 모델 기억에 맡김", 'ask(f";{q}=")', "근거 없이 물으면 그럴듯한 날짜를 지어냄(14주 환각)")]),

("c_sia", "의뢰 C — 시아판 하루", '''# 시아판: 주문 시스템에서 해당 주문 기록을 찾아 문맥에 넣고(RAG), 기록이 없으면 '확인 후 안내'
def answer(q, system):
    if q not in system: return "확인 후 안내", 1.0
    return ask(f"{q}={system[q]};{q}=")
ans2 = [answer(q, orders) for q in qs]
print(f"시아판(검색해 넣기): 배송일 정답률 {np.mean([a == orders[q] for (a, _), q in zip(ans2, qs)]):.3f}")
partial = {k: v for k, v in orders.items() if k in "ABCDEF"}   # 시스템에 G·H 기록이 아직 없는 날
ans3 = [answer(q, partial) for q in qs]
missing = [q for q in qs if q not in partial]
print(f"기록 일부가 없는 날: 기록 있는 질문 정답률 {np.mean([a == orders[q] for (a, _), q in zip(ans3, qs) if q in partial]):.3f} · 기록 없는 {len(missing)}건은 모두 '확인 후 안내'")''',
 [("검색 → 문맥에 넣기", 'ask(f"{q}={system[q]};{q}=")', "근거를 문맥에 넣으면 따라 함(14주 예시 1개 = 1.000)"),
  ("근거가 없으면 답하지 않기", 'return "확인 후 안내", 1.0', "모델이 아니라 규칙이 '모른다'를 책임짐")]),
]

PANEL_DUMP = """_out = {"a": {"sia_rep": rep, "sia_real": real_sia, "moa_val": val_moa, "moa_real": real_moa, "g_base": g_base, "avg_base": avg_base},
        "b": {"th_sia": th_sia, "sia_rep": float(score(e1_ok, e1_bad, th_sia)), "sia_new": float(score(e2_ok, e2_bad, th_sia)), "th_moa": th_moa, "moa_new": float(score(e2_ok, e2_bad, th_moa)),
              "eok": [round(float(v), 4) for v in e2_ok], "ebad": [round(float(v), 4) for v in e2_bad]},
        "c": {"moa_acc": float(acc), "moa_conf": float(np.mean([c for _, c in ans])), "sia_acc": float(np.mean([a == orders[q] for (a, _), q in zip(ans2, qs)])), "missing": len(missing)}}
_OUT.write_text(_js.dumps(_out, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")"""
