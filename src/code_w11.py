# -*- coding: utf-8 -*-
TITLE = "11주 — 시간 속에서 기억하고 잊는다: RNN·LSTM·GRU"
NB_NAME = "w11_rnn_lstm_gru"
"""11주 노트북 셀 (키, 제목, 코드, [(식, 코드 조각, 뜻)])."""

CELLS = [
("step", "순환 한 걸음 — 지난 기억과 오늘 입력을 섞는다", '''import os
os.environ["TF_CPP_MIN_LOG_LEVEL"] = "3"
import numpy as np
import pandas as pd
import tensorflow as tf
import keras

w_x, w_h, b = 0.8, 0.5, 0.0                                 # 입력 가중치, 기억 가중치, 편향
xs = [1.0, 0.0, 0.0, 0.0, 0.0]                              # 첫날만 신호, 그 뒤는 0
h = 0.0
for t, x in enumerate(xs, 1):
    h = np.tanh(w_x * x + w_h * h + b)                      # h_t = tanh(w_x·x_t + w_h·h_{t−1} + b)
    print(f"t={t}: 입력 {x:.0f} → 기억 h = {h:.4f}")''',
 [("h_t = tanh(w_x·x_t + w_h·h_{t−1} + b)", "np.tanh(w_x * x + w_h * h + b)", "오늘 입력과 어제의 기억을 섞어 새 기억을 만듦"),
  ("같은 가중치를 매일 다시 씀", "for t, x in enumerate(xs, 1)", "시간 방향의 가중치 공유(6주의 공간 공유와 같은 생각)")]),

("data", "항공 승객 — 기준선부터", '''air = pd.read_csv("https://raw.githubusercontent.com/adminmrobo/deep_learning_class_lab/main/data/airline_passengers.csv")
y = air["Passengers"].to_numpy(float); n = len(y); split = 120          # 앞 120달 학습, 뒤 24달 시험
ly = np.log(y)                                                           # 로그: 계절 진폭이 커지는 곱셈 구조를 덧셈으로
rmse = lambda p, q: float(np.sqrt(np.mean((p - q) ** 2)))
test = y[split:]
naive = y[split - 1:n - 1]                                               # 지난달 그대로
snaive = y[split - 12:n - 12]                                            # 작년 같은 달 그대로
growth = np.exp(ly[split - 12:n - 12] + (ly[split - 12:n - 12] - ly[split - 24:n - 24]))   # 작년 같은 달 × 작년의 1년 성장률
print(f"{air['Month'].iloc[0]} ~ {air['Month'].iloc[-1]}, {n}달 | 학습 {split}달 · 시험 {n - split}달")
for name, p in [("지난달 그대로", naive), ("작년 같은 달 그대로", snaive), ("작년 같은 달 × 1년 성장률", growth)]:
    print(f"기준선 {name:16s} 시험 RMSE {rmse(p, test):6.1f}명 | 평균 % 오차 {np.mean(np.abs(p - test) / test) * 100:5.1f}%")''',
 [("ŷ_t = y_{t−1}", "naive = y[split - 1:n - 1]", "지난달 그대로"),
  ("ŷ_t = y_{t−12}", "snaive = y[split - 12:n - 12]", "작년 같은 달 그대로(계절 기준선)"),
  ("ŷ_t = y_{t−12} · (y_{t−12} / y_{t−24})", "growth = np.exp", "작년 같은 달에 1년 성장률을 곱함")]),

("window", "창 회귀 — 지난 12달로 다음 달", '''W = 12
mu, sd = ly[:split].mean(), ly[:split].std(); z = (ly - mu) / sd          # 학습용 기준 표준화
Xw = np.array([z[i - W:i] for i in range(W, n)], "float32")[..., None]; yw = z[W:].astype("float32")
idx = np.arange(W, n); trn, tst = idx < split, idx >= split
back = lambda p: np.exp(np.ravel(p) * sd + mu)                           # 표준화·로그를 되돌려 명으로

def fit_model(make, seeds=(0, 1, 2), epochs=400):
    preds = []
    for s in seeds:
        keras.utils.set_random_seed(s); m = make()
        m.compile(optimizer=keras.optimizers.Adam(1e-2 if "linear" in m.name else 3e-3), loss="mse")
        m.fit(Xw[trn], yw[trn], epochs=epochs, batch_size=16, verbose=0)
        preds.append(back(m.predict(Xw[tst], verbose=0)))
    return np.mean(preds, axis=0), [rmse(p, test) for p in preds]

p_lin, r_lin = fit_model(lambda: keras.Sequential([keras.Input(shape=(W, 1)), keras.layers.Flatten(), keras.layers.Dense(1)], name="linear"))
print(f"창 회귀(지난 12달의 일차식) 시험 RMSE {rmse(p_lin, test):.1f}명 (시드별 {[round(v, 1) for v in r_lin]})")''',
 [("ŷ_t = Σ_{k=1}^{12} a_k·z_{t−k} + c", 'keras.layers.Flatten(), keras.layers.Dense(1)', "지난 12달을 펴서 일차식 — 시간 순서는 모름"),
  ("창 W = 12", "Xw = np.array([z[i - W:i]", "다음 달 하나를 맞히려고 지난 12달을 잘라 씀")]),

("rnn", "SimpleRNN · LSTM · GRU를 그대로 — 처음 보는 높이에서 무너진다", '''make = {
    "SimpleRNN": lambda: keras.Sequential([keras.Input(shape=(W, 1)), keras.layers.SimpleRNN(16), keras.layers.Dense(1)], name="rnn"),
    "LSTM": lambda: keras.Sequential([keras.Input(shape=(W, 1)), keras.layers.LSTM(16), keras.layers.Dense(1)], name="lstm"),
    "GRU": lambda: keras.Sequential([keras.Input(shape=(W, 1)), keras.layers.GRU(16), keras.layers.Dense(1)], name="gru"),
}
P, RS = {"창 회귀": p_lin}, {"창 회귀": r_lin}
for name, mk in make.items():
    P[name], RS[name] = fit_model(mk)
    print(f"{name:9s} 매개변수 {mk().count_params():4d} | 시험 RMSE(시드 3개 평균 예측) {rmse(P[name], test):5.1f}명 | 시드별 {[round(v, 1) for v in RS[name]]}")
print(f"참고: 작년 같은 달 × 1년 성장률 기준선 {rmse(growth, test):.1f}명")''',
 [("SimpleRNN: h_t = tanh(W_x x_t + W_h h_{t−1} + b)", "keras.layers.SimpleRNN(16)", "1단계 식을 뉴런 16개로"),
  ("LSTM: 기억 c_t + 잊음·입력·출력 문", "keras.layers.LSTM(16)", "4개 묶음 가중치 — (1 + 16 + 1)·16·4 = 1,152"),
  ("GRU: 갱신·초기화 문 2개", "keras.layers.GRU(16)", "LSTM을 단순하게 — 묶음 3개")]),

("diff", "추세·계절을 빼고 — 작년 같은 달과의 차이를 맞히기", '''d12 = ly[12:] - ly[:-12]                                   # 작년 같은 달 대비 로그 변화(≈ 성장률)
md, sdd = d12[:split - 12].mean(), d12[:split - 12].std(); zd = (d12 - md) / sdd
Xd = np.array([zd[i - W:i] for i in range(W, len(zd))], "float32")[..., None]; yd = zd[W:].astype("float32")
mon = np.arange(W, len(zd)) + 12; trd, tsd = mon < split, mon >= split
back_d = lambda p: np.exp(ly[mon[tsd] - 12] + np.ravel(p) * sdd + md)    # 작년 같은 달 × 맞힌 변화
PD, RD = {}, {}
for name, mk in [("창 회귀", lambda: keras.Sequential([keras.Input(shape=(W, 1)), keras.layers.Flatten(), keras.layers.Dense(1)], name="linear"))] + list(make.items()):
    preds = []
    for s in (0, 1, 2):
        keras.utils.set_random_seed(s); m = mk(); m.compile(optimizer=keras.optimizers.Adam(3e-3), loss="mse")
        m.fit(Xd[trd], yd[trd], epochs=200, batch_size=16, verbose=0); preds.append(back_d(m.predict(Xd[tsd], verbose=0)))
    PD[name], RD[name] = np.mean(preds, axis=0), [rmse(p, test) for p in preds]
    print(f"{name:9s} 차이를 맞히기 | 시험 RMSE {rmse(PD[name], test):5.1f}명 | 시드별 {[round(v, 1) for v in RD[name]]}")
print(f"기준선(작년 같은 달 × 1년 성장률) {rmse(growth, test):.1f}명 · 학습 평균 변화를 그대로 {rmse(back_d(np.zeros(tsd.sum())), test):.1f}명")''',
 [("d_t = log y_t − log y_{t−12}", "d12 = ly[12:] - ly[:-12]", "추세와 계절을 빼고 남은 '1년 변화'만 맞힘"),
  ("ŷ_t = y_{t−12} · e^{d̂_t}", "back_d = lambda p", "맞힌 변화를 작년 같은 달에 곱해 되돌림")]),

("bptt", "시간 역전파 — 기울기는 며칠 전까지 닿나", '''T = 40; G = {}
xseq = tf.constant(np.random.default_rng(0).normal(0, 1, (1, T, 1)), tf.float32)
for name, layer in [("SimpleRNN", keras.layers.SimpleRNN(16, seed=0)), ("LSTM", keras.layers.LSTM(16, seed=0))]:
    with tf.GradientTape() as tape:
        tape.watch(xseq); out = tf.reduce_sum(layer(xseq))
    g = np.abs(tape.gradient(out, xseq).numpy()[0, :, 0]); G[name] = g   # 마지막 출력에 대한 t번째 입력의 기울기
    print(f"{name:9s} | 기울기 크기 — 마지막 날 {g[-1]:.3f} · 10일 전 {g[-11]:.4f} · 20일 전 {g[-21]:.2e} · 39일 전 {g[0]:.2e}")''',
 [("∂h_T/∂x_t = ∂h_T/∂h_{t} · ∂h_t/∂x_t", "tape.gradient(out, xseq)", "시간을 거꾸로 거슬러 연쇄법칙 — 2주 역전파를 시간 방향으로"),
  ("tanh′ ≤ 1을 날마다 곱함", 'keras.layers.SimpleRNN(16, seed=0)', "멀리 거슬러 갈수록 기울기가 줄어듦(4주 소실과 같은 모양)")]),

("memory", "덧셈 과제 — 멀리 떨어진 두 날을 기억해 더하기", '''def adding(T, n, seed):
    r = np.random.default_rng(seed); v = r.uniform(0, 1, (n, T)); mk = np.zeros((n, T))
    a = r.integers(0, T // 10 + 1, n); b = r.integers(T // 2, T, n)          # 앞쪽 한 날, 뒤쪽 한 날에 표시
    mk[np.arange(n), a] = 1; mk[np.arange(n), b] = 1
    return np.stack([v, mk], -1).astype("float32"), (v[np.arange(n), a] + v[np.arange(n), b]).astype("float32")

MEM = {}
for T in [20, 60]:
    xtr, ytr = adding(T, 4000, 0); xte, yte = adding(T, 500, 1)
    base = float(np.mean((yte - 1) ** 2))                                   # 늘 1이라고 답하기(평균)
    for name, L in [("SimpleRNN", keras.layers.SimpleRNN), ("LSTM", keras.layers.LSTM), ("GRU", keras.layers.GRU)]:
        keras.utils.set_random_seed(0)
        m = keras.Sequential([keras.Input(shape=(T, 2)), L(32), keras.layers.Dense(1)])
        m.compile(optimizer=keras.optimizers.Adam(3e-3), loss="mse"); m.fit(xtr, ytr, epochs=20, batch_size=64, verbose=0)
        MEM[(name, T)] = float(m.evaluate(xte, yte, verbose=0))
    MEM[("기준선", T)] = base
    print(f"T = {T:2d}일 | 시험 MSE — SimpleRNN {MEM[('SimpleRNN', T)]:.4f} · LSTM {MEM[('LSTM', T)]:.4f} · GRU {MEM[('GRU', T)]:.4f} | 늘 1이라고 답하기 {base:.4f}")''',
 [("정답 = 표시된 두 날의 값의 합", "v[np.arange(n), a] + v[np.arange(n), b]", "앞쪽 표시를 T일 가까이 기억했다가 뒤쪽 값과 더해야 함"),
  ("LSTM: c_t = f_t ⊙ c_{t−1} + i_t ⊙ c̃_t", "keras.layers.LSTM", "잊음 문 f가 1에 가까우면 기억이 그대로 흐름 — 9주 지름길과 같은 생각")]),
]

PANEL_DUMP = '''r1 = lambda a: [round(float(v), 1) for v in _np.ravel(a)]
_out = {"y": r1(y), "split": split, "base": {"지난달 그대로": r1(naive), "작년 같은 달 그대로": r1(snaive), "작년 같은 달 × 성장률": r1(growth)},
        "P": {k: r1(v) for k, v in P.items()}, "RS": RS, "PD": {k: r1(v) for k, v in PD.items()}, "RD": RD,
        "G": {k: [float(f"{x:.3e}") for x in v] for k, v in G.items()}, "MEM": {f"{a}|{b}": v for (a, b), v in MEM.items()}}
_OUT.write_text(_js.dumps(_out, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")'''
