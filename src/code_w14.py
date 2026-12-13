# -*- coding: utf-8 -*-
TITLE = "14주 — 다음 말을 예상하며 대화한다: GPT에서 ChatGPT까지"
NB_NAME = "w14_gpt_chatgpt"
"""14주 노트북 셀 (키, 제목, 코드, [(식, 코드 조각, 뜻)])."""

CELLS = [
("corpus", "상담 기록 말뭉치 — 다음 글자 맞히기의 재료", '''import math, time, random
import numpy as np
import torch
import torch.nn as nn
random.seed(0); torch.manual_seed(0)

ITEMS = ["고등어", "갈치", "오징어", "새우", "전복", "광어", "연어", "꽃게"]
Q = {"배송": ["{} 언제 와요?", "{} 배송이 늦어요", "{} 택배 조회가 안 돼요"],
     "환불": ["{} 환불해 주세요", "{} 반품하고 싶어요", "{} 결제 취소해 주세요"],
     "품질": ["{} 냄새가 나요", "{} 상해서 왔어요", "{} 포장이 터졌어요"]}
A = {"배송": ["{}는 내일 도착합니다.", "{} 배송 번호를 문자로 보냈습니다."],
     "환불": ["{} 환불을 접수했습니다. 사흘 안에 처리됩니다.", "{} 반품 수거를 내일 갑니다."],
     "품질": ["죄송합니다. {} 사진을 보내 주시면 바꿔 드립니다.", "불편을 드려 죄송합니다. {} 새 상품을 보내 드립니다."]}
def dialog():
    c = random.choice(list(Q)); it = random.choice(ITEMS)
    return f"문의: {random.choice(Q[c]).format(it)}\\n답변: {random.choice(A[c]).format(it)}\\n", c, it
text = "".join(dialog()[0] for _ in range(3000))
chars = sorted(set(text)); stoi = {c: i for i, c in enumerate(chars)}; itos = {i: c for c, i in stoi.items()}
data = torch.tensor([stoi[c] for c in text]); n = int(len(data) * 0.9); tr_d, va_d = data[:n], data[n:]
print(f"말뭉치 {len(text):,}자(직접 만든 상담 예문 3,000개) | 글자 종류 {len(chars)}개 | 학습 {n:,}자 · 검증 {len(data) - n:,}자")
print(text[:120])''',
 [("말뭉치 = 글자들의 긴 줄", 'text = "".join(dialog()[0] for _ in range(3000))', "정답 표시 없이 글 자체가 학습 재료"),
  ("글자 → 번호", "stoi = {c: i", "12주와 같은 사전")]),

("bigram", "기준선 — 바로 앞 글자만 보고 다음 글자 맞히기", '''V = len(chars)
cnt = torch.ones(V, V)                                     # 한 번도 안 나온 짝도 1번 본 것으로(라플라스)
for a, b in zip(tr_d[:-1].tolist(), tr_d[1:].tolist()): cnt[a, b] += 1
P = cnt / cnt.sum(1, keepdim=True)                         # P(다음 | 앞 글자)
nll = -torch.log(P[va_d[:-1], va_d[1:]]).mean().item()
print(f"앞 글자 하나로 세는 모델(바이그램) 검증 손실 {nll:.3f} | 무작위로 고르기 log V = {math.log(V):.3f}")''',
 [("P(x_{t+1} | x_t) = 짝 개수 / 앞 글자 개수", "P = cnt / cnt.sum(1, keepdim=True)", "앞 글자 하나만 보는 가장 단순한 언어 모델"),
  ("손실 = −(1/N) Σ log P(정답 글자)", "-torch.log(P[va_d[:-1], va_d[1:]]).mean()", "교차 엔트로피 — 작을수록 다음 글자를 잘 맞힘")]),

("gpt", "작은 GPT — 디코더만 쌓아 다음 글자 맞히기", '''CTX = 64
class TinyGPT(nn.Module):
    def __init__(self, V, d=64, h=4, L=2, ctx=CTX):
        super().__init__()
        self.tok = nn.Embedding(V, d); self.pos = nn.Embedding(ctx, d)             # 학습하는 위치 표시
        layer = nn.TransformerEncoderLayer(d, h, 4 * d, dropout=0.0, batch_first=True, norm_first=True)
        self.blocks = nn.TransformerEncoder(layer, L); self.ln = nn.LayerNorm(d); self.head = nn.Linear(d, V)
        self.register_buffer("mask", nn.Transformer.generate_square_subsequent_mask(ctx))
    def forward(self, x):
        T = x.shape[1]; hdn = self.tok(x) + self.pos(torch.arange(T))
        return self.head(self.ln(self.blocks(hdn, mask=self.mask[:T, :T], is_causal=True)))   # 앞 글자만 보게 가림

def batch(src, B=32):
    ix = torch.randint(len(src) - CTX - 1, (B,))
    return torch.stack([src[i:i + CTX] for i in ix]), torch.stack([src[i + 1:i + CTX + 1] for i in ix])   # 한 글자 밀린 것이 정답

def train_gpt(m, steps, src=tr_d, lr=3e-3, seed=0):
    torch.manual_seed(seed); opt = torch.optim.AdamW(m.parameters(), lr=lr)
    for s in range(steps):
        x, y = batch(src); loss = nn.functional.cross_entropy(m(x).reshape(-1, V), y.reshape(-1))
        opt.zero_grad(); loss.backward(); opt.step()
    return m

@torch.no_grad()
def val_loss(m, reps=20):
    torch.manual_seed(1); return float(np.mean([nn.functional.cross_entropy(m(x).reshape(-1, V), y.reshape(-1)).item() for x, y in [batch(va_d) for _ in range(reps)]]))

torch.manual_seed(0); gpt = TinyGPT(V); t0 = time.time(); train_gpt(gpt, 1500)
print(f"작은 GPT 매개변수 {sum(p.numel() for p in gpt.parameters()):,} | 학습 {time.time() - t0:.0f}초 | 검증 손실 {val_loss(gpt):.3f} (바이그램 {nll:.3f})")''',
 [("P(x_{t+1} | x_1 … x_t)", "self.mask[:T, :T]", "13주 가린 디코더 — 앞 글자 전부를 보고 다음 글자"),
  ("정답 = 한 글자 밀린 같은 글", "src[i + 1:i + CTX + 1]", "정답 표시가 필요 없는 자기 지도 학습"),
  ("손실 = 교차 엔트로피", "nn.functional.cross_entropy(m(x).reshape(-1, V)", "모든 자리에서 다음 글자 맞히기")]),

("sample", "말하기 — 다음 글자를 뽑고 또 뽑기, 온도", '''@torch.no_grad()
def generate(m, prompt, n=40, temp=1.0, seed=0):
    g = torch.Generator().manual_seed(seed); x = torch.tensor([[stoi[c] for c in prompt]])
    for _ in range(n):
        logits = m(x[:, -CTX:])[0, -1] / temp                       # 온도로 나눔
        nxt = torch.multinomial(torch.softmax(logits, 0), 1, generator=g)
        x = torch.cat([x, nxt[None]], 1)
        if itos[nxt.item()] == "\\n" and "답변" in "".join(itos[i] for i in x[0].tolist()[len(prompt):]): break
    return "".join(itos[i] for i in x[0].tolist())[len(prompt):]

prompt = "문의: 전복 상해서 왔어요\\n"
for temp in [0.3, 1.0, 2.0]:
    print(f"온도 {temp}:", [generate(gpt, prompt, temp=temp, seed=s).split("\\n")[0] for s in range(2)])''',
 [("p_i = softmax(z_i / τ)", "logits = m(x[:, -CTX:])[0, -1] / temp", "온도 τ가 작으면 가장 그럴듯한 글자로 쏠리고, 크면 고르게 퍼짐"),
  ("뽑은 글자를 다시 입력에", "x = torch.cat([x, nxt[None]], 1)", "한 글자씩 이어 말하기(자기회귀)")]),

("scale", "키우면 나아질까 — 크기와 손실", '''SC = []
for d, L in [(16, 1), (32, 1), (32, 2), (64, 2), (96, 3)]:
    torch.manual_seed(0); m = TinyGPT(V, d=d, h=4, L=L); train_gpt(m, 800)
    k = sum(p.numel() for p in m.parameters()); SC.append((k, val_loss(m)))
    print(f"d={d:3d}, 층 {L} | 매개변수 {k:7,d} | 같은 800걸음 뒤 검증 손실 {SC[-1][1]:.3f}")''',
 [("손실 ≈ a · N^(−α)", "for d, L in [(16, 1)", "같은 데이터·같은 걸음에서 매개변수 N만 바꿔 보기")]),

("icl", "문맥 안에서 배우기 — 예시를 보고 규칙을 따라 하기", '''KEYS, VALS = "ABCDEFGH", "abcdefghijklmnopqrstuvwxyz"
vocab = list(KEYS + VALS + "=,;"); vi = {c: i for i, c in enumerate(vocab)}
def icl_seq(k, rng, query_in=True):
    keys = rng.sample(KEYS, 8); vals = rng.sample(VALS, 8); m = dict(zip(keys, vals))
    shown = keys[:k]; q = rng.choice(shown) if query_in else rng.choice(keys[k:])
    s = ",".join(f"{a}={m[a]}" for a in shown) + f";{q}="          # 예: A=k,C=x;C=
    return [vi[c] for c in s], vi[m[q]]
def icl_batch(rng, B=64):
    xs, ys = zip(*[icl_seq(rng.randint(1, 6), rng) for _ in range(B)]); T = max(map(len, xs))
    X = torch.tensor([[vi[","]] * (T - len(x)) + x for x in xs]); return X, torch.tensor(ys)
torch.manual_seed(0); icl = TinyGPT(len(vocab), d=64, h=4, L=2, ctx=32); opt = torch.optim.AdamW(icl.parameters(), 3e-3); rng = random.Random(0)
for s in range(2500):                                      # 매 문장마다 짝짓기 규칙이 새로 바뀜 — 외울 수 없음
    X, Y = icl_batch(rng); loss = nn.functional.cross_entropy(icl(X)[:, -1], Y); opt.zero_grad(); loss.backward(); opt.step()

@torch.no_grad()
def icl_eval(k, query_in, n=500):
    r = random.Random(100 + k); ok, conf = 0, []
    for _ in range(n):
        x, y = icl_seq(k, r, query_in); p = torch.softmax(icl(torch.tensor([x]))[0, -1], 0)
        ok += int(p.argmax().item() == y); conf.append(p.max().item())
    return ok / n, float(np.mean(conf))
ICL = {}
for k in [1, 2, 4, 6]:
    ICL[k] = icl_eval(k, True)
    print(f"예시 {k}개 보여 주고, 예시에 있는 것을 물으면 | 정확도 {ICL[k][0]:.3f} · 확신 평균 {ICL[k][1]:.3f}")
HAL = icl_eval(4, False)
print(f"예시 4개 보여 주고, 예시에 없는 것을 물으면   | 정확도 {HAL[0]:.3f} (찍기 {1 / 26:.3f}) · 확신 평균 {HAL[1]:.3f}")''',
 [("문장마다 새 규칙", "keys = rng.sample(KEYS, 8); vals = rng.sample(VALS, 8)", "가중치에 외울 수 없고, 문맥 안의 예시를 보고 따라 해야 함"),
  ("문맥 안 예시 = 프롬프트", 'f"{a}={m[a]}"', "GPT-3의 '몇 개 예시 보여 주기(few-shot)'의 작은 판"),
  ("문맥에 없는 질문", "HAL = icl_eval(4, False)", "답할 근거가 없는데도 답을 지어냄 — 환각의 작은 모습")]),

("feedback", "사람 피드백 흉내 — 여러 답 중 좋은 답 고르기", '''def reward(q_cat, item, ans):                               # 사람 평가자 대신 쓰는 간단한 채점 규칙
    want = {"배송": ["도착", "배송"], "환불": ["환불", "반품"], "품질": ["죄송", "바꿔", "새 상품"]}[q_cat]
    return int(any(w in ans for w in want)) + int(item in ans) + int(ans.endswith("."))
tests = [("배송", "광어", "광어 배송이 늦어요"), ("환불", "새우", "새우 결제 취소해 주세요"), ("품질", "연어", "연어 냄새가 나요"),
         ("배송", "꽃게", "꽃게 언제 와요?"), ("품질", "갈치", "갈치 포장이 터졌어요"), ("환불", "전복", "전복 반품하고 싶어요")]
one, best = [], []
for cat, it, q in tests:
    cands = [generate(gpt, f"문의: {q}\\n답변:", n=40, temp=1.5, seed=s).split("\\n")[0].strip() for s in range(8)]
    scores = [reward(cat, it, a) for a in cands]
    one.append(scores[0]); best.append(max(scores))
    print(f"{q:16s} | 첫 답 '{cands[0]}' ({scores[0]}점) | 8개 중 최고 '{cands[int(np.argmax(scores))]}' ({max(scores)}점)")
print(f"평균 점수(3점 만점) — 하나만 뽑기 {np.mean(one):.2f} · 8개 뽑아 가장 좋은 것 {np.mean(best):.2f}")''',
 [("보상 r(문의, 답)", "def reward(q_cat, item, ans)", "사람이 좋다고 한 답의 특징을 점수로 — 실제로는 보상 모델을 학습"),
  ("여러 개 뽑아 가장 좋은 것", "max(scores)", "사람 피드백으로 고르는 가장 단순한 방법(best-of-n)")]),
]

PANEL_DUMP = """_out = {"bigram": nll, "logV": math.log(V), "val": val_loss(gpt), "nparam": sum(p.numel() for p in gpt.parameters()),
        "samples": {str(t): [generate(gpt, prompt, temp=t, seed=s).split("\\n")[0] for s in range(4)] for t in [0.3, 1.0, 2.0]},
        "scale": SC, "icl": {str(k): v for k, v in ICL.items()}, "hal": HAL, "fb": [float(np.mean(one)), float(np.mean(best))]}
_OUT.write_text(_js.dumps(_out, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")"""
