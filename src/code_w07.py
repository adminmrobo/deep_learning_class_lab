# -*- coding: utf-8 -*-
TITLE = "7주 — 첫 CNN: LeNet-5"
NB_NAME = "w07_lenet5"
"""7주 노트북 셀 (키, 제목, 코드, [(식, 코드 조각, 뜻)])."""

CELLS = [
("data32", "32×32로 키운 손글씨 — LeNet-5의 입력 크기", '''import os
os.environ["TF_CPP_MIN_LOG_LEVEL"] = "3"
import numpy as np
import tensorflow as tf
import keras
from sklearn.datasets import load_digits

digits = load_digits()
I8 = (digits.images / 16.0).astype("float32")[..., None]                  # (1797, 8, 8, 1)
I = tf.image.resize(I8, (32, 32), method="bilinear").numpy()               # (1797, 32, 32, 1) — 4배 확대
t = digits.target
rng = np.random.default_rng(0); idx = rng.permutation(len(t))
tr, va, te = idx[:300], idx[300:800], idx[800:]                            # 5·6주와 같은 나누기
print("8×8 →", I.shape[1:], "| 학습·검증·시험", len(tr), len(va), len(te))
print("밝기 범위", float(I.min()), "~", round(float(I.max()), 3))
# Colab에서 진짜 MNIST(28×28, 6만 장)로 바꾸려면: (x, y), (xt, yt) = keras.datasets.mnist.load_data() 후 2픽셀씩 패딩해 32×32로''',
 [("8×8 → 32×32 (쌍선형 보간)", 'tf.image.resize(I8, (32, 32), method="bilinear")', "이웃 픽셀 사이를 부드럽게 채워 4배 확대"),
  ("같은 나누기 300 · 500 · 997", "tr, va, te = idx[:300]", "5·6주와 같은 사진으로 비교")]),

("lenet", "LeNet-5 쌓기 — 층마다 모양과 매개변수", '''def lenet5(act="tanh", pool=keras.layers.AveragePooling2D, seed=0):
    keras.utils.set_random_seed(seed)
    return keras.Sequential([
        keras.Input(shape=(32, 32, 1)),
        keras.layers.Conv2D(6, 5, activation=act, name="C1"),        # 32 → 28, 필터 6장
        pool(2, name="S2"),                                           # 28 → 14
        keras.layers.Conv2D(16, 5, activation=act, name="C3"),       # 14 → 10, 필터 16장
        pool(2, name="S4"),                                           # 10 → 5
        keras.layers.Conv2D(120, 5, activation=act, name="C5"),      # 5 → 1, 필터 120장
        keras.layers.Flatten(),
        keras.layers.Dense(84, activation=act, name="F6"),
        keras.layers.Dense(10, activation="softmax", name="OUT")], name="LeNet5")

net = lenet5()
formula = {"C1": (5*5*1 + 1)*6, "C3": (5*5*6 + 1)*16, "C5": (5*5*16 + 1)*120, "F6": (120 + 1)*84, "OUT": (84 + 1)*10}
for layer in net.layers:
    n = layer.count_params(); f = formula.get(layer.name, 0)
    print(f"{layer.name:8s} 출력 {str(layer.output.shape[1:]):14s} 매개변수 {n:6,d}  (공식 {f:6,d})")
print("합계", f"{net.count_params():,}")''',
 [("C1: (5·5·1 + 1)·6 = 156", '"C1": (5*5*1 + 1)*6', "5×5 필터 6장 — 6주의 (K·K·C_in + 1)·C_out"),
  ("C3: (5·5·6 + 1)·16 = 2,416", '"C3": (5*5*6 + 1)*16', "앞 층 6장을 모두 보는 5×5×6 필터 16장"),
  ("C5: 5×5 입력에 5×5 필터 → 1×1", 'Conv2D(120, 5, activation=act, name="C5")', "출력이 1×1이라 사실상 완전연결"),
  ("32 → 28 → 14 → 10 → 5 → 1", 'pool(2, name="S2")', "합성곱은 4씩, 풀링은 절반씩")]),

("train", "학습 — 1998년식(tanh·평균 풀링) 대 요즘식(ReLU·최대 풀링)", '''def train(model, X, y, epochs=300):
    model.compile(optimizer=keras.optimizers.Adam(0.001), loss="sparse_categorical_crossentropy", metrics=["accuracy"])
    es = keras.callbacks.EarlyStopping(monitor="val_loss", patience=20, restore_best_weights=True)
    h = model.fit(X, y, validation_data=(I[va], t[va]), epochs=epochs, batch_size=32, verbose=0, callbacks=[es]).history
    return h

H = {}
models = {"1998년식 (tanh · 평균 풀링)": lenet5("tanh", keras.layers.AveragePooling2D),
          "요즘식 (ReLU · 최대 풀링)": lenet5("relu", keras.layers.MaxPooling2D)}
for name, m in models.items():
    H[name] = train(m, I[tr], t[tr])
    print(f"{name:20s} {len(H[name]['loss']):3d}에포크에서 멈춤 | 검증 {max(H[name]['val_accuracy']):.3f} | 시험 {m.evaluate(I[te], t[te], verbose=0)[1]:.3f}")''',
 [("tanh · 평균 풀링", 'lenet5("tanh", keras.layers.AveragePooling2D)', "1998년 논문에 가까운 설정"),
  ("ReLU · 최대 풀링", 'lenet5("relu", keras.layers.MaxPooling2D)', "2012년 이후 흔한 설정(4·6주)")]),

("compare", "MLP · 6주 작은 CNN · LeNet-5 — 크기, 성적, 이동", '''def shift(imgs, dx):
    out = np.zeros_like(imgs)
    if dx >= 0: out[:, :, dx:] = imgs[:, :, :32 - dx]
    else: out[:, :, :32 + dx] = imgs[:, :, -dx:]
    return out

keras.utils.set_random_seed(0)
mlp = keras.Sequential([keras.Input(shape=(32, 32, 1)), keras.layers.Flatten(), keras.layers.Dense(64, activation="relu"), keras.layers.Dense(10, activation="softmax")])
keras.utils.set_random_seed(0)
small = keras.Sequential([keras.Input(shape=(32, 32, 1)), keras.layers.Conv2D(8, 3, padding="same", activation="relu"), keras.layers.MaxPooling2D(2),
                          keras.layers.Conv2D(16, 3, padding="same", activation="relu"), keras.layers.MaxPooling2D(2), keras.layers.Flatten(), keras.layers.Dense(10, activation="softmax")])
for name, m in [("MLP", mlp), ("6주식 작은 CNN", small)]: H[name] = train(m, I[tr], t[tr])
lenet = models["요즘식 (ReLU · 최대 풀링)"]
SH = [-8, -4, 0, 4, 8]                                                     # 32×32에서 4픽셀 = 원래 8×8의 1픽셀
table = {}
for name, m in [("MLP", mlp), ("6주식 작은 CNN", small), ("LeNet-5", lenet)]:
    table[name] = [m.count_params()] + [float(m.evaluate(shift(I[te], d), t[te], verbose=0)[1]) for d in SH]
    print(f"{name:14s} 매개변수 {table[name][0]:7,d} | 이동 " + " ".join(f"{d:+d}:{a:.3f}" for d, a in zip(SH, table[name][1:])))''',
 [("4픽셀 이동(32×32) = 1픽셀(8×8)", "SH = [-8, -4, 0, 4, 8]", "6주와 같은 크기의 흔들림"),
  ("매개변수 수", "m.count_params()", "Flatten 뒤 Dense가 큰 MLP와 비교")]),

("more", "학습용을 늘리면 — 누가 더 이득을 보나", '''pool_idx = np.concatenate([tr, va])                                         # 시험용 997장은 그대로 둠
grow = {}
for n_tr in [300, 700]:
    trn, vl = pool_idx[:n_tr], (va if n_tr == 300 else va[-100:])
    for name in ["MLP", "LeNet-5"]:
        keras.utils.set_random_seed(0)
        m = (keras.Sequential([keras.Input(shape=(32, 32, 1)), keras.layers.Flatten(), keras.layers.Dense(64, activation="relu"), keras.layers.Dense(10, activation="softmax")])
             if name == "MLP" else lenet5("relu", keras.layers.MaxPooling2D))
        m.compile(optimizer=keras.optimizers.Adam(0.001), loss="sparse_categorical_crossentropy", metrics=["accuracy"])
        m.fit(I[trn], t[trn], validation_data=(I[vl], t[vl]), epochs=200, batch_size=32, verbose=0,
              callbacks=[keras.callbacks.EarlyStopping(monitor="val_loss", patience=15, restore_best_weights=True)])
        grow[(name, n_tr)] = float(m.evaluate(I[te], t[te], verbose=0)[1])
for name in ["MLP", "LeNet-5"]:
    print(f"{name:8s} 학습용 300장 → 시험 {grow[(name, 300)]:.3f} | 700장 → {grow[(name, 700)]:.3f} | 늘어난 폭 {grow[(name, 700)] - grow[(name, 300)]:+.3f}")''',
 [("학습용 300 → 700장(검증 100장)", "pool_idx[:n_tr]", "시험용 997장은 건드리지 않고 학습용만 늘림"),
  ("늘어난 폭", "grow[(name, 700)] - grow[(name, 300)]", "데이터가 늘 때 어느 구조가 더 크게 좋아지나")]),

("maps", "층을 따라가 보기 — 특징 지도의 크기와 수", '''probe = keras.Model(lenet.inputs, [lenet.get_layer(n).output for n in ["C1", "S2", "C3", "S4", "C5"]])
x = I[te[:1]]
outs = probe(x)
for n, o in zip(["C1", "S2", "C3", "S4", "C5"], outs):
    o = o.numpy()[0]
    print(f"{n}: 모양 {o.shape} | 0보다 큰 비율 {float((o > 0).mean()):.2f} | 최댓값 {float(o.max()):.2f}")
print("이 사진의 정답", t[te[0]], "| 판정", int(lenet.predict(x, verbose=0).argmax()))''',
 [("C1 지도 28×28×6", '"C1", "S2", "C3"', "필터 6장마다 지도 하나"),
  ("C5 1×1×120", "probe(x)", "사진 전체를 120개 숫자로 요약")]),

("errors", "어디서 틀리나 — 혼동과 확신", '''p = lenet.predict(I[te], verbose=0); pred = p.argmax(1); conf = p.max(1)
C = np.zeros((10, 10), int)
for a, b in zip(t[te], pred): C[a, b] += 1
wrong = np.where(pred != t[te])[0]
print(f"시험 997장 중 틀린 {len(wrong)}장 | 맞힌 사진 평균 확신 {conf[pred == t[te]].mean():.3f} | 틀린 사진 평균 확신 {conf[wrong].mean():.3f}")
print("자주 헷갈린 짝(3번 이상):", [(int(a), int(b), int(C[a, b])) for a in range(10) for b in range(10) if a != b and C[a, b] >= 3])
for th in [0.5, 0.8, 0.95]:
    keep = conf >= th
    print(f"확신 {th} 이상만 자동 판정: 처리 {keep.mean():.3f} | 그중 정확도 {(pred[keep] == t[te][keep]).mean():.3f} | 사람에게 넘김 {int((~keep).sum())}장")''',
 [("확신 = max p", "conf = p.max(1)", "가장 큰 확률 — 2주 확신 문턱과 같은 생각"),
  ("문턱 이상만 자동, 나머지는 사람", "keep = conf >= th", "수표 인식 시스템이 실제로 쓴 방식")]),
]
