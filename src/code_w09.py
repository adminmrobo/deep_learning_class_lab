# -*- coding: utf-8 -*-
TITLE = "9주 — 경험을 빌려 본다: CNN 계보와 전이학습"
NB_NAME = "w09_cnn_family_transfer"
"""9주 노트북 셀 (키, 제목, 코드, [(식, 코드 조각, 뜻)])."""

CELLS = [
("family", "계보 읽기 — 네 모델의 크기를 직접 세기", '''import os
os.environ["TF_CPP_MIN_LOG_LEVEL"] = "3"
import numpy as np
import keras
from sklearn.datasets import load_digits

def alexnet():                                             # 2012년 구조(한 갈래로 합친 판), 입력 227×227×3
    L = keras.layers
    return keras.Sequential([keras.Input(shape=(227, 227, 3)),
        L.Conv2D(96, 11, strides=4, activation="relu"), L.MaxPooling2D(3, 2),
        L.Conv2D(256, 5, padding="same", activation="relu"), L.MaxPooling2D(3, 2),
        L.Conv2D(384, 3, padding="same", activation="relu"), L.Conv2D(384, 3, padding="same", activation="relu"),
        L.Conv2D(256, 3, padding="same", activation="relu"), L.MaxPooling2D(3, 2), L.Flatten(),
        L.Dense(4096, activation="relu"), L.Dropout(0.5), L.Dense(4096, activation="relu"), L.Dropout(0.5), L.Dense(1000, activation="softmax")], name="AlexNet")

fam = {}
for name, make in [("AlexNet (2012)", alexnet),
                   ("VGG16 (2014)", lambda: keras.applications.VGG16(weights=None)),
                   ("ResNet50 (2015)", lambda: keras.applications.ResNet50(weights=None)),
                   ("MobileNetV2 (2018)", lambda: keras.applications.MobileNetV2(weights=None))]:
    m = make()                                              # weights=None: 구조만 만들고 내려받지 않음
    conv = sum(1 for l in m.layers if isinstance(l, keras.layers.Conv2D))
    fam[name] = (m.count_params(), conv)
    print(f"{name:20s} 매개변수 {m.count_params():>12,d} | 합성곱 층 {conv:3d}개")
    del m''',
 [("구조만 만들기", "weights=None", "학습된 가중치를 내려받지 않고 층 구조만 — 매개변수 수를 셀 수 있음"),
  ("AlexNet: 11×11 보폭 4", "Conv2D(96, 11, strides=4", "큰 사진을 첫 층에서 크게 줄임")]),

("vgg", "VGG의 생각 — 3×3을 두 번이면 5×5를 본다", '''C = 64
one5 = 5 * 5 * C * C                                       # 5×5 합성곱 한 번(편향 제외)
two3 = 2 * (3 * 3 * C * C)                                 # 3×3 합성곱 두 번
print(f"채널 {C}: 5×5 한 번 {one5:,}개 | 3×3 두 번 {two3:,}개 | 비율 {two3 / one5:.2f}")
print("보는 범위(수용 영역): 3×3 한 번 = 3, 두 번 = 3 + 2 = 5, 세 번 = 7")
for C in [64, 128, 256]:
    print(f"  채널 {C:3d}: 7×7 한 번 {7*7*C*C:>9,d} | 3×3 세 번 {3*9*C*C:>9,d}")''',
 [("수용 영역: 3 → 5 → 7", "3 + 2 = 5", "3×3을 겹칠 때마다 보는 범위가 2씩 넓어짐"),
  ("2·(3·3·C²) &lt; 5·5·C²", "two3 = 2 * (3 * 3 * C * C)", "같은 범위를 더 적은 매개변수로, 활성함수는 한 번 더")]),

("onebyone", "GoogLeNet의 1×1 — 채널을 줄여 계산을 아낀다", '''H = W = 28; C_in, C_out, mid = 192, 32, 16
direct = H * W * C_out * (5 * 5 * C_in)                    # 5×5 합성곱 곱셈 수
bottle = H * W * mid * (1 * 1 * C_in) + H * W * C_out * (5 * 5 * mid)   # 1×1로 16채널로 줄인 뒤 5×5
print(f"28×28×192 → 5×5 합성곱 32장: 곱셈 {direct / 1e6:.1f}백만 번")
print(f"1×1로 16채널로 줄인 뒤 5×5: 곱셈 {bottle / 1e6:.1f}백만 번 ({direct / bottle:.1f}배 적음)")
a = keras.layers.Conv2D(32, 5, padding="same"); a.build((None, 28, 28, 192))
b1 = keras.layers.Conv2D(16, 1); b1.build((None, 28, 28, 192)); b2 = keras.layers.Conv2D(32, 5, padding="same"); b2.build((None, 28, 28, 16))
print(f"매개변수: 바로 {a.count_params():,} | 1×1 + 5×5 {b1.count_params() + b2.count_params():,}")''',
 [("곱셈 = H·W·C_out·(K·K·C_in)", "H * W * C_out * (5 * 5 * C_in)", "출력 자리마다 필터 한 장의 곱셈"),
  ("1×1 합성곱", "keras.layers.Conv2D(16, 1)", "자리마다 채널만 섞어 192 → 16으로 줄임(병목)")]),

("resnet", "ResNet의 지름길 — 20층, 50층을 쌓아도 배운다", '''digits = load_digits(); I = (digits.images / 16.0).astype("float32")[..., None]; t = digits.target
d = np.random.default_rng(0).permutation(len(t)); tr, va, te = d[:300], d[300:800], d[800:]   # 5~8주와 같은 나누기

def deep_cnn(residual, n_blocks, seed=0):
    keras.utils.set_random_seed(seed)
    x_in = keras.Input(shape=(8, 8, 1)); h = keras.layers.Conv2D(16, 3, padding="same", activation="relu")(x_in)
    for _ in range(n_blocks):                                # 블록마다 합성곱 2개
        f = keras.layers.Conv2D(16, 3, padding="same", activation="relu")(h)
        f = keras.layers.Conv2D(16, 3, padding="same")(f)
        h = keras.layers.Activation("relu")(keras.layers.Add()([h, f]) if residual else f)   # 출력 = F(x) + x
    out = keras.layers.Dense(10, activation="softmax")(keras.layers.GlobalAveragePooling2D()(h))
    m = keras.Model(x_in, out); m.compile(optimizer=keras.optimizers.Adam(1e-3), loss="sparse_categorical_crossentropy", metrics=["accuracy"])
    return m

R = {}
for blocks in [9, 24]:                                     # 1 + 2×블록 + 1 = 20층, 50층
    for name, res in [("일반", False), ("잔차", True)]:
        key = f"{name} {2 * blocks + 2}층"; m = deep_cnn(res, blocks)
        R[key] = m.fit(I[tr], t[tr], validation_data=(I[va], t[va]), epochs=40, batch_size=32, verbose=0).history
        print(f"{key}: 매개변수 {m.count_params():,} | 10에포크 학습 {R[key]['accuracy'][9]:.3f} | 40에포크 학습 {R[key]['accuracy'][-1]:.3f} · 검증 {R[key]['val_accuracy'][-1]:.3f}")''',
 [("출력 = F(x) + x", "keras.layers.Add()([h, f])", "블록이 '고칠 양' F(x)만 배우고 입력은 지름길로 그대로 더함"),
  ("∂출력/∂x = ∂F/∂x + 1", "if residual else f", "+1 덕에 기울기가 앞 층까지 사라지지 않음(4주 소실 해결)"),
  ("전체 평균 풀링", "GlobalAveragePooling2D()", "지도마다 평균 하나 — 7주 C5 같은 큰 완전연결 층을 없앰")]),

("source", "남의 경험 만들기 — 옛 카메라 사진 800장으로 배운 눈", '''pool = np.concatenate([tr, va])                            # 시험용 997장은 건드리지 않음
def eye():
    keras.utils.set_random_seed(0)
    return keras.Sequential([keras.Input(shape=(8, 8, 1)), keras.layers.Conv2D(16, 3, padding="same", activation="relu"), keras.layers.MaxPooling2D(2),
                             keras.layers.Conv2D(32, 3, padding="same", activation="relu"), keras.layers.MaxPooling2D(2), keras.layers.Flatten()], name="eye")
base = eye()
m_src = keras.Sequential([base, keras.layers.Dense(10, activation="softmax")])
m_src.compile(optimizer="adam", loss="sparse_categorical_crossentropy", metrics=["accuracy"])
m_src.fit(I[pool], t[pool], epochs=40, batch_size=32, verbose=0)

def new_camera(x, seed=1):                                 # 새 카메라: 대비가 흐리고(0.3~0.9) 잡음이 섞임
    r = np.random.default_rng(seed)
    return np.clip(0.3 + 0.6 * x + r.normal(0, 0.15, x.shape), 0, 1).astype("float32")
Xn = new_camera(I)
print(f"옛 카메라 시험 정확도 {m_src.evaluate(I[te], t[te], verbose=0)[1]:.3f}")
print(f"새 카메라 사진에 그대로 쓰면 {m_src.evaluate(Xn[te], t[te], verbose=0)[1]:.3f}")
print("옛 카메라 밝기 평균", round(float(I.mean()), 3), "| 새 카메라", round(float(Xn.mean()), 3))''',
 [("원래 일 = 옛 카메라 800장", "m_src.fit(I[pool], t[pool]", "정답이 넉넉한 일로 '보는 눈'(합성곱 층)을 먼저 배움"),
  ("새 카메라 x′ = 0.3 + 0.6x + 잡음", "0.3 + 0.6 * x + r.normal(0, 0.15", "같은 숫자, 다른 찍힘 — 현장 장비가 바뀐 상황")]),

("transfer", "전이학습 — 새 카메라 사진 정답 20·50·150장", '''def target_model(mode, n, X, labels, pick, test, n_cls, seed=0):
    keras.utils.set_random_seed(seed)
    body = eye()
    if mode != "처음부터":
        body.set_weights(src_body.get_weights())               # 배운 눈을 복사
        body.trainable = (mode == "미세 조정")                  # 고정이면 눈은 그대로, 판정 층만 학습
    m = keras.Sequential([body, keras.layers.Dense(n_cls, activation="softmax")])
    m.compile(optimizer=keras.optimizers.Adam(1e-3), loss="sparse_categorical_crossentropy", metrics=["accuracy"])
    sub = np.random.default_rng(seed).permutation(pick)[:n]
    m.fit(X[sub], labels[sub], epochs=100, batch_size=16, verbose=0)
    return float(m.evaluate(X[test], labels[test], verbose=0)[1])

src_body = base; TL = {}
for n in [20, 50, 150]:
    for mode in ["처음부터", "눈 고정", "미세 조정"]:
        TL[(mode, n)] = float(np.mean([target_model(mode, n, Xn, t, pool, te, 10, s) for s in range(3)]))   # 뽑기 세 번 평균
    print(f"새 카메라 정답 {n:3d}장 | 처음부터 {TL[('처음부터', n)]:.3f} | 눈 고정 {TL[('눈 고정', n)]:.3f} | 미세 조정 {TL[('미세 조정', n)]:.3f}")''',
 [("눈 복사", "body.set_weights(src_body.get_weights())", "옛 카메라로 배운 합성곱 가중치를 그대로 가져옴"),
  ("고정(특징 추출)", 'body.trainable = (mode == "미세 조정")', "눈은 얼리고 판정 층만 — 데이터가 아주 적을 때"),
  ("뽑기 세 번 평균", "for s in range(3)", "적은 정답은 어떤 사진을 뽑느냐에 따라 흔들림")]),

("negative", "빌린 눈이 방해될 때 — 숫자 0~4로 배워 5~9에", '''src4, tgt4, te4 = pool[t[pool] < 5], pool[t[pool] >= 5], te[t[te] >= 5]
b4 = eye(); m4 = keras.Sequential([b4, keras.layers.Dense(5, activation="softmax")])
m4.compile(optimizer="adam", loss="sparse_categorical_crossentropy", metrics=["accuracy"]); m4.fit(I[src4], t[src4], epochs=40, batch_size=32, verbose=0)
src_body = b4; NEG = {}
for n in [10, 30]:
    for mode in ["처음부터", "눈 고정", "미세 조정"]:
        NEG[(mode, n)] = float(np.mean([target_model(mode, n, I, t - 5, tgt4, te4, 5, s) for s in range(3)]))
    print(f"0~4로 배운 눈 → 5~9, 정답 {n}장 | 처음부터 {NEG[('처음부터', n)]:.3f} | 눈 고정 {NEG[('눈 고정', n)]:.3f} | 미세 조정 {NEG[('미세 조정', n)]:.3f}")''',
 [("원래 일 0~4 → 새 일 5~9", "t[pool] < 5", "원래 일이 좁으면 배운 눈도 좁음 — 부정적 전이")]),
]
