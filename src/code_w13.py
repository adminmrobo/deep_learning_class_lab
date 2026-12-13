# -*- coding: utf-8 -*-
TITLE = "13주 — 필요한 곳에 주의를 기울인다: 트랜스포머 구조와 조립"
NB_NAME = "w13_transformer"
"""13주 노트북 셀 (키, 제목, 코드, [(식, 코드 조각, 뜻)])."""

CELLS = [
("qkv", "셀프 어텐션 손계산 — 물고기 세 마리가 서로를 본다", '''import math, time
import numpy as np
import torch
import torch.nn as nn
torch.manual_seed(0); np.set_printoptions(precision=3, suppress=True)

X = np.array([[1.0, 0.0], [0.0, 1.0], [1.0, 1.0]])       # 단어 세 개(예: 도미 · 큼 · 무거움)의 2차원 벡터
Wq = np.array([[1.0, 0.0], [0.0, 2.0]]); Wk = np.array([[2.0, 0.0], [0.0, 1.0]]); Wv = np.array([[1.0, 1.0], [0.0, 1.0]])
Q, K, V = X @ Wq, X @ Wk, X @ Wv                           # 질문 · 열쇠 · 내용
S = Q @ K.T / math.sqrt(2)                                 # 점수 = Q·Kᵀ / √d
A = np.exp(S) / np.exp(S).sum(1, keepdims=True)            # 줄마다 소프트맥스 → 비율
Z = A @ V                                                  # 출력 = 비율 × 내용
print("Q =\\n", Q, "\\nK =\\n", K, "\\nV =\\n", V)
print("점수 S = QKᵀ/√2 =\\n", S)
print("비율 A =\\n", A, "\\n줄 합", A.sum(1))
print("출력 Z = AV =\\n", Z)''',
 [("Q = XW_Q, K = XW_K, V = XW_V", "Q, K, V = X @ Wq, X @ Wk, X @ Wv", "같은 입력에서 질문·열쇠·내용 세 가지를 만듦"),
  ("S = QKᵀ / √d_k", "S = Q @ K.T / math.sqrt(2)", "모든 단어 쌍의 맞음 점수 — 12주 내적 점수를 한꺼번에"),
  ("A = softmax(S)", "A = np.exp(S) / np.exp(S).sum(1, keepdims=True)", "줄마다 합이 1인 비율"),
  ("Z = AV", "Z = A @ V", "비율대로 내용을 섞은 새 표현")]),

("order", "순서를 모른다 — 위치 정보가 없으면", '''perm = [2, 0, 1]
def self_attn(X):
    Q, K, V = X @ Wq, X @ Wk, X @ Wv; S = Q @ K.T / math.sqrt(2)
    A = np.exp(S) / np.exp(S).sum(1, keepdims=True); return A @ V
Z1, Z2 = self_attn(X), self_attn(X[perm])
print("단어 순서를 [3, 1, 2]번째로 섞으면 출력도 같은 순서로 섞일 뿐:", np.allclose(Z1[perm], Z2))

def pos_enc(n, d):                                         # 사인·코사인 위치 표시
    pe = np.zeros((n, d)); pos = np.arange(n)[:, None]; i = np.arange(0, d, 2)
    pe[:, 0::2] = np.sin(pos / 10000 ** (i / d)); pe[:, 1::2] = np.cos(pos / 10000 ** (i / d)); return pe
PE = pos_enc(3, 2)
Z3, Z4 = self_attn(X + PE), self_attn(X[perm] + PE)
print("위치 표시를 더하면 섞인 문장은 다른 출력:", not np.allclose(Z3[perm], Z4))
print("위치 표시(3자리 × 2차원):\\n", PE)''',
 [("섞으면 출력도 똑같이 섞일 뿐", "np.allclose(Z1[perm], Z2)", "셀프 어텐션 혼자서는 '어느 자리'를 모름 — 305와 503이 같은 재료"),
  ("PE(p, 2i) = sin(p / 10000^{2i/d})", "pe[:, 0::2] = np.sin", "자리마다 다른 무늬를 더해 순서를 알려 줌"),
  ("입력 = 임베딩 + 위치", "X + PE", "더해서 넣음")]),

("multihead", "멀티헤드 — 여러 개의 주의를 나란히", '''d, h = 64, 4
mha = nn.MultiheadAttention(d, h, batch_first=True)
n_formula = 4 * d * d + 4 * d                              # W_Q, W_K, W_V, W_O 각 d×d + 편향
print(f"d = {d}, 머리 {h}개(머리마다 {d // h}차원) | 매개변수 공식 {n_formula:,} | 파이토치 {sum(p.numel() for p in mha.parameters()):,}")
x = torch.randn(1, 5, d); out, attw = mha(x, x, x, average_attn_weights=False)
print("입력 모양", tuple(x.shape), "→ 출력", tuple(out.shape), "| 머리별 비율 지도", tuple(attw.shape))''',
 [("head_i = Attention(QW_Q^i, KW_K^i, VW_V^i)", "nn.MultiheadAttention(d, h", "64차원을 16차원씩 4개로 나눠 따로 주의"),
  ("MultiHead = Concat(head₁…head_h)W_O", "4 * d * d + 4 * d", "머리 결과를 이어 붙여 한 번 더 섞음 — 매개변수 4d² + 4d")]),

("layer", "인코더 층 조립 — 주의 → 더하기·정규화 → 앞먹임 → 더하기·정규화", '''class EncoderLayer(nn.Module):
    def __init__(self, d=64, h=4, ff=128):
        super().__init__()
        self.attn = nn.MultiheadAttention(d, h, batch_first=True); self.n1 = nn.LayerNorm(d)
        self.ff = nn.Sequential(nn.Linear(d, ff), nn.ReLU(), nn.Linear(ff, d)); self.n2 = nn.LayerNorm(d)
    def forward(self, x, pad=None):
        a, _ = self.attn(x, x, x, key_padding_mask=pad)
        x = self.n1(x + a)                                 # 지름길 + 정규화 (9주 잔차, 5주 정규화)
        return self.n2(x + self.ff(x))                     # 자리마다 같은 작은 MLP

mine = EncoderLayer(); ref = nn.TransformerEncoderLayer(64, 4, 128, dropout=0.0, batch_first=True)
cnt = lambda m: sum(p.numel() for p in m.parameters())
print(f"직접 조립한 인코더 층 {cnt(mine):,}개 | 파이토치 TransformerEncoderLayer {cnt(ref):,}개")
print(f"  주의 {cnt(mine.attn):,} + 앞먹임 {cnt(mine.ff):,} + 정규화 {cnt(mine.n1) + cnt(mine.n2):,}")''',
 [("x ← LayerNorm(x + MultiHead(x))", "x = self.n1(x + a)", "주의 결과를 지름길로 더하고 정규화"),
  ("x ← LayerNorm(x + FFN(x))", "self.n2(x + self.ff(x))", "자리마다 같은 2층 MLP — 64 → 128 → 64"),
  ("매개변수 = 주의 + 앞먹임 + 정규화", "cnt(mine.attn)", "16,640 + 16,576 + 256")]),

("data", "12주와 같은 숫자 읽기 문제", '''D = "영일이삼사오육칠팔구"
def read4(n):
    out = ""
    for v, u in [(1000, "천"), (100, "백"), (10, "십"), (1, "")]:
        dd, n = divmod(n, v)
        if dd: out += ("" if (dd == 1 and u) else D[dd]) + u
    return out
def read(n):
    if n == 0: return "영"
    hi, lo = divmod(n, 10000)
    return (("" if hi == 1 else read4(hi)) + "만" if hi else "") + read4(lo)
rng = np.random.default_rng(0)
nums = np.unique(np.concatenate([rng.integers(0, 10 ** k, 4000) for k in range(1, 7)])); rng.shuffle(nums)
TGT = ["<pad>", "<s>", "</s>"] + sorted(set("".join(read(int(n)) for n in nums))); tgt_i = {c: i for i, c in enumerate(TGT)}
LS, LT = 6, max(len(read(int(n))) for n in nums) + 2
enc_src = lambda n: [int(c) + 1 for c in str(n)] + [0] * (LS - len(str(n)))
def enc_tgt(n): t = [1] + [tgt_i[c] for c in read(n)] + [2]; return t + [0] * (LT - len(t))
S = torch.tensor([enc_src(int(n)) for n in nums]); T = torch.tensor([enc_tgt(int(n)) for n in nums]); ntr = int(len(nums) * 0.8)
print(f"쌍 {len(nums)}개 | 학습 {ntr} · 시험 {len(nums) - ntr} (12주와 같은 데이터·같은 나누기)")''',
 [("12주와 같은 데이터", "rng = np.random.default_rng(0)", "같은 시드 — 12주 GRU + 어텐션과 바로 비교")]),

("transformer", "작은 트랜스포머 — 순서대로 읽지 않고 한꺼번에", '''class TinyTransformer(nn.Module):
    def __init__(self, use_pos=True, d=64, h=4, ff=128, L=2):
        super().__init__(); self.use_pos = use_pos
        self.se = nn.Embedding(11, d, padding_idx=0); self.te = nn.Embedding(len(TGT), d, padding_idx=0)
        self.register_buffer("pe", torch.tensor(pos_enc(LT, d), dtype=torch.float32))
        self.tf = nn.Transformer(d, h, L, L, ff, dropout=0.0, batch_first=True); self.out = nn.Linear(d, len(TGT))
    def forward(self, src, tgt):
        s, t = self.se(src), self.te(tgt)
        if self.use_pos: s, t = s + self.pe[:src.shape[1]], t + self.pe[:tgt.shape[1]]
        causal = nn.Transformer.generate_square_subsequent_mask(tgt.shape[1])   # 디코더는 앞 글자만 보게
        return self.out(self.tf(s, t, tgt_mask=causal, src_key_padding_mask=(src == 0), tgt_key_padding_mask=(tgt == 0), memory_key_padding_mask=(src == 0)))

def greedy(m, src):
    with torch.no_grad():
        y = torch.full((len(src), 1), 1)
        for _ in range(LT - 1): y = torch.cat([y, m(src, y)[:, -1:].argmax(2)], 1)
    return y

def run(use_pos, epochs=12):
    torch.manual_seed(0); m = TinyTransformer(use_pos); opt = torch.optim.Adam(m.parameters(), 1e-3); t0 = time.time()
    for ep in range(epochs):
        perm = torch.randperm(ntr)
        for i in range(0, ntr, 64):
            b = perm[i:i + 64]; lg = m(S[b], T[b, :-1])
            loss = nn.functional.cross_entropy(lg.reshape(-1, len(TGT)), T[b, 1:].reshape(-1), ignore_index=0)
            opt.zero_grad(); loss.backward(); opt.step()
    secs = time.time() - t0; m.eval(); y = greedy(m, S[ntr:]); res = {}
    for k in range(2, 7):
        sel = [i for i, n in enumerate(nums[ntr:]) if len(str(n)) == k]
        res[k] = float(np.mean([(y[i, 1:(T[ntr + i] != 0).sum()] == T[ntr + i, 1:(T[ntr + i] != 0).sum()]).all().item() for i in sel]))
    return m, res, secs

m_tf, R_tf, sec_tf = run(True)
print(f"트랜스포머(위치 표시 있음) 매개변수 {sum(p.numel() for p in m_tf.parameters()):,} | 학습 {sec_tf:.0f}초")
print("  자릿수별 완전히 맞힌 비율:", {k: round(v, 3) for k, v in R_tf.items()})''',
 [("디코더 가림 mask", "generate_square_subsequent_mask", "말할 때 아직 안 말한 뒤 글자는 보지 못하게"),
  ("인코더-디코더 주의", "nn.Transformer(d, h, L, L, ff", "디코더가 인코더 출력 전체를 Q·K·V로 봄 — 12주 어텐션의 일반형"),
  ("입력 = 임베딩 + 위치 표시", "s, t = s + self.pe[:src.shape[1]]", "순서를 알려 주는 유일한 장치")]),

("nopos", "위치 표시를 빼면 — 305와 503을 구별할까", '''m_np, R_np, sec_np = run(False)
print("위치 표시 없음 — 자릿수별 완전히 맞힌 비율:", {k: round(v, 3) for k, v in R_np.items()})
for n in [305, 503, 2026, 6202]:
    said = lambda m: "".join(TGT[i] for i in greedy(m, torch.tensor([enc_src(n)]))[0, 1:].tolist() if i > 2)
    print(f"  {n}: 정답 {read(n)} | 위치 있음 {said(m_tf)} | 위치 없음 {said(m_np)}")''',
 [("위치 없는 인코더", "run(False)", "입력 숫자의 순서를 모르는 트랜스포머 — 셀프 어텐션의 성질 그대로")]),
]

PANEL_DUMP = """import torch as _t
src = _t.tensor([enc_src(305207)])
with _t.no_grad():
    m_tf.eval(); s = m_tf.se(src) + m_tf.pe[:6]
    _, w = m_tf.tf.encoder.layers[0].self_attn(s, s, s, key_padding_mask=(src == 0), average_attn_weights=False)
_out = {"S": S.tolist() if hasattr(S, "tolist") and len(S) < 10 else None, "qkv": {"Q": Q.tolist(), "K": K.tolist(), "V": V.tolist(), "S": (Q @ K.T / math.sqrt(2)).tolist(), "A": A.tolist(), "Z": Z.tolist()},
        "PE": pos_enc(12, 16).round(3).tolist(), "R_tf": R_tf, "R_np": R_np, "sec": [sec_tf, sec_np],
        "heads": [[[round(float(v), 3) for v in row] for row in w[0, hh]] for hh in range(w.shape[1])]}
_out["S"] = None
_OUT.write_text(_js.dumps(_out, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")"""
