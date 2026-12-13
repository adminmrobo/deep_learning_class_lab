# -*- coding: utf-8 -*-
TITLE = "12주 — 듣고 이해한 뒤 말한다: 파이토치·텍스트·인코더-디코더"
NB_NAME = "w12_pytorch_text_seq2seq"
"""12주 노트북 셀 (키, 제목, 코드, [(식, 코드 조각, 뜻)])."""

CELLS = [
("torch", "파이토치 첫걸음 — 3주와 같은 미분을 다른 도구로", '''import numpy as np
import pandas as pd
import torch
import torch.nn as nn
torch.manual_seed(0)

x = torch.tensor(1.0, requires_grad=True); y = torch.tensor(2.0, requires_grad=True)
f = x ** 3 + 2 * x * y                                     # 3주와 같은 식
f.backward()                                               # 테이프 없이 계산을 따라 자동 기록 → 거꾸로
print(f"f = {f.item():.0f} | ∂f/∂x = {x.grad.item():.0f} | ∂f/∂y = {y.grad.item():.0f}")
a = torch.arange(6.0).reshape(2, 3)
print("텐서 모양", tuple(a.shape), "| 넘파이로", a.numpy().tolist(), "| 행렬 곱 모양", tuple((a @ a.T).shape))''',
 [("∂f/∂x = 3x² + 2y", "f.backward()", "계산할 때 자동으로 기록하고 backward 한 번에 모든 기울기"),
  ("requires_grad=True", "requires_grad=True", "이 텐서에 대한 기울기를 구하겠다는 표시")]),

("module", "nn.Module과 학습 반복문 — 3주의 7종 분류기를 직접 돌리기", '''fish = pd.read_csv("https://raw.githubusercontent.com/adminmrobo/deep_learning_class_lab/main/data/fish_market_full.csv")
F6 = ["weight_g", "length1_cm", "length2_cm", "length3_cm", "height_cm", "width_cm"]; SP = sorted(fish["species"].unique())
X6 = fish[F6].to_numpy(np.float32); t6 = np.array([SP.index(s) for s in fish["species"]])
rng = np.random.default_rng(42); tr, te = [], []
for k in range(7):                                         # 2주와 같은 나누기
    idx = rng.permutation(np.where(t6 == k)[0]); n = round(len(idx) * 0.3); te += list(idx[:n]); tr += list(idx[n:])
mu, sd = X6[tr].mean(0), X6[tr].std(0); Xt = torch.tensor((X6 - mu) / sd); tt = torch.tensor(t6)

class FishNet(nn.Module):                                  # 층을 정의하고(__init__), 흐름을 적는다(forward)
    def __init__(self):
        super().__init__(); self.h = nn.Linear(6, 16); self.o = nn.Linear(16, 7)
    def forward(self, x):
        return self.o(torch.sigmoid(self.h(x)))            # 소프트맥스는 손실 함수 안에서

torch.manual_seed(0); net = FishNet()
opt = torch.optim.SGD(net.parameters(), lr=0.1, momentum=0.9); loss_fn = nn.CrossEntropyLoss()
for epoch in range(3000):                                  # Keras의 fit이 하던 일을 손으로
    opt.zero_grad()                                        # ① 지난 기울기 지우기
    loss = loss_fn(net(Xt[tr]), tt[tr])                    # ② 순전파 + 손실
    loss.backward()                                        # ③ 역전파
    opt.step()                                             # ④ 고치기
acc = lambda i: float((net(Xt[i]).argmax(1) == tt[i]).float().mean())
print(f"매개변수 {sum(p.numel() for p in net.parameters())}개 | 손실 {loss.item():.4f} | 학습 {acc(tr):.3f} · 시험 {acc(te):.3f}")''',
 [("① 기울기 지우기", "opt.zero_grad()", "파이토치는 기울기를 더해 쌓으므로 걸음마다 지움"),
  ("② L = 교차 엔트로피(softmax(z), t)", "loss_fn(net(Xt[tr]), tt[tr])", "CrossEntropyLoss가 소프트맥스까지 포함"),
  ("③ ∂L/∂w", "loss.backward()", "자동 미분"),
  ("④ w ← w − η·v (모멘텀)", "opt.step()", "최적화기가 고침")]),

("text", "글자를 숫자로 — 고객 문의 분류 데이터", '''import random
random.seed(0)
SLOT = {"배송": (["주문한 {}가 아직 안 왔어요", "{} 배송이 언제 되나요", "{} 택배 조회가 안 돼요", "{}가 다른 주소로 갔어요", "{} 도착 예정일 알려 주세요"]),
        "환불": (["{} 환불해 주세요", "{} 반품하고 싶어요", "{} 결제 취소 부탁드려요", "{} 돈 돌려받을 수 있나요", "{} 환불이 아직 안 들어왔어요"]),
        "품질": (["{}에서 냄새가 나요", "{}가 상해서 왔어요", "{} 포장이 터졌어요", "{}가 너무 작아요", "{} 상태가 이상해요"])}
ITEMS = ["고등어", "갈치", "오징어", "새우", "전복", "광어", "연어", "꽃게", "멸치", "굴"]
TAIL = ["", " 확인 부탁드려요", " 빨리 답 주세요", "!", " ㅠㅠ", " 어떻게 하죠"]
data = [(random.choice(SLOT[c]).format(random.choice(ITEMS)) + random.choice(TAIL), c) for c in SLOT for _ in range(300)]
random.shuffle(data)
chars = sorted({ch for s, _ in data for ch in s}); stoi = {c: i + 1 for i, c in enumerate(chars)}   # 0은 빈 자리 채움(패딩)
CL = list(SLOT); L = max(len(s) for s, _ in data)
def encode(s): ids = [stoi[c] for c in s]; return ids + [0] * (L - len(ids))
Xs = torch.tensor([encode(s) for s, _ in data]); ys = torch.tensor([CL.index(c) for _, c in data])
ntr = 600; print(f"문의 {len(data)}개(직접 만든 예문) | 글자 종류 {len(chars)}개 | 가장 긴 문장 {L}자 | 학습 {ntr} · 시험 {len(data) - ntr}")
print("예:", data[0][0], "→", data[0][1], "| 숫자로:", encode(data[0][0])[:12], "…")''',
 [("글자 → 번호(사전)", "stoi = {c: i + 1", "글자마다 번호를 붙임 — 0은 길이를 맞추는 빈 자리"),
  ("길이 맞추기(패딩)", "[0] * (L - len(ids))", "짧은 문장 뒤를 0으로 채워 한 묶음으로")]),

("textmodel", "글자 주머니 대 임베딩 + GRU — 순서를 볼 필요가 있나", '''def bag(X):                                                 # 순서를 버리고 글자 개수만 센다
    B = torch.zeros(len(X), len(chars) + 1)
    for i, row in enumerate(X): B[i].index_add_(0, row, torch.ones(len(row)))
    B[:, 0] = 0; return B

class TextGRU(nn.Module):
    def __init__(self, V, d=16, hdim=32, C=3):
        super().__init__(); self.emb = nn.Embedding(V, d, padding_idx=0); self.gru = nn.GRU(d, hdim, batch_first=True); self.out = nn.Linear(hdim, C)
    def forward(self, x):
        e = self.emb(x)                                    # 글자 번호 → 16차원 벡터
        _, h = self.gru(e)                                 # 끝까지 읽은 마지막 기억
        return self.out(h[-1])

def train(model, X, y, epochs=30, lr=1e-2):
    opt = torch.optim.Adam(model.parameters(), lr=lr)
    for _ in range(epochs):
        for i in range(0, ntr, 32):
            opt.zero_grad(); loss = nn.functional.cross_entropy(model(X[i:i + 32]), y[i:i + 32]); loss.backward(); opt.step()
    with torch.no_grad(): return float((model(X[ntr:]).argmax(1) == y[ntr:]).float().mean())

torch.manual_seed(0); acc_bag = train(nn.Linear(len(chars) + 1, 3), bag(Xs), ys)
torch.manual_seed(0); gru_text = TextGRU(len(chars) + 1); acc_gru = train(gru_text, Xs, ys)
print(f"글자 주머니 + 일차식 시험 정확도 {acc_bag:.3f} | 임베딩 + GRU {acc_gru:.3f} (기준선: 가장 흔한 분류 {np.bincount(ys[ntr:].numpy()).max() / (len(data) - ntr):.3f})")''',
 [("임베딩: 번호 i → 벡터 e_i ∈ ℝ¹⁶", "nn.Embedding(V, d, padding_idx=0)", "글자마다 학습하는 16개 숫자 — 비슷하게 쓰이는 글자는 비슷한 벡터"),
  ("h_T = GRU(e_1 … e_T)", "_, h = self.gru(e)", "글자를 순서대로 읽은 마지막 기억으로 분류"),
  ("글자 주머니", "B[i].index_add_", "순서를 버리고 개수만 — 기준선")]),

("num", "다른 길이로 말하기 — 숫자를 한국어로 읽기 데이터", '''D = "영일이삼사오육칠팔구"
def read4(n):
    out = ""
    for v, u in [(1000, "천"), (100, "백"), (10, "십"), (1, "")]:
        d, n = divmod(n, v)
        if d: out += ("" if (d == 1 and u) else D[d]) + u
    return out
def read(n):                                               # 0 ~ 999,999
    if n == 0: return "영"
    hi, lo = divmod(n, 10000)
    return (("" if hi == 1 else read4(hi)) + "만" if hi else "") + read4(lo)
for n in [7, 15, 300, 2026, 10000, 110503, 999999]: print(f"{n:>7d} → {read(n)}")
rng = np.random.default_rng(0)
nums = np.unique(np.concatenate([rng.integers(0, 10 ** k, 4000) for k in range(1, 7)]))      # 1~6자리 고루
rng.shuffle(nums)
SRC = list("0123456789"); TGT = ["<pad>", "<s>", "</s>"] + sorted(set("".join(read(int(n)) for n in nums)))
tgt_i = {c: i for i, c in enumerate(TGT)}
LS, LT = 6, max(len(read(int(n))) for n in nums) + 2
def enc_src(n): s = str(n); return [int(c) + 1 for c in s] + [0] * (LS - len(s))           # 0 = 패딩, 숫자는 1~10
def enc_tgt(n): t = [1] + [tgt_i[c] for c in read(n)] + [2]; return t + [0] * (LT - len(t))
S = torch.tensor([enc_src(int(n)) for n in nums]); T = torch.tensor([enc_tgt(int(n)) for n in nums])
ntr2 = int(len(nums) * 0.8)
print(f"쌍 {len(nums)}개 | 학습 {ntr2} · 시험 {len(nums) - ntr2} | 입력 길이 최대 {LS} · 출력 길이 최대 {LT} | 출력 글자 {len(TGT)}종")''',
 [("입력 길이 ≠ 출력 길이", "LS, LT = 6", "'2026'(4자) → '이천이십육'(5자) — 길이가 다른 번역"),
  ("&lt;s&gt; … &lt;/s&gt;", "t = [1] + [tgt_i[c] for c in read(n)] + [2]", "말하기 시작·끝 표시")]),

("seq2seq", "인코더-디코더 — 듣고 한 줄 요약에 담아 말하기", '''class Seq2Seq(nn.Module):
    def __init__(self, attn=False, d=32, h=64):
        super().__init__(); self.attn = attn
        self.se = nn.Embedding(11, d, padding_idx=0); self.te = nn.Embedding(len(TGT), d, padding_idx=0)
        self.enc = nn.GRU(d, h, batch_first=True); self.dec = nn.GRU(d + (h if attn else 0), h, batch_first=True)
        self.out = nn.Linear(h * (2 if attn else 1), len(TGT))
    def forward(self, src, tgt_in):
        H, hT = self.enc(self.se(src))                     # H: 입력 자리마다 기억, hT: 마지막 기억(요약)
        mask = (src == 0)
        s, logits, A = hT, [], []
        for t in range(tgt_in.shape[1]):                   # 한 글자씩 말하기
            e = self.te(tgt_in[:, t:t + 1])
            if self.attn:
                score = (H @ s[-1].unsqueeze(2)).squeeze(2).masked_fill(mask, -1e9)   # 점수 = 입력 자리 기억 · 지금 디코더 기억
                a = torch.softmax(score, 1); A.append(a)                               # 어디를 볼지 비율
                ctx = (a.unsqueeze(2) * H).sum(1, keepdim=True)                        # 문맥 = Σ 비율 × 기억
                o, s = self.dec(torch.cat([e, ctx], 2), s); logits.append(self.out(torch.cat([o, ctx], 2)))
            else:
                o, s = self.dec(e, s); logits.append(self.out(o))                      # 요약 hT 하나에만 기대어 말함
        return torch.cat(logits, 1), (torch.stack(A, 1) if A else None)

def greedy(model, src):
    with torch.no_grad():
        y = torch.full((len(src), 1), 1);
        for _ in range(LT - 1):
            lg, A = model(src, y); y = torch.cat([y, lg[:, -1:].argmax(2)], 1)
    return y, A

def fit_s2s(attn, epochs=12):
    torch.manual_seed(0); m = Seq2Seq(attn); opt = torch.optim.Adam(m.parameters(), 3e-3)
    for ep in range(epochs):
        perm = torch.randperm(ntr2)
        for i in range(0, ntr2, 64):
            b = perm[i:i + 64]; lg, _ = m(S[b], T[b, :-1])                             # 정답 앞 글자를 넣고 다음 글자 맞히기
            loss = nn.functional.cross_entropy(lg.reshape(-1, len(TGT)), T[b, 1:].reshape(-1), ignore_index=0)
            opt.zero_grad(); loss.backward(); opt.step()
    return m

def exact_by_len(m):
    y, _ = greedy(m, S[ntr2:]); res = {}
    for k in range(1, 7):
        sel = [i for i, n in enumerate(nums[ntr2:]) if len(str(n)) == k]
        ok = [(y[i, 1:1 + (T[ntr2 + i] != 0).sum() - 1] == T[ntr2 + i, 1:(T[ntr2 + i] != 0).sum()]).all().item() for i in sel]
        res[k] = float(np.mean(ok))
    return res

m_plain = fit_s2s(False); R_plain = exact_by_len(m_plain)
print("어텐션 없음 — 자릿수별 완전히 맞힌 비율:", {k: round(v, 3) for k, v in R_plain.items()})''',
 [("요약 c = h_T", "H, hT = self.enc(self.se(src))", "인코더가 입력을 끝까지 듣고 남긴 마지막 기억 하나"),
  ("점수 e_{t,j} = h_j · s_t", "score = (H @ s[-1].unsqueeze(2))", "(어텐션) 입력 자리 j의 기억과 지금 말하는 기억이 얼마나 맞나"),
  ("α_{t,j} = softmax_j(e_{t,j})", "a = torch.softmax(score, 1)", "(어텐션) 어디를 얼마나 볼지 — 합이 1"),
  ("문맥 c_t = Σ_j α_{t,j} h_j", "ctx = (a.unsqueeze(2) * H).sum(1, keepdim=True)", "(어텐션) 말할 때마다 새로 만드는 요약"),
  ("s_t = GRU(y_{t−1}, s_{t−1}), &nbsp; s_0 = c", "o, s = self.dec(e, s)", "디코더는 그 요약에서 출발해 한 글자씩 말함"),
  ("교사 강요", "m(S[b], T[b, :-1])", "학습 때는 정답 앞 글자를 넣어 다음 글자를 맞힘")]),

("attention", "어텐션 — 말할 때마다 입력의 어디를 볼지 고른다", '''m_attn = fit_s2s(True); R_attn = exact_by_len(m_attn)
print("어텐션 있음 — 자릿수별 완전히 맞힌 비율:", {k: round(v, 3) for k, v in R_attn.items()})
n_ex = 305207; src = torch.tensor([enc_src(n_ex)]); y, A = greedy(m_attn, src)
said = "".join(TGT[i] for i in y[0, 1:].tolist() if i > 2)
print(f"{n_ex} → {said} (정답 {read(n_ex)})")
for step, ch in enumerate(said):
    w = A[0, step, :len(str(n_ex))].numpy()
    print(f"  '{ch}' 말할 때 본 곳: " + " ".join(f"{d}:{v:.2f}" for d, v in zip(str(n_ex), w)))''',
 [("어텐션을 켠 같은 학습", "m_attn = fit_s2s(True)", "구조만 다르고 데이터·학습은 같음"),
  ("α_{t,j} 읽기", "w = A[0, step, :len(str(n_ex))]", "글자를 말할 때 각 입력 숫자에 준 비율")]),
]

PANEL_DUMP = """_out = {"plain": R_plain, "attn": R_attn, "acc_bag": acc_bag, "acc_gru": acc_gru, "n_ex": n_ex, "said": said,
        "A": [[round(float(v), 3) for v in A[0, s, :len(str(n_ex))]] for s in range(len(said))],
        "examples": [[int(n), read(int(n)), "".join(TGT[i] for i in greedy(m_plain, torch.tensor([enc_src(int(n))]))[0][0, 1:].tolist() if i > 2),
                      "".join(TGT[i] for i in greedy(m_attn, torch.tensor([enc_src(int(n))]))[0][0, 1:].tolist() if i > 2)] for n in nums[ntr2:ntr2 + 400] if len(str(n)) >= 5][:8]}
_OUT.write_text(_js.dumps(_out, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")"""
