# -*- coding: utf-8 -*-
TITLE = "8주 — 중간 보스: 첫 출근 시험 (시아판 하루 대 모아판 하루)"
NB_NAME = "w08_midterm_exam"
"""8주 시험 노트북 셀 (키, 제목, 코드, [(식, 코드 조각, 뜻)]). 함정 버전도 실제로 돌린 숫자를 씁니다."""

CELLS = [
("setup", "시험 준비 — 물고기와 손글씨", '''import os
os.environ["TF_CPP_MIN_LOG_LEVEL"] = "3"
import numpy as np
import pandas as pd
import keras
from sklearn.datasets import load_digits

fish = pd.read_csv("https://raw.githubusercontent.com/adminmrobo/deep_learning_class_lab/main/data/fish_market_full.csv")
F6 = ["weight_g", "length1_cm", "length2_cm", "length3_cm", "height_cm", "width_cm"]
SP = sorted(fish["species"].unique())
Xf = fish[F6].to_numpy().astype("float32"); tf_ = np.array([SP.index(s) for s in fish["species"]])
rng = np.random.default_rng(42); ftr, fte = [], []
for k in range(7):                                         # 2주와 같은 나누기: 종마다 30%를 시험용으로
    idx = rng.permutation(np.where(tf_ == k)[0]); n = round(len(idx) * 0.3)
    fte += list(idx[:n]); ftr += list(idx[n:])
ftr, fte = np.array(ftr), np.array(fte)
digits = load_digits(); I = (digits.images / 16.0).astype("float32"); td = digits.target
d = np.random.default_rng(0).permutation(len(td)); tr, va, te = d[:300], d[300:800], d[800:]   # 5~7주와 같은 나누기
base = float(np.mean(tf_[fte] == np.bincount(tf_[ftr]).argmax()))     # 학습용에서 가장 흔한 종만 답하기
print("물고기 학습·시험", len(ftr), len(fte), "| 기준선(가장 흔한 종만 답하기)", round(base, 3))
print("손글씨 학습·검증·시험", len(tr), len(va), len(te))''',
 [("종마다 30%를 시험용으로", "n = round(len(idx) * 0.3)", "2주와 같은 학습·시험 — 지난 숫자와 비교 가능")]),

("a_sia", "의뢰 A (X1 물고기 7종) — 시아판 하루", '''def fish_mlp(X):
    keras.utils.set_random_seed(0)
    m = keras.Sequential([keras.Input(shape=(6,)), keras.layers.Dense(16, activation="sigmoid"), keras.layers.Dense(7, activation="softmax")])
    m.compile(optimizer=keras.optimizers.SGD(0.1, momentum=0.9), loss="sparse_categorical_crossentropy", metrics=["accuracy"])
    h = m.fit(X[ftr], tf_[ftr], epochs=500, batch_size=112, verbose=0).history
    return m, h

m_a_sia, h = fish_mlp(Xf); H_a_sia = h                     # 시아판: 무게(g)·길이(cm)를 그대로 넣음
print("손실 1·50·200·500에포크:", [round(h["loss"][i], 3) for i in (0, 49, 199, 499)])
print(f"학습용 정확도 {h['accuracy'][-1]:.3f} | 시험용 정확도 {m_a_sia.evaluate(Xf[fte], tf_[fte], verbose=0)[1]:.3f}")''',
 [("x 그대로 (무게 0~1,650 g)", "fish_mlp(Xf)", "함정: 특징 눈금이 수백 배 다름 → 시그모이드가 포화(4주)")]),

("a_moa", "의뢰 A — 모아판 하루", '''mu, sd = Xf[ftr].mean(axis=0), Xf[ftr].std(axis=0)
m_a_moa, h = fish_mlp((Xf - mu) / sd); H_a_moa = h        # 모아판: 학습용 평균·표준편차로 표준화
print("손실 1·50·200·500에포크:", [round(h["loss"][i], 3) for i in (0, 49, 199, 499)])
print(f"학습용 정확도 {h['accuracy'][-1]:.3f} | 시험용 정확도 {m_a_moa.evaluate((Xf[fte] - mu) / sd, tf_[fte], verbose=0)[1]:.3f}")''',
 [("x̃ = (x − μ학습용) / σ학습용", "(Xf - mu) / sd", "학습용 기준으로 표준화(3주 배포 규칙과 같음)")]),

("b_moa", "의뢰 B (X2 수표 숫자) — 모아판 하루", '''def digit_mlp(reg=None, drop=0.0):
    keras.utils.set_random_seed(0)
    L = [keras.Input(shape=(8, 8)), keras.layers.Flatten()]
    for _ in range(2):
        L += [keras.layers.Dense(256, activation="relu", kernel_regularizer=reg)] + ([keras.layers.Dropout(drop)] if drop else [])
    m = keras.Sequential(L + [keras.layers.Dense(10, activation="softmax")])
    m.compile(optimizer="adam", loss="sparse_categorical_crossentropy", metrics=["accuracy"])
    return m

m_b_moa = digit_mlp()
h = m_b_moa.fit(I[tr], td[tr], validation_data=(I[va], td[va]), epochs=300, batch_size=32, verbose=0).history   # 모아판: 300에포크 끝까지
H_b_moa = h; best = int(np.argmin(h["val_loss"]))
print(f"검증 손실 최저 {best + 1}에포크 {h['val_loss'][best]:.3f} → 300에포크 {h['val_loss'][-1]:.3f}")
print(f"학습용 정확도 {h['accuracy'][-1]:.3f} | 시험용 정확도 {m_b_moa.evaluate(I[te], td[te], verbose=0)[1]:.3f} | 시험용 손실 {m_b_moa.evaluate(I[te], td[te], verbose=0)[0]:.3f}")''',
 [("L검증이 다시 올라감", "epochs=300", "함정: 조기 종료 없이 끝까지 — 외우기(5주)")]),

("b_sia", "의뢰 B — 시아판 하루", '''m_b_sia = digit_mlp(reg=keras.regularizers.L2(1e-4), drop=0.2)
es = keras.callbacks.EarlyStopping(monitor="val_loss", patience=15, restore_best_weights=True)
h = m_b_sia.fit(I[tr], td[tr], validation_data=(I[va], td[va]), epochs=300, batch_size=32, verbose=0, callbacks=[es]).history; H_b_sia = h
print(f"{len(h['loss'])}에포크에서 멈춤 | 검증 손실 최저 {min(h['val_loss']):.3f}")
print(f"학습용 정확도 {h['accuracy'][-1]:.3f} | 시험용 정확도 {m_b_sia.evaluate(I[te], td[te], verbose=0)[1]:.3f} | 시험용 손실 {m_b_sia.evaluate(I[te], td[te], verbose=0)[0]:.3f}")''',
 [("조기 종료 + L2 + 드롭아웃", 'EarlyStopping(monitor="val_loss"', "검증 손실이 나빠지면 멈추고 가장 좋았던 때로")]),

("c_moa", "의뢰 C (X3 고객 사진) — 모아판 하루", '''def shift(imgs, dx):
    out = np.zeros_like(imgs)
    if dx >= 0: out[:, :, dx:] = imgs[:, :, :8 - dx]
    else: out[:, :, :8 + dx] = imgs[:, :, -dx:]
    return out
def small_cnn():
    keras.utils.set_random_seed(0)
    m = keras.Sequential([keras.Input(shape=(8, 8, 1)), keras.layers.Conv2D(8, 3, padding="same", activation="relu"), keras.layers.MaxPooling2D(2),
                          keras.layers.Conv2D(16, 3, padding="same", activation="relu"), keras.layers.MaxPooling2D(2), keras.layers.Flatten(), keras.layers.Dense(10, activation="softmax")])
    m.compile(optimizer="adam", loss="sparse_categorical_crossentropy", metrics=["accuracy"])
    return m
SH = [-2, -1, 0, 1, 2]
cust = np.concatenate([shift(I[te], dx) for dx in SH]); tcust = np.tile(td[te], 5)   # 고객 사진: 좌우로 0~2픽셀 비껴 찍힘
es = keras.callbacks.EarlyStopping(monitor="val_loss", patience=15, restore_best_weights=True)
m_c_moa = small_cnn(); m_c_moa.fit(I[tr, ..., None], td[tr], validation_data=(I[va, ..., None], td[va]), epochs=300, batch_size=32, verbose=0, callbacks=[es])
print("모아판(증강 없음) 이동별:", [round(float(m_c_moa.evaluate(shift(I[te], dx)[..., None], td[te], verbose=0)[1]), 3) for dx in SH])
print(f"고객 사진 전체(4,985장) 정확도 {m_c_moa.evaluate(cust[..., None], tcust, verbose=0)[1]:.3f}")''',
 [("고객 사진 = 0~2픽셀 비껴 찍힘", "cust = np.concatenate", "실제 사용 조건으로 시험용을 만듦"),
  ("증강 없음", "m_c_moa.fit(I[tr, ..., None]", "함정: 가운데 있는 사진으로만 학습(6주)")]),

("c_sia", "의뢰 C — 시아판 하루", '''Xa = np.concatenate([shift(I[tr], dx) for dx in SH]); ta = np.tile(td[tr], 5)           # 시아판: 좌우 이동 증강
es = keras.callbacks.EarlyStopping(monitor="val_loss", patience=15, restore_best_weights=True)
m_c_sia = small_cnn(); m_c_sia.fit(Xa[..., None], ta, validation_data=(I[va, ..., None], td[va]), epochs=300, batch_size=32, verbose=0, callbacks=[es])
print("시아판(증강) 이동별:", [round(float(m_c_sia.evaluate(shift(I[te], dx)[..., None], td[te], verbose=0)[1]), 3) for dx in SH])
print(f"고객 사진 전체(4,985장) 정확도 {m_c_sia.evaluate(cust[..., None], tcust, verbose=0)[1]:.3f}")''',
 [("x′ = 옮기기(x, dx), t′ = t", "Xa = np.concatenate", "학습용 300장 → 1,500장(6주 증강)")]),
]
