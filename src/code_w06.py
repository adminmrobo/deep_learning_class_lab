# -*- coding: utf-8 -*-
TITLE = "6주 — 훑어보는 필터: 합성곱과 풀링"
NB_NAME = "w06_convolution_pooling"
"""6주 노트북 셀 (키, 제목, 코드, [(식, 코드 조각, 뜻)])."""

CELLS = [
("shift", "한 픽셀만 옮겨도 — 펴서 넣는 신경망의 약점", '''import os
os.environ["TF_CPP_MIN_LOG_LEVEL"] = "3"
import numpy as np
from sklearn.datasets import load_digits
import keras

digits = load_digits()
I = (digits.images / 16.0).astype("float32")             # (1797, 8, 8) 모양 그대로
t = digits.target
rng = np.random.default_rng(0); idx = rng.permutation(len(t))
tr, va, te = idx[:300], idx[300:800], idx[800:]           # 5주와 같은 나누기

def shift(imgs, dx):                                       # 오른쪽으로 dx 픽셀 옮기고 빈 곳은 0
    out = np.zeros_like(imgs)
    if dx >= 0: out[:, :, dx:] = imgs[:, :, :8 - dx]
    else: out[:, :, :8 + dx] = imgs[:, :, -dx:]
    return out

keras.utils.set_random_seed(0)
mlp = keras.Sequential([keras.Input(shape=(8, 8)), keras.layers.Flatten(),
                        keras.layers.Dense(64, activation="relu"), keras.layers.Dense(10, activation="softmax")])
mlp.compile(optimizer="adam", loss="sparse_categorical_crossentropy", metrics=["accuracy"])
es = keras.callbacks.EarlyStopping(monitor="val_loss", patience=15, restore_best_weights=True)
mlp.fit(I[tr], t[tr], validation_data=(I[va], t[va]), epochs=300, batch_size=32, verbose=0, callbacks=[es])
mlp_shift = {dx: float(mlp.evaluate(shift(I[te], dx), t[te], verbose=0)[1]) for dx in [-2, -1, 0, 1, 2]}
print(f"MLP(펴서 넣기) 가중치 {mlp.count_params():,}개")
for dx, a in mlp_shift.items(): print(f"  시험용을 {dx:+d}픽셀 옮기면 정확도 {a:.3f}")''',
 [("x = 펴기(사진)", "keras.layers.Flatten()", "8×8을 한 줄 64개로 — 이웃 정보는 신경망이 따로 배워야 함"),
  ("옮긴 사진 x′(i, j) = x(i, j − dx)", "out[:, :, dx:] = imgs[:, :, :8 - dx]", "같은 숫자를 옆으로 dx 픽셀 이동")]),

("conv", "합성곱 — 작은 창(필터)을 밀며 곱해 더하기", '''def conv2d(x, k):                                          # 패딩 없음, 보폭 1
    H, W = x.shape; kh, kw = k.shape
    out = np.zeros((H - kh + 1, W - kw + 1))
    for i in range(out.shape[0]):
        for j in range(out.shape[1]):
            out[i, j] = np.sum(x[i:i + kh, j:j + kw] * k)  # z(i, j) = Σ Σ x(i+m, j+n) · k(m, n)
    return out

vertical = np.array([[1, 0, -1], [1, 0, -1], [1, 0, -1]], float)    # 세로 경계 찾기
horizontal = vertical.T                                              # 가로 경계 찾기
x0 = digits.images[0]                                                # 정답 0, 밝기 0~16
print("왼쪽 위 3×3 조각\\n", x0[0:3, 2:5].astype(int))
print("그 조각 × 세로 필터 합 =", np.sum(x0[0:3, 2:5] * vertical))
zv, zh = conv2d(x0, vertical), conv2d(x0, horizontal)
print("출력 모양", zv.shape, "| 세로 필터 결과\\n", zv.astype(int))''',
 [("z(i, j) = Σₘ Σₙ x(i + m, j + n) · k(m, n)", "np.sum(x[i:i + kh, j:j + kw] * k)", "창 안의 픽셀과 필터를 자리끼리 곱해 모두 더함"),
  ("출력 크기 = N − K + 1", "np.zeros((H - kh + 1, W - kw + 1))", "8×8에 3×3 창이면 6×6"),
  ("세로 경계 필터", "vertical = np.array", "왼쪽이 밝고 오른쪽이 어두우면 큰 값")]),

("size", "보폭과 패딩 — 출력 크기 공식", '''def out_size(N, K, S=1, P=0): return (N + 2 * P - K) // S + 1          # O = ⌊(N + 2P − K) / S⌋ + 1

cases = [(8, 3, 1, 0), (8, 3, 1, 1), (8, 3, 2, 0), (8, 3, 2, 1), (28, 5, 1, 0), (32, 5, 1, 2)]
for N, K, S, P in cases:
    pad = "same" if P == (K - 1) // 2 and P > 0 else "valid"
    keras_out = keras.layers.Conv2D(1, K, strides=S, padding="valid")(np.zeros((1, N + 2 * P, N + 2 * P, 1), "float32")).shape[1]
    print(f"입력 {N:2d}, 필터 {K}, 보폭 {S}, 패딩 {P} → 공식 {out_size(N, K, S, P):2d} | Keras {keras_out:2d}")''',
 [("O = ⌊(N + 2P − K) / S⌋ + 1", "(N + 2 * P - K) // S + 1", "입력 N, 필터 K, 보폭 S, 패딩 P"),
  ("패딩 P", "N + 2 * P", "가장자리에 0을 P줄씩 둘러 크기를 지킴"),
  ("보폭 S", "strides=S", "창을 S픽셀씩 건너뛰며 밀기")]),

("channel", "채널과 필터 여러 장 — 매개변수 수", '''def conv_params(K, C_in, C_out): return (K * K * C_in + 1) * C_out     # 필터마다 K×K×C_in 가중치 + 편향 1

for K, C_in, C_out in [(3, 1, 8), (3, 8, 16), (5, 3, 32)]:
    layer = keras.layers.Conv2D(C_out, K); layer.build((None, 8, 8, C_in))
    print(f"필터 {K}×{K}, 입력 채널 {C_in}, 필터 {C_out}장 → 공식 {conv_params(K, C_in, C_out):,} | Keras {layer.count_params():,}")
dense = keras.layers.Dense(8 * 6 * 6); dense.build((None, 64))
print(f"같은 출력 크기(8장 × 6×6)를 Dense로 만들면 가중치 {dense.count_params():,}개 — 합성곱은 80개")''',
 [("(K·K·C_in + 1) · C_out", "(K * K * C_in + 1) * C_out", "필터 한 장 = K×K×입력 채널 가중치 + 편향, 그것이 C_out장"),
  ("가중치 공유", "Conv2D(C_out, K)", "같은 필터를 사진 어디서나 다시 씀 — 위치가 달라도 같은 무늬를 찾음")]),

("pool", "풀링 — 작은 이동에 덜 흔들리게 요약", '''def pool(x, size=2, mode="max"):
    H, W = x.shape[0] // size, x.shape[1] // size
    blocks = x[:H * size, :W * size].reshape(H, size, W, size)
    return blocks.max(axis=(1, 3)) if mode == "max" else blocks.mean(axis=(1, 3))   # 2×2마다 최댓값(또는 평균)

zp = np.maximum(zv, 0)                                     # ReLU 뒤 세로 경계 지도(6×6)
print("최대 풀링 2×2 →", pool(zp).shape, "\\n", pool(zp).astype(int))
print("평균 풀링 2×2 →\\n", pool(zp, mode="mean").round(1))
x1 = shift(digits.images[:1] / 16.0, 1)[0] * 16           # 같은 사진을 1픽셀 오른쪽으로
f0, f1 = np.maximum(conv2d(x0, vertical), 0), np.maximum(conv2d(x1, vertical), 0)
cos = lambda a, b: float(np.sum(a * b) / np.sqrt(np.sum(a * a) * np.sum(b * b)))
print(f"1픽셀 옮긴 사진과의 닮음(코사인) — 원본 픽셀 {cos(x0, x1):.3f} | 경계 지도 {cos(f0, f1):.3f} | 경계 지도 + 최대 풀링 {cos(pool(f0), pool(f1)):.3f}")''',
 [("p(i, j) = max 2×2 창", 'blocks.max(axis=(1, 3))', "창 안에서 가장 큰 값만 남김 — 크기는 절반"),
  ("평균 풀링", "blocks.mean(axis=(1, 3))", "창 안의 평균"),
  ("닮음 = a·b / (‖a‖‖b‖)", "cos = lambda a, b", "두 그림이 얼마나 비슷한지(1이면 같은 방향)")]),

("cnn", "작은 CNN 대 MLP — 같은 손글씨, 옮긴 손글씨", '''keras.utils.set_random_seed(0)
cnn = keras.Sequential([keras.Input(shape=(8, 8, 1)),
                        keras.layers.Conv2D(8, 3, padding="same", activation="relu"),   # 8×8×8
                        keras.layers.MaxPooling2D(2),                                    # 4×4×8
                        keras.layers.Conv2D(16, 3, padding="same", activation="relu"),  # 4×4×16
                        keras.layers.MaxPooling2D(2),                                    # 2×2×16
                        keras.layers.Flatten(), keras.layers.Dense(10, activation="softmax")])
cnn.compile(optimizer="adam", loss="sparse_categorical_crossentropy", metrics=["accuracy"])
es = keras.callbacks.EarlyStopping(monitor="val_loss", patience=15, restore_best_weights=True)
hist = cnn.fit(I[tr, ..., None], t[tr], validation_data=(I[va, ..., None], t[va]), epochs=300, batch_size=32, verbose=0, callbacks=[es]).history
cnn_shift = {dx: float(cnn.evaluate(shift(I[te], dx)[..., None], t[te], verbose=0)[1]) for dx in [-2, -1, 0, 1, 2]}
print(f"CNN 가중치 {cnn.count_params():,}개 (MLP {mlp.count_params():,}개) · {len(hist['loss'])}에포크에서 멈춤")
for dx in cnn_shift: print(f"  {dx:+d}픽셀 옮김 | MLP {mlp_shift[dx]:.3f} | CNN {cnn_shift[dx]:.3f}")
cnn.summary(line_length=70)''',
 [("Conv2D(8, 3) → MaxPool(2)", "keras.layers.Conv2D(8, 3", "필터 8장으로 훑고, 2×2 최대 풀링으로 절반"),
  ("8×8×1 → 4×4×8 → 2×2×16 → 10", "keras.layers.Flatten()", "크기는 줄고 채널(무늬 종류)은 늘어남"),
  ("padding='same'", 'padding="same"', "가장자리를 0으로 둘러 크기를 지킴")]),

("aug", "데이터 증강 — 옮긴 사진도 보여 주며 학습", '''def augment(imgs, labels):                                # 원본 + 좌우 1·2픽셀 옮긴 사진 = 5배
    xs = np.concatenate([shift(imgs, dx) for dx in [-2, -1, 0, 1, 2]])
    return xs, np.tile(labels, 5)
Xa, ta = augment(I[tr], t[tr])
res = {}
for name, make in [("MLP", lambda: keras.Sequential([keras.Input(shape=(8, 8, 1)), keras.layers.Flatten(), keras.layers.Dense(64, activation="relu"), keras.layers.Dense(10, activation="softmax")])),
                   ("CNN", lambda: keras.models.clone_model(cnn))]:
    keras.utils.set_random_seed(0); m = make()
    m.compile(optimizer="adam", loss="sparse_categorical_crossentropy", metrics=["accuracy"])
    es = keras.callbacks.EarlyStopping(monitor="val_loss", patience=15, restore_best_weights=True)
    m.fit(Xa[..., None], ta, validation_data=(I[va, ..., None], t[va]), epochs=300, batch_size=32, verbose=0, callbacks=[es])
    res[name] = {dx: float(m.evaluate(shift(I[te], dx)[..., None], t[te], verbose=0)[1]) for dx in [-2, -1, 0, 1, 2]}
print("학습용", len(tr), "장 → 증강 후", len(ta), "장")
for dx in [-2, -1, 0, 1, 2]: print(f"  {dx:+d}픽셀 옮김 | MLP+증강 {res['MLP'][dx]:.3f} | CNN+증강 {res['CNN'][dx]:.3f}")''',
 [("x′ = 옮기기(x, dx), 정답은 그대로", "shift(imgs, dx) for dx in [-2, -1, 0, 1, 2]", "같은 숫자를 조금 옮겨도 같은 숫자라는 것을 데이터로 알려 줌"),
  ("학습용 300 → 1,500장", "np.tile(labels, 5)", "정답 표시는 새로 붙이지 않아도 됨")]),

("filters", "CNN이 배운 필터와 특징 지도", '''W1, b1 = cnn.layers[0].get_weights()                    # (3, 3, 1, 8)
for f in range(8):
    print(f"필터 {f}:", np.round(W1[:, :, 0, f].astype(float), 2).tolist())
fmap = keras.Model(cnn.inputs, cnn.layers[0].output)(I[te[:1], ..., None]).numpy()[0]   # (8, 8, 8)
print("시험용 첫 사진 정답", t[te[0]], "| 필터별 특징 지도 평균 밝기", np.round(fmap.mean(axis=(0, 1)).astype(float), 3).tolist())''',
 [("첫 층 필터 W⁽¹⁾ ∈ ℝ^(3×3×1×8)", "cnn.layers[0].get_weights()", "학습으로 정해진 3×3 무늬 8장"),
  ("특징 지도 = ReLU(x * W + b)", "cnn.layers[0].output", "필터마다 사진 어디에 그 무늬가 있는지")]),
]
