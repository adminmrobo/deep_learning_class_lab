# -*- coding: utf-8 -*-
"""1주 — 왜 딥러닝인가: 규칙으로는 못 맞힌다 (인공 신경망 역사, 딥러닝, 뉴런 구조, 활성함수,
단층 퍼셉트론, 물고기 선별 실습, 퍼셉트론의 일반화 오류)"""
import json, pathlib
from build import esc, av, say, talk, icon, hb2_svg, fxcode, page, fish_rows, ROOT
import data_common as C
import items as IT
import code_w01 as CW

OUTS = json.loads((ROOT / "out" / "w01.json").read_text(encoding="utf-8"))
GEN = json.loads((ROOT / "out" / "w01_gen.json").read_text(encoding="utf-8"))
CELL = {c[0]: c for c in CW.CELLS}
def fc(key, **k): return fxcode(CELL[key], OUTS, **k)

META = dict(week=1, title="1주 왜 딥러닝인가 — 규칙으로는 못 맞힌다 · 하루봇 2 두뇌 편",
            desc="딥러닝 기본서 1주. 머핀 vs 푸들로 규칙의 한계를 보고, 뉴런 하나·활성함수·단층 퍼셉트론을 식과 코드를 한 줄씩 맞대어 익힙니다. 실습은 물고기 159마리(Fish Market).",
            foot="데이터: Fish Market(물고기 7종 159마리, ml_project_lab 저장소의 fish_market_full.csv). 머핀·푸들 그림은 설명용으로 새로 그린 그림입니다. 글·그림·예제·코드는 이 시리즈를 위해 새로 썼고, 숫자는 모두 노트북에서 실제로 실행한 값입니다.")

ABBR = [("AI", "Artificial Intelligence", "인공지능"), ("MLP", "Multi-Layer Perceptron", "다층 퍼셉트론(2주)"),
        ("ReLU", "Rectified Linear Unit", "음수를 0으로 자르는 활성함수"), ("GELU", "Gaussian Error Linear Unit", "정규분포를 쓰는 부드러운 활성함수"),
        ("SiLU", "Sigmoid Linear Unit", "u × 시그모이드(u). 스위시라고도 부름"), ("CNN", "Convolutional Neural Network", "합성곱 신경망(6주)")]
SYMS = [("x = (x₁, x₂)", "엑스 일, 엑스 이", "물고기 한 마리의 특징(길이, 높이)", 3), ("w = (w₁, w₂)", "더블유", "가중치. 특징마다 얼마나 믿을지(연결의 세기)", 3),
        ("b", "비", "편향. 문턱을 옮기는 값", 3), ("u", "유", "가중합 w·x + b", 3), ("φ(u)", "파이 유", "활성함수. u를 받아 출력을 정함", 3),
        ("Σ", "시그마", "모두 더하기", 3), ("ŷ", "와이 햇", "모델이 낸 판정", 5), ("y", "와이", "정답 이름표(1 또는 0)", 5),
        ("δ", "델타", "판정과 정답의 차이 ŷ − y", 5), ("η", "에타", "학습률. 한 번에 고치는 크기", 5), ("Φ(u)", "대문자 파이", "표준정규분포의 누적확률(GELU)", 4)]

STORY = [("aba", "proud", "삐빅! 하루봇 1은 모니터 얼굴뿐이었지. 이번엔 <b>두뇌째로, 제일 크게</b> 만든다!"),
         ("fly", "doubt", "크게 말고. <b>뉴런 하나부터.</b> 내 뇌는 뉴런 14만 개로도 날아."),
         ("haru", "shock", "자, 잠깐만요! 제 얼굴로요? 제 성격까지요? <b>저한테 묻지도 않고요?!</b>"),
         ("dr", "spark", "흥미롭군. 사람의 두뇌를 본뜬다… 이건 연구 주제다. 하루, 장부를 펴 줘."),
         ("sia", "spark", "하루 선배가 한 명 더 생기는 거예요? 저는 '시아판 하루'를 만들래요!"),
         ("moa", "smile", "그럼 저는 '모아판 하루'요. 누가 더 좋은 선배를 만드는지 겨뤄 봐요."),
         ("x1", "spark", "새, 새 NPC… 우리 같은 실루엣이 아니라 얼굴이 있어…! 우리 공장에 출근해 줬으면.")]

LEVELS = [
dict(n=1, title="머핀일까, 푸들일까 — 규칙으로 써 보기", tag="방법: 규칙 기반(rule base)",
 open="사진 여덟 장을 3초 안에 머핀과 푸들로 나눠 보세요. 다 맞혔다면, 이번엔 '어떻게 알았는지'를 if 문으로 적어 봅시다. 막혀도 괜찮습니다. 그게 오늘의 출발점입니다.",
 why=("사람은 사진을 보자마자 머핀과 푸들을 가립니다.",
      "규칙 기반은 사람이 '이러면 푸들'이라고 적은 규칙으로 판정합니다. 규칙을 하나 쓰면 반례가 하나 생깁니다.",
      "규칙 대신 <b>예시에서 판정 기준을 배우게</b> 하자는 것이 신경망의 출발점입니다.",
      "외국어 문법책만 외운 사람보다, 그 말을 많이 들은 아이가 더 자연스럽게 말하는 것과 같습니다."),
 daily="엄마 얼굴을 군중 속에서 0.5초 만에 찾지만, '눈 사이가 몇 cm면 엄마'라는 규칙을 아는 사람은 없습니다.",
 field="X1의 선별 공장도 처음엔 '길이 30cm 넘고 높이 10cm 넘으면 도미' 같은 규칙표를 썼습니다. 새 어종이 들어올 때마다 규칙표를 사람이 고쳤습니다.",
 talk=[("dr", "think", "규칙을 몇 개나 쓰면 여덟 장을 다 맞힐까?"),
       ("aba", "proud", "규칙 백 개면 되죠! 더 크게 가자!"),
       ("fly", "doubt", "규칙 ③과 ④를 차례로 눌러 봐. 하나 고치면 다른 데서 터져."),
       ("haru", "think", "④로 여덟 장은 다 맞혔는데… 귀를 접고 잠든 초코 푸들이 오면 또 고쳐야겠네요.")],
 panel="rule",
 explain=["규칙 ①은 머핀의 블루베리 세 개도 '검은 점 3개'로 봐서 머핀 넷을 모두 틀립니다.",
          "규칙 ②(귀)는 훨씬 낫지만, 귀가 사진 밖으로 잘린 푸들 한 장을 틀립니다.",
          "규칙을 더할수록 맞히는 사진은 늘지만, 규칙표는 길어지고 다음 반례를 미리 알 수는 없습니다."],
 limit="규칙 기반이 쓸모없다는 뜻은 아닙니다. 경우의 수가 적고 분명한 일(세금 계산, 출입 권한)에는 규칙이 가장 확실하고 설명도 쉽습니다. 문제는 사진·소리·글처럼 규칙으로 적을 수 없는 일입니다.",
 check=("규칙 기반의 가장 큰 약점은 무엇일까요?", ["계산이 느리다", "세상의 모든 경우를 사람이 미리 알아야 한다", "결과를 설명할 수 없다"], 1,
        "규칙은 사람이 아는 경우만 다룹니다. 조명·각도·품종이 바뀌면 사람이 다시 고쳐야 합니다.",
        ["규칙은 if 문 몇 줄이라 계산은 아주 빠릅니다.", None, "규칙은 오히려 설명이 가장 쉽습니다. '이 규칙 때문에'라고 말하면 되니까요."])),

dict(n=2, title="동물은 규칙 대신 연결의 세기로 기억한다", tag="역사: 1943 → 2012",
 open="초파리는 냄새 이름을 외우지 않습니다. 그런데도 설탕 냄새로 다가가고, 전기 충격과 짝지어진 냄새는 피합니다. 무엇이 바뀐 걸까요?",
 why=("규칙을 적을 수 없다면, 기억은 어디에 남을까요?",
      "동물의 뇌에는 if 문이 없습니다. 뉴런과 뉴런을 잇는 <b>연결(시냅스)의 세기</b>가 바뀔 뿐입니다.",
      "신경망은 이 생각을 숫자로 옮겼습니다. 연결의 세기 = <b>가중치 w</b>, 기억 = 가중치가 바뀐 상태.",
      "자주 다니는 산길이 점점 넓어지는 것처럼, 함께 자주 쓰인 연결이 굵어집니다."),
 daily="'함께 켜지는 뉴런은 서로 더 단단히 이어진다'는 생각은 1949년 심리학자 헵이 제안했습니다. 오늘날 '헵의 규칙'이라고 부릅니다.",
 field="초파리의 냄새 기억은 버섯체라는 곳에서 '특징을 내는 세포 → 출력 세포' 연결의 세기가 바뀌며 생깁니다. 설탕이나 충격 뒤에 오는 도파민 신호가 그 연결을 바꿉니다(초파리 특별편 1).",
 talk=[("dr", "smile", "그래서 질문이 바뀐다. '규칙을 어떻게 쓰지?'가 아니라 '연결의 세기를 어떻게 정하지?'"),
       ("fly", "proud", "내 버섯체는 세포 2천 개쯤으로 그걸 해. 크기보다 구조야."),
       ("aba", "think", "삐빅… 그럼 세기를 정하는 계산법만 있으면 되는 거죠?"),
       ("haru", "spark", "그 계산법이 오늘 5단계에 나오는 퍼셉트론 학습 규칙이에요.")],
 extra="timeline",
 explain=["1943년 매컬러와 피츠가 '입력을 더해 문턱을 넘으면 켜지는' 뉴런 모형을 수식으로 썼습니다.",
          "1958년 로젠블랫이 연결의 세기를 데이터로 고치는 퍼셉트론을 만들었습니다. 당시 신문은 '스스로 배우는 기계의 씨앗'이라며 크게 기대했습니다.",
          "1969년 민스키와 패퍼트가 단층 퍼셉트론은 XOR 같은 간단한 문제도 못 푼다는 것을 보였고, 연구는 오래 식었습니다(2주에 직접 봅니다).",
          "1986년 층을 쌓은 신경망을 고치는 역전파가 널리 알려졌고, 2006년 깊은 신경망을 미리 학습시키는 방법이 나왔습니다.",
          "2012년 깊은 합성곱 신경망이 사진 대회에서 큰 차이로 1등을 하며 '딥러닝'이라는 말이 퍼졌습니다(9주)."],
 limit="뇌의 연결과 신경망의 가중치는 '닮은 생각'일 뿐 같은 것이 아닙니다. 진짜 뉴런은 전기 펄스를 내고, 화학 물질로 신호를 바꾸며, 학습 방식도 훨씬 다양합니다.",
 check=("신경망에서 '기억'에 해당하는 것은 무엇일까요?", ["if 문으로 쓴 규칙표", "가중치(연결의 세기)", "입력 데이터 자체"], 1,
        "신경망은 규칙을 적어 두지 않고, 가중치 숫자가 바뀐 상태로 배운 것을 담습니다.",
        ["규칙표는 규칙 기반 방식입니다. 신경망에는 규칙 문장이 없습니다.", None, "데이터를 통째로 외우는 것은 오히려 과적합(5주)입니다."])),

dict(n=3, title="뉴런 하나 — 곱하고, 더하고, 문턱을 넘는가", tag="방법: 가중합 + 활성함수",
 open="X1의 공장에 물고기 한 마리가 들어왔습니다. 길이와 높이, 두 숫자만 보고 '도미인가?'를 판정하는 가장 작은 기계를 만들어 봅시다.",
 words="<b>판정</b> = <b>문턱 함수</b>( <b>길이 × 길이를 믿는 정도</b> + <b>높이 × 높이를 믿는 정도</b> + <b>기본 점수</b> )",
 fx="u = w₁x₁ + w₂x₂ + b = <b>w</b>·<b>x</b> + b &nbsp;&nbsp;&nbsp; y = φ(u)",
 fxsub="φ(u) = 1 (u ≥ 0) · 0 (u &lt; 0) &nbsp;&nbsp; <small>← 계단 함수</small>",
 why=("특징이 여럿이면 어느 것을 얼마나 믿을지 정해야 합니다.",
      "규칙은 '길이 > 30이면'처럼 특징 하나씩 잘라 봅니다.",
      "뉴런은 특징마다 <b>가중치를 곱해 한 점수로 더한 뒤</b>, 그 점수가 문턱을 넘는지로 판정합니다.",
      "면접관이 서류 점수와 면접 점수에 가중치를 곱해 합격선과 비교하는 것과 같습니다."),
 ask="w·x에서 가운데 점은 곱하기예요? b는 왜 따로 더해요?",
 school="일차함수 y = ax + b, 벡터의 내적",
 pieces=[("x₁, x₂", "입력. 표준화한 길이와 높이"), ("w₁, w₂", "가중치. 클수록 그 특징을 더 믿음, 음수면 반대로 봄"),
         ("b", "편향. 문턱을 옮김(합격선 조정)"), ("w·x", "내적. w₁x₁ + w₂x₂ 를 짧게 쓴 것"), ("φ", "활성함수. 여기서는 계단")],
 tryit="x = (1.0, 0.5), w = (0.8, −0.4), b = −0.3이면 u = 0.8×1.0 + (−0.4)×0.5 + (−0.3) = 0.8 − 0.2 − 0.3 = <b>0.3</b>. 0 이상이므로 y = φ(0.3) = <b>1</b>, '도미'라고 판정합니다.",
 comment="점은 '같은 자리끼리 곱해서 다 더하기'였네요. b는 문턱을 0에서 옮겨 주는 손잡이고요. 노트북에서도 u = 0.3, y = 1이 나왔어요.",
 daily="장보기 점수 = 가격 × (−1) + 신선도 × 2 + 기본 점수. 점수가 0을 넘으면 산다. 이것도 뉴런 하나입니다.",
 field="X1의 공장에서는 길이·높이 대신 저울 무게, 카메라로 잰 너비 등 특징이 수십 개입니다. 뉴런 하나는 그 모두에 가중치를 붙여 한 점수로 모읍니다.",
 talk=[("dr", "think", "w₂를 −0.4에서 +0.4로 바꾸면 판정이 바뀔까?"),
       ("aba", "proud", "높이를 더 믿으면 당연히 도미죠!"),
       ("fly", "doubt", "x₂를 음수로 내리고 다시 해 봐. '당연히'가 안 맞을걸."),
       ("haru", "spark", "높이가 평균보다 낮은 물고기면 w₂를 키울수록 u가 오히려 내려가요.")],
 panel="neuron", codes=["neuron"],
 explain=["입력마다 가중치를 곱합니다: 0.8×1.0 = 0.8, (−0.4)×0.5 = −0.2.",
          "모두 더하고 편향을 더합니다: 0.8 − 0.2 − 0.3 = 0.3. 이것이 가중합 u입니다.",
          "활성함수(계단)에 넣습니다: 0.3 ≥ 0 이므로 1."],
 limit="뉴런 하나가 긋는 경계는 w₁x₁ + w₂x₂ + b = 0, 곧 직선 하나뿐입니다. 직선으로 나뉘지 않는 문제는 5단계에서 보듯 풀지 못합니다.",
 check=("w = (0.5, 0.5), b = −1, x = (1, 1)이면 계단 함수 뉴런의 출력은?", ["0", "1", "−1"], 1,
        "u = 0.5 + 0.5 − 1 = 0. 계단 함수는 u ≥ 0이면 1이므로 출력은 1입니다.",
        ["u = 0일 때도 문턱을 넘은 것으로 봅니다(φ(0) = 1).", None, "계단 함수는 0 또는 1만 냅니다."])),

dict(n=4, title="활성함수 도감 — 같은 u, 다른 반응", tag="방법: 활성함수 7종",
 open="계단 함수는 0 아니면 1입니다. '조금 도미 같다'는 말을 할 수 없죠. 점수를 어떤 모양으로 바꿔 내보낼지, 그 선택지를 모아 봅시다.",
 words="<b>출력</b> = <b>모양 함수</b>(가중합) &nbsp;—&nbsp; 모양만 바꿔 끼웁니다",
 fx="σ(u) = 1 / (1 + e<sup>−u</sup>) &nbsp;·&nbsp; tanh u &nbsp;·&nbsp; ReLU(u) = max(0, u)",
 fxsub="LeakyReLU(u) = max(αu, u) &nbsp;·&nbsp; GELU(u) = u·Φ(u) &nbsp;·&nbsp; SiLU(u) = u·σ(βu)",
 why=("계단 함수는 '얼마나 확실한지'를 말해 주지 못하고, 조금 고쳐도 출력이 안 바뀌어 학습 신호가 끊깁니다.",
      "1단계 규칙도, 3단계 계단도 0/1만 냅니다.",
      "<b>부드럽거나(시그모이드·tanh), 음수만 자르거나(ReLU 계열), 둘을 섞은(GELU·SiLU)</b> 함수로 바꿉니다.",
      "스위치(켜짐/꺼짐) 대신 밝기 조절기(디머)를 다는 것과 같습니다."),
 ask="e가 위에 붙은 건 뭐예요? max(0, u)는요?",
 school="지수함수, 함수의 최댓값",
 pieces=[("e", "약 2.718. 지수함수의 밑"), ("σ(u)", "시그모이드. 0~1 사이 S자"), ("tanh u", "−1~1 사이 S자. 0을 가운데로"),
         ("max(0, u)", "둘 중 큰 값. 음수면 0"), ("α", "Leaky의 음수 쪽 기울기(보통 0.01). PReLU는 α도 학습"), ("Φ(u)", "표준정규분포에서 u 이하일 확률")],
 tryit="u = 0.5일 때 시그모이드 = 1/(1 + e<sup>−0.5</sup>) = 1/(1 + 0.607) ≈ <b>0.622</b>, ReLU = <b>0.5</b>. u = −2일 때 ReLU = 0, Leaky ReLU(α = 0.01) = <b>−0.02</b>, SiLU = −2 × 0.119 ≈ <b>−0.238</b>.",
 comment="음수 쪽을 0으로 자르느냐, 조금 남기느냐가 갈림길이네요. 노트북 표의 숫자와 똑같아요.",
 daily="시그모이드는 '확신의 정도', ReLU는 '세기'에 가깝습니다. 비 올 확률(0~1)과 빗줄기 세기(0 이상)의 차이입니다.",
 field="요즘 큰 언어 모델은 GELU·SiLU 같은 부드러운 함수를 많이 씁니다. 이미지 모델은 여전히 ReLU가 흔합니다. 출력층은 목적에 맞춰 고릅니다(확률이면 시그모이드).",
 talk=[("dr", "think", "u가 음수일 때 가장 차이가 크다. 왜 그럴까?"),
       ("aba", "proud", "음수는 버리면 그만이죠! ReLU 최고!"),
       ("fly", "doubt", "u 슬라이더를 −3까지 내려 봐. 어떤 함수는 0인데 어떤 건 아직 숨이 붙어 있어."),
       ("haru", "spark", "ReLU는 0, GELU·SiLU는 작은 음수예요. 2주 역전파에서 이 '작은 값'이 중요해진대요.")],
 panel="act", codes=["act"],
 explain=["시그모이드·tanh는 u가 커지면 1 근처에서 멈춥니다(포화). 포화된 곳에서는 고쳐도 출력이 거의 안 바뀝니다.",
          "ReLU는 양수에서 기울기가 늘 1이라 깊은 신경망에서도 신호가 잘 전달됩니다. 대신 음수에서는 0이라 그 뉴런이 '죽을' 수 있습니다.",
          "Leaky ReLU·PReLU는 음수 쪽에 작은 기울기를 남기고, GELU·SiLU는 0 근처를 부드럽게 이어 줍니다."],
 limit="어떤 활성함수가 늘 최고라는 답은 없습니다. 데이터·층 수·학습 방법에 따라 달라지므로, 뉴런 반응 연구실 2부처럼 같은 조건에서 비교해 보고 고릅니다.",
 check=("u = −1일 때 0이 아닌 값을 내는 함수는?", ["ReLU", "계단 함수", "SiLU"], 2,
        "SiLU(−1) = −1 × σ(−1) ≈ −0.269로 0이 아닙니다. ReLU와 계단 함수는 0입니다.",
        ["ReLU는 음수를 모두 0으로 자릅니다.", "계단 함수는 u < 0이면 0입니다.", None])),

dict(n=5, title="단층 퍼셉트론 — 틀리면, 틀린 만큼 고친다", tag="실습: 물고기 159마리 (Fish Market)",
 open="가중치를 사람이 정하면 규칙 기반과 다를 게 없습니다. 물고기를 한 마리씩 보여 주고, 틀릴 때마다 가중치를 스스로 고치게 해 봅시다.",
 words="<b>새 가중치</b> = <b>지금 가중치</b> − <b>고치는 크기</b> × (<b>내 판정</b> − <b>정답</b>) × <b>그 물고기의 특징</b>",
 fx="δ = ŷ − y &nbsp;&nbsp;&nbsp; w(t+1) = w(t) − η·δ·x &nbsp;&nbsp;&nbsp; b(t+1) = b(t) − η·δ",
 fxsub="결정 경계: w₁x₁ + w₂x₂ + b = 0 &nbsp;&nbsp; <small>← 이 직선의 한쪽은 1, 다른 쪽은 0</small>",
 why=("좋은 가중치를 사람이 일일이 찾기는 어렵습니다.",
      "3단계에서는 w를 슬라이더로 직접 맞췄습니다.",
      "<b>틀린 물고기를 만날 때마다 그 물고기 반대쪽으로 직선을 조금 옮기는</b> 규칙을 159마리에 되풀이합니다.",
      "시험을 볼 때마다 틀린 문제만 오답 노트에 적고 다음 시험 전에 고치는 것과 같습니다."),
 ask="δ가 0이면 아무것도 안 바뀌는 거죠? 왜 빼기(−)예요?",
 school="일차함수의 그래프(직선), 부호",
 pieces=[("ŷ", "지금 가중치로 낸 판정(0 또는 1)"), ("y", "정답 이름표"), ("δ = ŷ − y", "맞으면 0, 도미 아닌데 도미라 하면 +1, 반대면 −1"),
         ("η", "학습률. 한 번에 옮기는 크기(여기서는 0.1)"), ("t", "고친 차례"), ("에포크", "159마리를 한 바퀴 다 보는 것")],
 tryit="w = (0, 0), b = 0에서 출발합니다. 도미 35마리는 u = 0이라 '도미'로 맞혀서 그대로 지나갑니다. 36번째(35번) 물고기는 로치: x = (−1.340, −1.129). u = 0 → ŷ = 1인데 y = 0이라 δ = <b>1</b>. 새 w = (0, 0) − 0.1 × 1 × (−1.340, −1.129) = <b>(0.134, 0.113)</b>, 새 b = 0 − 0.1 = <b>−0.1</b>.",
 comment="도미가 아닌데 도미라고 했으니(δ = +1), 그 물고기의 특징 반대쪽으로 w를 밀었네요. 빼기는 '틀린 쪽에서 멀어지라'는 뜻이었어요.",
 daily="농구 슛이 오른쪽으로 빗나가면 다음엔 조금 왼쪽으로 던집니다. 빗나간 방향(δ)과 거리(x)만큼, 조금씩(η).",
 field="X1의 선별 라인에 이 규칙을 넣으면, 작업자가 '이건 틀렸어' 하고 바로잡을 때마다 기계가 스스로 가중치를 고칩니다. 규칙표를 사람이 다시 쓰지 않아도 됩니다.",
 talk=[("dr", "think", "도미·강꼬치·농어를 각각 '나머지'와 가르게 해 보자. 셋 다 될까?"),
       ("aba", "proud", "100 에포크면 뭐든 되죠! 재생 버튼 누르고 기다리면 끝!"),
       ("fly", "doubt", "'농어 vs 나머지'를 골라서 재생해 봐. 정확도 막대랑 기준선 막대를 같이 봐."),
       ("haru", "shock", "농어는 100 에포크 뒤에도 52.2%예요… 기준선 64.8%보다 낮아요!")],
 panel="train", codes=["data", "perceptron", "handcalc", "run3"],
 explain=["도미 vs 나머지: 15번째 에포크에서 한 마리도 안 틀려 멈췄습니다. 정확도 100%(기준선 78.0%).",
          "강꼬치 vs 나머지: 4번째 에포크에 멈췄습니다. 정확도 100%(기준선 89.3%).",
          "농어 vs 나머지: 100 에포크를 돌아도 매번 8~10마리를 고칩니다. 길이·높이 평면에서 농어는 다른 종 사이에 끼어 있어 직선 하나로 가를 수 없습니다. 마지막 정확도 52.2%는 기준선(많은 쪽 '농어 아님'만 답하기) 64.8%보다 낮습니다.",
          "직선 하나로 나뉘는 데이터라면 퍼셉트론은 반드시 유한 번 안에 멈춥니다(노비코프, 1962). 나뉘지 않으면 영원히 흔들리고, 마지막 직선은 정답이 아니라 '멈춘 자리'입니다."],
 limit="손실은 틀린 비율이라 '얼마나 틀렸는지'를 말해 주지 않습니다. 또 직선 하나만 그을 수 있습니다. 2주에는 층을 쌓아 이 한계를 넘고, 4주에는 손실을 매끄럽게 바꿔 경사하강법으로 고칩니다.",
 check=("퍼셉트론이 '농어 vs 나머지'에서 기준선보다 낮은 이유로 가장 알맞은 것은?", ["에포크가 부족해서", "길이·높이 평면에서 직선 하나로 나뉘지 않아서", "학습률이 너무 커서"], 1,
        "직선으로 나뉘지 않는 데이터에서는 몇 바퀴를 돌아도 고칠 물고기가 남아 직선이 흔들립니다.",
        ["실험 패널에서 100 에포크까지 돌려도 정확도는 오르지 않습니다.", None, "학습률을 0.01이나 1로 바꿔 보세요. 여전히 가르지 못합니다."])),

dict(n=6, title="일반화 오류 — 학습용 100%, 그다음은?", tag="실험: 학습용 111마리 · 시험용 48마리",
 open="도미 선별기가 학습용 물고기를 모두 맞혔습니다. 그럼 내일 들어올 물고기도 모두 맞힐까요?",
 words="<b>일반화 오류</b> = 처음 보는 물고기에서 <b>틀린 비율</b> &nbsp;&nbsp;(학습용에서 틀린 비율이 아니라)",
 fx="δ = ŷ − y = 0 이면 &nbsp; w(t+1) = w(t) &nbsp;&nbsp;→&nbsp;&nbsp; 거리 = |w·x + b| / ‖w‖",
 why=("현장에서 중요한 것은 학습용 점수가 아니라 처음 보는 물고기에서의 점수입니다.",
      "퍼셉트론은 학습용을 모두 맞히는 순간(δ = 0) 고치기를 멈춥니다. 그 직선이 물고기들 한가운데인지, 한쪽에 바짝 붙었는지는 따지지 않습니다.",
      "그래서 <b>시험용 물고기를 따로 떼어 두고</b>, 학습이 끝난 직선을 거기서 다시 잽니다.",
      "기출문제만 외워 만점을 받은 학생이 새 문제에서 틀리는 것과 같습니다."),
 ask="‖w‖는 절댓값 두 번이에요? 거리는 왜 재요?",
 school="점과 직선 사이의 거리 |ax + by + c| / √(a² + b²)",
 pieces=[("‖w‖", "벡터 w의 길이 √(w₁² + w₂²)"), ("|w·x + b|", "그 물고기의 가중합 크기"),
         ("거리", "물고기에서 직선까지의 가장 짧은 길이"), ("학습용 / 시험용", "학습에 쓴 물고기 / 떼어 둔 물고기")],
 tryit="시드 3으로 나눈 경우: 학습용 111마리는 <b>100%</b> 맞혔지만 시험용 48마리 중 <b>1마리(파르키)</b>를 도미라고 틀려 97.9%입니다. 직선에서 가장 가까운 학습용 물고기까지의 거리는 <b>0.022</b>(표준화 단위)로, 물고기 한 마리 몸집보다 훨씬 짧습니다.",
 comment="학습용을 다 맞히자마자 멈추니까, 직선이 마지막으로 틀렸던 물고기 바로 옆에 서 있네요. 여유가 없어요.",
 daily="낭떠러지 끝에 바짝 붙여 주차하면, 다음 차는 조금만 비틀어도 떨어집니다. 가운데에 세워야 여유가 생깁니다.",
 field="공장에서는 선별기를 들이기 전에 지난달 물고기를 '시험용'으로 떼어 두고 점수를 잽니다. 학습용 점수만 보고 들였다가 새 거래처 물고기에서 틀리는 일이 흔합니다.",
 talk=[("dr", "think", "다섯 가지로 나눠 보면 시험 점수가 늘 같을까?"),
       ("aba", "proud", "학습용이 100%면 시험도 100%죠! 증명 끝!"),
       ("fly", "doubt", "'나누기 3'이랑 '나누기 4'를 눌러 봐. 거리 숫자부터 봐."),
       ("haru", "think", "나누기 5는 거리가 0이에요! 학습용 물고기가 직선 위에 딱 걸쳐 있어요.")],
 panel="gen", codes=["gen"],
 explain=["다섯 번 나눈 결과 시험 정확도는 100%, 100%, 97.9%, 97.9%, 100%입니다. 학습용은 다섯 번 모두 100%입니다.",
          "직선과 가장 가까운 학습용 물고기의 거리는 0.000~0.093으로 늘 짧습니다. δ = 0이 되는 순간 멈추기 때문입니다.",
          "같은 데이터라도 시작 가중치와 보여 주는 순서가 달라지면 '모두 맞히는 직선'이 여러 개 나옵니다. 퍼셉트론은 그중 아무 것에서나 멈춥니다."],
 limit="여기서는 시험용이 48마리뿐이라 한두 마리 차이로 점수가 크게 흔들립니다. 5주에는 과적합과 조기 종료를, 그 뒤 여러 번 나눠 재는 방법을 함께 씁니다.",
 check=("퍼셉트론의 일반화 오류가 생기는 까닭으로 알맞은 것은?", ["학습용을 모두 맞히면 δ = 0이라 직선이 데이터에 바짝 붙은 채 멈춘다", "시험용 데이터로 학습했기 때문이다", "활성함수가 계단이라 계산이 틀린다"], 0,
        "δ = 0이면 더 고치지 않으므로, 직선이 여유 없이 멈춥니다. 처음 보는 물고기가 조금만 달라도 반대편에 떨어질 수 있습니다.",
        [None, "시험용은 학습에 쓰지 않았습니다. 정규화 기준도 학습용으로만 정했습니다.", "계산은 맞습니다. 문제는 멈추는 자리입니다."])),
]

def level(L):
    n = L["n"]
    band = " band" if n % 2 == 0 else ""
    why = L["why"]
    parts = [f'<section id="s{n}" class="level{band}"><div class="wrap stack">',
             f'<header class="lvh"><span class="lvn">{n}</span><div><h2>{esc(L["title"])}</h2><p class="tag">{esc(L["tag"])}</p></div></header>',
             f'<div class="dialog lvopen">{say("dr", "smile", esc(L["open"]))}</div>']
    if L.get("words"):
        parts.append(f'<div class="words"><p class="w-k">먼저 말로 쓴 식</p><p class="w-f">{L["words"]}</p></div>')
    if L.get("fx"):
        sub = f'<div class="fx sub">{L["fxsub"]}</div>' if L.get("fxsub") else ""
        parts.append(f'<div class="fxbox"><p class="fx-k">같은 내용을 기호로 쓰면 — 기호는 오른쪽 조수 상자와 <a href="#plain">기호 사전</a>에서 하나씩 풉니다</p><div class="fx">{L["fx"]}</div>{sub}</div>')
    if L.get("ask"):
        pcs = "".join(f'<tr><td class="fxp">{a}</td><td>{esc(b)}</td></tr>' for a, b in L["pieces"])
        right = (f'<div class="ez-math"><h3>수학 수식을 어려워하는 조수가 대신 물어봅니다</h3>{say("haru", "shock", esc(L["ask"]))}'
                 f'<p class="school">학교 수학으로 보면 — <b>{esc(L["school"])}</b></p><table class="tbl pcs"><tr><th>식 조각</th><th>읽는 법·뜻</th></tr>{pcs}</table>'
                 f'<p class="try"><b>숫자로 한 번 해 보기</b> {L["tryit"]}</p>{say("haru", "spark", esc(L["comment"]))}</div>')
    else:
        right = ""
    parts.append(f'<div class="easy"><div class="ez-why"><h3>왜 이 방법을 쓰나</h3><p>{why[0]}</p><p>{why[1]}</p><p>{why[2]}</p><p class="ez">쉽게 말하면 — {why[3]}</p></div>{right}</div>')
    parts.append(f'<div class="pair"><div><h3>일상으로 치면</h3><p>{esc(L["daily"])}</p></div><div><h3>현장에서는</h3><p>{esc(L["field"])}</p></div></div>')
    if L.get("extra") == "timeline":
        parts.append(TIMELINE)
    parts.append(f'<div class="dialog lvtalk">{talk([(w, m, esc(t)) for w, m, t in L["talk"]])}</div>')
    if L.get("panel"):
        parts.append(f'<div class="panel" data-exp="{L["panel"]}" aria-label="{n}단계 실험"><h3>실험 패널</h3></div>')
    for k in L.get("codes", []):
        parts.append(fc(k))
    ex = "".join(f"<li>{esc(x)}</li>" for x in L["explain"])
    parts.append(f'<div class="explain"><h3>풀이</h3><ol>{ex}</ol><p class="lim"><b>이 방법의 한계</b> {esc(L["limit"])}</p></div>')
    q, opts, ans, exp, whys = L["check"]
    ob = "".join(f'<button type="button" class="opt"{" data-why=" + chr(34) + esc(w) + chr(34) if w else ""}>{esc(o)}</button>' for o, w in zip(opts, whys))
    parts.append(f'<div class="quiz" data-ans="{ans}" data-ch="0"><h3>확인 질문 {n}</h3><p>{esc(q)}</p><div class="opts">{ob}</div><p class="qfb" hidden data-exp="{esc(exp)}"></p></div>')
    parts.append("</div></section>")
    return "".join(parts)

TIMELINE = '''<div class="explain"><h3>연표 — 신경망은 어떻게 여기까지 왔나</h3><ol class="timeline">
<li><b>1943</b> 매컬러·피츠의 뉴런 모형 — 입력을 더해 문턱을 넘으면 켜진다</li>
<li><b>1949</b> 헵의 규칙 — 함께 켜지는 뉴런은 더 단단히 이어진다</li>
<li><b>1958</b> 로젠블랫의 퍼셉트론 — 연결의 세기를 데이터로 고친다 (오늘 5단계)</li>
<li><b>1969</b> 민스키·패퍼트 『퍼셉트론』 — 단층으로는 XOR도 못 푼다 (2주)</li>
<li><b>1986</b> 역전파의 확산 — 층을 쌓은 신경망을 고친다 (2주)</li>
<li><b>2006</b> 깊은 신경망의 사전 학습 (4주)</li>
<li><b>2012</b> 깊은 합성곱 신경망이 사진 대회에서 큰 차이로 1등 — '딥러닝'의 시작 (9주)</li>
</ol>
<h3 style="margin-top:18px">그래서 딥러닝이란 — 특징을 누가 만드나</h3>
<div class="scroll"><table class="tbl"><tr><th></th><th>① 규칙 기반</th><th>② 사람이 뽑은 특징 + 학습</th><th>③ 딥러닝(특징까지 학습)</th></tr>
<tr><td><b>특징은 누가</b></td><td>사람</td><td>사람</td><td>데이터에서 스스로</td></tr>
<tr><td><b>판정 기준은 누가</b></td><td>사람(if 문)</td><td>학습(가중치)</td><td>학습(가중치)</td></tr>
<tr><td><b>입력</b></td><td>사람이 고른 숫자</td><td>사람이 잰 숫자(길이·높이)</td><td>픽셀·소리 그대로</td></tr>
<tr><td><b>오늘의 예</b></td><td>머핀 vs 푸들 규칙표</td><td>퍼셉트론(오늘 5단계)</td><td>합성곱 신경망(6주부터)</td></tr>
<tr><td><b>잘하는 곳</b></td><td>경우가 적고 분명할 때</td><td>데이터가 적고 특징을 알 때</td><td>사진·소리·글처럼 규칙을 못 쓸 때</td></tr></table></div>
<p class="note">딥러닝(deep learning)의 '깊다'는 층을 여러 겹 쌓았다는 뜻입니다. 층이 깊어질수록 앞층이 만든 특징을 뒷층이 다시 조합해 더 쓸모 있는 특징을 스스로 만듭니다.</p></div>'''

def build():
    it = IT.ITEMS[1]
    plain = f'''<section id="plain" class="band"><div class="wrap">
<h2>처음 오신 분께 — 이번 주를 3줄로</h2>
<ol class="three"><li><b>무엇을</b> 규칙으로는 못 맞히는 문제가 있다는 것, 그래서 '연결의 세기를 데이터로 고치는' 뉴런이 나왔다는 것을 봅니다.</li>
<li><b>왜 중요한가</b> 오늘 만드는 뉴런 하나(퍼셉트론)가 15주 동안 쌓아 올릴 모든 신경망의 벽돌입니다.</li>
<li><b>업무에서는</b> '규칙표로 할 일'과 '학습시킬 일'을 가르고, 학습 점수를 기준선과 시험용 데이터로 확인하는 습관을 얻습니다.</li></ol>
<p class="nocode">코드와 수식을 몰라도 됩니다. 단계마다 '말로 쓴 식'을 먼저 보여 주고, 기호는 조수가 대신 물어봅니다. 코드는 식 옆에 한 줄씩 짝지어 두었으니, 궁금할 때만 보세요.</p>
<details class="abbr"><summary>영어 약어 풀이</summary><dl>{"".join(f"<dt>{a}</dt><dd>{esc(b)} — {esc(c)}</dd>" for a, b, c in ABBR)}</dl></details>
<details class="abbr syms"><summary>기호 사전 — 이번 주에 나오는 기호 {len(SYMS)}개</summary><table class="tbl symt"><tr><th>기호</th><th>읽는 법</th><th>뜻</th><th>처음 나오는 곳</th></tr>
{"".join(f'<tr><td class="fxp">{esc(a)}</td><td>{esc(b)}</td><td>{esc(c)}</td><td><a href="#s{d}">{d}단계</a></td></tr>' for a, b, c, d in SYMS)}</table></details></div></section>'''
    cast = "".join(f'<li>{av(k, "smile")}<div><b>{esc(C.CAST[k][0])}</b><span>{esc(C.CAST[k][1])}</span></div></li>' for k in C.CAST_ORDER)
    steps = "".join(f'<a href="#s{L["n"]}" class="mapi"><span class="lvn" style="width:30px;height:30px;font-size:.9rem">{L["n"]}</span><span>{esc(L["title"])}</span></a>' for L in LEVELS)
    hero = f'''<header class="hero" id="hero"><div class="wrap two"><div>
<p class="kicker">{esc(C.META["series"])} · 1주 · 감각 ①</p>
<h1>왜 딥러닝인가<br><small>규칙으로는 못 맞힌다 — 뉴런 하나에서 출발</small></h1>
<p class="lead">초파리와 주판봇이 폭주했습니다. 하루를 본뜬 가상인간 '하루봇 2'의 두뇌를 만들겠답니다. 첫 부품은 <b>뉴런 한 개</b>입니다.</p>
<p class="yearline"><b>이번 주 연표</b> 1943 뉴런 모형 → 1958 퍼셉트론 → 1969 단층의 한계</p>
<p class="note">이번 주에 다루는 것: 인공 신경망과 딥러닝의 역사 · 뉴런의 구조 · 활성함수의 종류 · 단층 퍼셉트론 · 물고기 선별 실습 · 퍼셉트론의 일반화 오류</p></div>
<div class="center">{hb2_svg(1, "shock", "big", "하루봇 2: 하루의 얼굴이 나오는 모니터와 픽셀 두뇌. 감각 영역 첫 자리에 이번 주 부품이 들어갈 차례")}
<p class="lvline"><b class="hb-lv">Lv.1</b> · 부품 <b class="hb-cnt">0</b>/13 · 하루 패닉 <span class="panicbar"><i style="width:100%"></i></span><b class="hb-panic">100%</b></p></div></div></header>'''
    quick = '''<section id="quick"><div class="wrap"><div class="quick"><h3>빠른 길 · 전체 길</h3>
<ol><li><b>빠른 길</b> — <a href="#s1">1단계 머핀 vs 푸들</a> 실험 → <a href="#s3">3단계 뉴런 하나</a>의 '숫자로 한 번' → <a href="#s5">5단계 실험 패널</a>에서 도미·농어 재생 → <a href="#quiz">확인 퀴즈</a></li>
<li><b>전체 길</b> — 1~6단계를 차례로 읽고, 노트북 <a href="notebooks/w01_perceptron.ipynb">w01_perceptron.ipynb</a>를 Colab에서 실행</li>
<li><b>강의하시는 분</b> — <a href="lecture_kit.html?w=1">강의 슬라이드 지침서</a>에서 강의 시간을 고르면 이번 주를 슬라이드로 옮기는 지침서를 받을 수 있습니다</li></ol></div></div></section>'''
    story = f'''<section id="story" class="band"><div class="wrap"><h2>지난 이야기 — 폭주한 두 연구원</h2><div class="dialog">{talk(STORY)}</div>
<p class="note">하루봇 1(<a href="https://adminmrobo.github.io/agentic_ai_crash_guide/">AI 에이전트 공식 속성 가이드</a>)은 모니터 얼굴에 아이템을 장착한 챗봇이었습니다. 하루봇 2는 그 모니터 옆에 <b>두뇌</b>를 붙입니다. 내용 13주 = 두뇌 부품 13개, 8주·15주는 보스전입니다.</p></div></section>'''
    castsec = f'<section id="cast"><div class="wrap"><h2>등장인물</h2><ul class="cast">{cast}</ul></div></section>'
    mapsec = f'''<section id="map" class="band"><div class="wrap"><h2>이번 주 지도 — 여섯 단계</h2><div class="mapcol"><div class="mapl">{steps}</div></div>
<p class="note">앞 단계의 한계가 다음 단계의 이유가 됩니다: 규칙은 반례가 끝없다(1) → 동물은 연결의 세기로 기억한다(2) → 그 세기를 숫자로 쓴 뉴런(3) → 출력 모양 고르기(4) → 세기를 데이터로 고치기(5) → 학습용 점수만 믿으면 안 된다(6).</p></div></section>'''
    mission = f'''<section id="mission"><div class="wrap stack" style="display:flex;flex-direction:column;gap:24px">
<h2>출근 미션 — X1의 어시장 선별 공장</h2>
<div class="mission"><h3>의뢰서 · X1</h3>{say("x1", "think", "도미만 따로 상자에 담는 라인이 있어요. 지금은 '길이 30cm·높이 10cm 넘으면 도미' 규칙표로 돌리는데, 새 거래처 물고기가 들어오면 자꾸 틀려요. 하루봇 2가 출근해서 맡아 줄 수 있을까요?")}
<p>오늘 장착할 부품(뉴런 한 개)으로 할 수 있는 일과 없는 일을 나눠 봅시다.</p>
<div class="scroll"><table class="tbl"><tr><th>판단 기준</th><th>규칙표</th><th>퍼셉트론(오늘)</th></tr>
<tr><td>필요한 데이터</td><td>없음(사람의 경험)</td><td>이름표 붙은 물고기 몇십~몇백 마리</td></tr>
<tr><td>도미 vs 나머지</td><td>새 어종마다 사람이 고침</td><td>정확도 100%, 15 에포크 만에 스스로 맞춤</td></tr>
<tr><td>농어 vs 나머지</td><td>규칙 쓰기 어려움</td><td>52.2% — 기준선 64.8%보다 낮아 <b>쓰면 안 됨</b></td></tr>
<tr><td>속도·비용</td><td>아주 빠름</td><td>곱셈 두 번, 덧셈 두 번 — 역시 아주 빠름</td></tr>
<tr><td>설명</td><td>"규칙 3번 때문"</td><td>"길이 −0.273, 높이 +0.399의 무게" — 가중치를 읽으면 됨</td></tr>
<tr><td>처음 보는 물고기</td><td>규칙에 없으면 틀림</td><td>시험용에서 97.9~100% — 직선이 바짝 붙어 있어 경계 근처는 위험</td></tr></table></div>
{say("aba", "proud", "그럼 농어 라인도 뉴런 천 개로 덮으면 되죠! 더 크게!")}{say("fly", "doubt", "뉴런 하나가 기준선도 못 넘었어. 무작정 키우기 전에 직선으로 갈리는 문제인지부터 봐. 그게 다음 주야.")}
{say("x3", "think", "저희 쪽 스팸 메일 거르기도 비슷해요. '광고'라는 단어 규칙은 금방 뚫려서, 단어마다 가중치를 배우는 방식으로 바꿨거든요.")}</div></div></section>'''
    aichk = '''<section id="ai" class="band"><div class="wrap"><div class="aichk"><h3>AI 판단 코너 — 이 보고서, 그대로 믿어도 될까?</h3>
<p class="ai-say"><span class="ai-tag">AI</span> "농어 선별 퍼셉트론을 100 에포크 학습했습니다. 정확도 52.2%로 절반 이상을 맞혀 현장에 쓸 만합니다. 에포크를 1,000으로 늘리면 더 좋아질 것입니다."</p>
<p class="ai-q"><b>확인 질문</b> ① 아무것도 배우지 않고 '농어 아님'만 답하면 몇 %일까? ② 에포크를 늘리면 정말 오를까? ③ 직선 하나로 나뉘는 데이터인가?</p>
<details><summary>확인 결과 보기</summary><p>① 159마리 중 농어가 아닌 물고기는 103마리라 기준선이 <b>64.8%</b>입니다. 52.2%는 기준선보다 <b>12.6%포인트 낮습니다</b>. ② 5단계 패널에서 100 에포크 내내 매번 8~10마리를 고칩니다. 나뉘지 않는 데이터에서는 에포크를 늘려도 직선이 흔들릴 뿐입니다. ③ 산점도에서 농어는 다른 종 사이에 끼어 있습니다. 숫자가 좋아 보일수록, 기준선부터 확인합니다.</p></details></div></div></section>'''
    like = f'''<section id="like"><div class="wrap"><h2>닮은 점 · 다른 점 — 하루의 뇌와 하루봇 2의 첫 뉴런</h2>
<div class="like"><div class="same"><h4>닮은 점</h4><p>여러 입력을 모아 한 번에 판단하고, 입력마다 '얼마나 믿을지'(연결의 세기)가 다릅니다. 기억은 규칙 문장이 아니라 그 세기에 남습니다.</p></div>
<div class="diff"><h4>다른 점</h4><p>진짜 뉴런은 전기 펄스를 내고, 수천 개의 다른 뉴런과 이어지며, 화학 물질로 신호를 바꿉니다. 퍼셉트론은 곱셈과 덧셈, 문턱 하나뿐입니다. 학습 규칙 δ도 뇌에서 이렇게 계산한다고 확인된 것이 아닙니다.</p></div></div>
<div class="dialog" style="margin-top:18px">{say("dr", "think", "닮은 생각에서 출발했지만, 판정은 숫자로 한다. 비유가 맞는지가 아니라, 기준선을 넘는지를 본다.")}{say("haru", "sad", "제 뇌가 곱셈 두 번이라니… 조금 안심되기도 하고, 조금 서운하기도 해요.")}</div></div></section>'''
    quiz = f'''<section id="quiz" class="band"><div class="wrap stack" style="display:flex;flex-direction:column;gap:24px"><h2>확인 퀴즈 — 맞히면 첫 부품 장착</h2>
<div class="quiz" data-ans="2" data-ch="1"><h3>1주 퀴즈</h3><p>퍼셉트론 학습 규칙 w(t+1) = w(t) − η·δ·x 에서, 물고기를 맞혔을 때(ŷ = y) 가중치는 어떻게 될까요?</p>
<div class="opts"><button type="button" class="opt" data-why="η는 늘 곱해지지만, δ가 0이면 곱한 값도 0입니다.">η만큼 늘어난다</button>
<button type="button" class="opt" data-why="x 방향으로 움직이려면 δ가 0이 아니어야 합니다.">x 방향으로 조금 움직인다</button>
<button type="button" class="opt">그대로다</button></div><p class="qfb" hidden data-exp="맞히면 δ = ŷ − y = 0이라 η·δ·x = 0, 가중치는 그대로입니다. 그래서 퍼셉트론은 다 맞히는 순간 멈추고, 6단계의 일반화 오류가 생깁니다."></p></div>
<div class="itemcard" data-item="1"><div class="ic-spr">{icon(1, "big")}</div><div class="ic-txt"><p class="ic-k">1주 보상 부품 · 감각 영역 1</p><p class="ic-n">{esc(it[1])}</p>
<p class="ic-e">장착하면 <b>{esc(it[2])}</b> 기능이 탑재됩니다. 퀴즈를 맞히면 자동으로 장착돼요.</p></div><button type="button" class="btn equip" data-item="1">장착하기 ▶</button></div></div></section>'''
    summary = '''<section id="summary"><div class="wrap"><h2>정리 — 이번 주의 식</h2><div class="scroll"><table class="tbl sum">
<tr><th>단계</th><th>식</th><th>한 줄</th></tr>
<tr><td>3</td><td class="fxs">u = w·x + b, &nbsp; y = φ(u)</td><td>곱하고, 더하고, 문턱을 넘는가</td></tr>
<tr><td>4</td><td class="fxs">σ, tanh, max(0,u), max(αu,u), u·Φ(u), u·σ(βu)</td><td>같은 u를 어떤 모양으로 내보낼까</td></tr>
<tr><td>5</td><td class="fxs">δ = ŷ − y, &nbsp; w ← w − ηδx, &nbsp; b ← b − ηδ</td><td>틀리면 틀린 만큼, 반대쪽으로</td></tr>
<tr><td>5</td><td class="fxs">w₁x₁ + w₂x₂ + b = 0</td><td>뉴런 하나가 긋는 경계는 직선 하나</td></tr>
<tr><td>6</td><td class="fxs">|w·x + b| / ‖w‖</td><td>다 맞히면 멈춘다 → 직선이 데이터에 바짝 붙는다</td></tr></table></div></div></section>'''
    outro = f'''<section id="outro" class="band"><div class="wrap"><h2>아웃트로</h2><div class="dialog">
{say("dr", "proud", "정리하자. ① 규칙으로 못 쓰는 문제가 있다. ② 뉴런 하나는 가중합과 문턱이다. ③ 퍼셉트론은 틀린 만큼 가중치를 고치지만, 직선 하나만 긋고 다 맞히면 멈춘다.")}
{say("haru", "think", "패닉은… 100%에서 조금 내려간 것 같아요. 제 두뇌의 첫 부품이 곱셈 두 번짜리라니까요.")}
{say("sia", "spark", "시아판 하루에는 도미 선별 뉴런부터 달았어요!")}{say("moa", "think", "모아판 하루는 농어 선별부터 해 보려다… 기준선도 못 넘었어요.")}
{say("fly", "doubt", "<b>다음 주 질문.</b> 직선 하나로 못 가르면? 뉴런을 두 개, 세 개 겹치면 어떻게 될까?")}</div>
<p class="next">다음 주 · <a href="w02_mlp_backprop.html">2주 「직선 하나로는 부족하다 — 다층 퍼셉트론과 역전파」 ▶</a> · <a href="index.html">처음 화면으로</a></p></div></section>'''
    refs = '''<section id="refs"><div class="wrap"><h2>참고 문헌 · 더 읽기</h2><ol class="refs">
<li>McCulloch, W. S., &amp; Pitts, W. (1943). A logical calculus of the ideas immanent in nervous activity. Bulletin of Mathematical Biophysics, 5, 115–133.</li>
<li>Hebb, D. O. (1949). The Organization of Behavior. Wiley.</li>
<li>Rosenblatt, F. (1958). The perceptron: A probabilistic model for information storage and organization in the brain. Psychological Review, 65(6), 386–408.</li>
<li>Novikoff, A. B. J. (1962). On convergence proofs on perceptrons. Symposium on the Mathematical Theory of Automata, 12, 615–622.</li>
<li>Minsky, M., &amp; Papert, S. (1969). Perceptrons. MIT Press.</li>
<li>Polanyi, M. (1966). The Tacit Dimension. University of Chicago Press.</li>
<li>Hendrycks, D., &amp; Gimpel, K. (2016). Gaussian Error Linear Units (GELUs). arXiv:1606.08415.</li>
<li>Ramachandran, P., Zoph, B., &amp; Le, Q. V. (2017). Searching for Activation Functions. arXiv:1710.05941.</li>
<li>더 읽기(ahnboat): <a href="https://adminmrobo.github.io/rulebase_to_agent/1-3_deep_learning.html">보는 법을 배우는 기계</a> · <a href="https://adminmrobo.github.io/AI_Model_Review_Fruit_fly_special/1_fruitfly_brain_deep_learning.html">초파리 특별편 1 — 뇌 탐사</a> · <a href="https://adminmrobo.github.io/neuron_reaction/01_activation.html">뉴런 반응 연구실 1부 — 활성화 함수</a> · <a href="https://adminmrobo.github.io/ml_project_lab/floors/f13_supervised_unsupervised_perceptron.html">ml_project_lab 13F 퍼셉트론</a></li>
</ol></div></section>'''
    body = (hero + quick + plain + story + castsec + mapsec + "".join(level(L) for L in LEVELS)
            + mission + aichk + like + quiz + summary + outro + refs)
    data = ("W01", {"fish": fish_rows(), "ko": {"Bream": "도미", "Roach": "로치", "Whitefish": "화이트피시", "Parkki": "파르키", "Perch": "농어", "Pike": "강꼬치", "Smelt": "빙어"},
                    "gen": GEN})
    js = (ROOT / "engine_w01.js").read_text(encoding="utf-8")
    nav = [("#map", "이번 주 지도"), ("#s5", "실습"), ("#mission", "출근 미션"), ("#quiz", "퀴즈")]
    return page(META, body, js, data, nav)

# ---------- 강의 슬라이드 지침서용 데이터 (lecture_kit.html) ----------
import re as _re
def _t(s): return _re.sub(r"\s+", " ", _re.sub(r"<[^>]+>", "", str(s)).replace("&lt;", "<").replace("&gt;", ">")).strip()
DEMO = {"rule": "머핀·푸들 그림 8장과 규칙 ①~④ 버튼. 규칙마다 틀린 사진이 빨간 테두리로 표시됨",
        "neuron": "x₁·x₂·w₁·w₂·b 슬라이더와 활성함수 선택. 가중합 u와 출력 y가 그림으로 바뀜",
        "act": "활성함수 7종 켜고 끄기, u 슬라이더로 같은 u에서의 값 비교",
        "train": "도미/강꼬치/농어 vs 나머지 선택, 한 마리씩·한 에포크·재생으로 직선이 움직이는 모습과 정확도 대 기준선",
        "gen": "다섯 가지로 나눈 학습용/시험용, 직선과 가장 가까운 물고기 거리, 시험에서 틀린 물고기 표시"}
WEIGHT = {1: 1.0, 2: 0.8, 3: 1.1, 4: 1.0, 5: 1.6, 6: 1.1}
def lecture_data():
    steps = []
    for L in LEVELS:
        q, opts, ans, exp, _ = L["check"]
        steps.append(dict(n=L["n"], title=L["title"], tag=L["tag"], open=_t(L["open"]), words=_t(L.get("words", "")),
                          fx=_t(L.get("fx", "")) + ((" / " + _t(L["fxsub"])) if L.get("fxsub") else ""),
                          why=_t(L["why"][2]), analogy=_t(L["why"][3]), tryit=_t(L.get("tryit", "")), field=_t(L["field"]),
                          talk=[[C.CAST[w][0], _t(t)] for w, m, t in L["talk"]],
                          demo=DEMO.get(L.get("panel"), ""), codes=[CELL[k][1] for k in L.get("codes", [])],
                          maps=[[f, m] for k in L.get("codes", []) for f, _, m in CELL[k][3]],
                          explain=[_t(x) for x in L["explain"]], limit=_t(L["limit"]),
                          check=dict(q=q, opts=opts, ans=ans, exp=exp), w=WEIGHT.get(L["n"], 1.0), anchor=f"s{L['n']}"))
    return dict(week=1, file="w01_why_deep_learning.html", notebook="notebooks/w01_perceptron.ipynb", zone="감각 ①",
                title="왜 딥러닝인가 — 규칙으로는 못 맞힌다", item=IT.ITEMS[1][1],
                three=["규칙으로는 못 맞히는 문제가 있고, 그래서 '연결의 세기를 데이터로 고치는' 뉴런이 나왔다",
                       "오늘 만드는 뉴런 하나(퍼셉트론)가 15주 동안 쌓을 모든 신경망의 벽돌이다",
                       "'규칙표로 할 일'과 '학습시킬 일'을 가르고, 학습 점수를 기준선과 시험용 데이터로 확인한다"],
                story="초파리와 주판봇이 폭주해 하루를 본뜬 가상인간 '하루봇 2'의 두뇌를 만들기 시작한다. 하루는 패닉, 박사는 큰 관심, 시아·모아는 선배가 한 명 더 생긴다며 기쁨, X1~X3는 얼굴 있는 새 NPC에 감동.",
                timeline="1943 뉴런 모형 → 1949 헵의 규칙 → 1958 퍼셉트론 → 1969 단층의 한계 → 1986 역전파 → 2012 딥러닝",
                cells=[[c[1], len(c[3])] for c in CW.CELLS],
                mission="X1의 어시장 선별 공장: 규칙표 vs 퍼셉트론 판단표(데이터·정확도·속도·설명·처음 보는 물고기). 도미 라인은 퍼셉트론 100%, 농어 라인은 52.2%로 기준선 64.8% 아래라 쓰면 안 됨. X3 스팸 필터 사례.",
                ai="AI 보고서 '농어 52.2%면 쓸 만, 에포크를 1,000으로' → 기준선 64.8%, 에포크를 늘려도 직선이 흔들릴 뿐, 직선으로 나뉘는 데이터인지 확인",
                like=["여러 입력을 모아 판단하고 입력마다 연결의 세기가 다르다. 기억은 규칙 문장이 아니라 세기에 남는다",
                      "진짜 뉴런은 전기 펄스·화학 신호·수천 개 연결. 퍼셉트론은 곱셈·덧셈·문턱 하나. δ 학습 규칙은 뇌에서 확인된 방식이 아님"],
                quiz=dict(q="w(t+1) = w(t) − η·δ·x 에서 물고기를 맞혔을 때(ŷ = y) 가중치는?", opts=["η만큼 늘어난다", "x 방향으로 조금 움직인다", "그대로다"], ans=2),
                next="직선 하나로 못 가르면? 뉴런을 두 개, 세 개 겹치면 어떻게 될까? (2주 다층 퍼셉트론과 역전파)",
                steps=steps)
