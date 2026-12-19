# -*- coding: utf-8 -*-
"""처음 화면 — 프롤로그, 식구, 두뇌 조립 현황, 15주 지도, 잇는 질문, 보는 법."""
from build import esc, av, say, talk, icon, hb2_svg, page, chimg
import data_common as C
import items as IT

META = dict(title="하루봇 2 · 두뇌 편 — 15주 딥러닝 기본서",
            desc="초파리와 주판봇이 폭주했다! 하루를 본뜬 가상인간의 두뇌를 뉴런 하나부터 GPT까지 15주 동안 조립하며 배우는 딥러닝 기본서. 식과 코드를 한 줄씩 맞대고, 물고기 데이터로 직접 실행합니다.",
            foot="데이터: Fish Market(물고기 7종 159마리), 항공 승객(1949~1960, 월별), 그 밖의 공개 데이터는 각 주차 페이지에 밝힙니다. 모든 글·그림·예제·코드는 이 시리즈를 위해 새로 썼습니다.")

PROLOGUE = [
 ("aba", "proud", "삐빅! 하루봇 1은 모니터 얼굴에 아이템만 달았지. 이번엔 <b>두뇌째로, 제일 크게, 한 번에</b> 만든다!"),
 ("fly", "doubt", "아니. <b>뉴런 하나부터.</b> 작게 시작해서 막힐 때만 키워. 내 뇌는 뉴런 14만 개로도 날고, 피하고, 기억해."),
 ("aba", "shock", "작게? 그럼 내가 크게 만들 테니 넌 작게 만들어. 누가 맞는지 보자!"),
 ("fly", "proud", "좋아. 둘이 같이 서버를 쓰자. 모델은… 하루로 하지."),
 ("haru", "shock", "네?! 제 얼굴로요? 제 성격까지요? <b>저한테 묻지도 않고요?!</b>"),
 ("dr", "spark", "흥미롭군. 사람의 두뇌를 숫자로 본뜬다… 이건 연구 주제다. 15주면 되겠어. 하루, 기록표를 펴 줘."),
 ("sia", "spark", "하루 선배가 한 명 더?! 저는 '시아판 하루'를 만들래요!"),
 ("moa", "smile", "그럼 저는 '모아판 하루'요. 중간고사, 기말고사 때 누가 더 좋은 선배를 만들었는지 겨뤄요."),
 ("x1", "spark", "새, 새 NPC가… 우리 같은 실루엣이 아니라 <b>얼굴이 있어…!</b>"),
 ("x2", "shock", "우리도 언젠가 얼굴이 생길까…"),
 ("x3", "smile", "일단 우리 공장이랑 회사에 출근시켜 보자. 일을 시켜 봐야 두뇌가 쓸 만한지 알지."),
]

BRIDGE = [
 ("1 → 2", "규칙 대신 뉴런 하나. 그런데 직선 하나로 못 가르면?"),
 ("2 → 3", "층을 쌓고 역전파로 고친다. 그런데 손으로 짜기 너무 번거로운데?"),
 ("3 → 4", "텐서와 자동 미분이 대신 계산한다. 그런데 왜 어떤 때는 학습이 안 되지?"),
 ("4 → 5", "알맞은 걸음과 시작점을 고른다. 그런데 새 물고기에서 틀리는데?"),
 ("5 → 6", "덜 외우게 만든다. 이제 표 말고 사진은?"),
 ("6 → 7", "필터로 훑는다. 실제로 조립한 첫 모델은?"),
 ("7 → 8", "중간 보스: 감각이 완성됐는지 시아판·모아판 하루가 겨룬다."),
 ("8 → 9", "숫자 사진 말고 진짜 사진은? → 깊게 쌓고, 남이 본 경험을 빌린다."),
 ("9 → 10", "불량품 사진에는 이름표가 없는데? → 요약해 기억하고 떠올린다."),
 ("10 → 11", "사진 한 장이 아니라 다음 달이 궁금한데? → 시간 속에서 기억한다."),
 ("11 → 12", "숫자 하나가 아니라 문장으로 답하려면? → 듣고 이해한 뒤 말한다."),
 ("12 → 13", "긴 문장의 앞부분을 잊고, 하나씩 읽어 느린데? → 모두가 서로를 한꺼번에 본다."),
 ("13 → 14", "이걸 아주 크게 키우면? → 다음 말을 예상하며 대화한다."),
 ("14 → 15", "크기만 하면 될까? 최종 보스: 하루봇 2가 혼자 하루 근무 — 그리고 사람과 무엇이 다른가."),
]

def build():
    cast = "".join(f'<li>{av(k, "smile")}<div><b>{esc(C.CAST[k][0])}</b><span>{esc(C.CAST[k][1])}</span></div></li>' for k in C.CAST_ORDER)
    cards = []
    for wk, fn, title, line, item, zone, live in C.WEEKS:
        boss = item is None
        spr = icon(item, "sm") if item else "⚔"
        head = f'<span class="wn">{spr} {wk}주 · {"보스전" if boss else zone}</span>'
        body = f'{head}<b>{esc(title)}</b><small>{esc(line)}</small>' + ("" if live else "<small>준비 중</small>")
        cls = "wk" + (" boss" if boss else "") + ("" if live else " soon")
        cards.append(f'<a class="{cls}" href="{fn}">{body}</a>' if live else f'<div class="{cls}">{body}</div>')
    sense = "".join(f'<li>{icon(n, "sm")} {IT.ITEMS[n][0]}주 {esc(IT.ITEMS[n][1])}</li>' for n in range(1, 8))
    cog = "".join(f'<li>{icon(n, "sm")} {IT.ITEMS[n][0]}주 {esc(IT.ITEMS[n][1])}</li>' for n in range(8, 14))
    body = f'''<header class="hero" id="hero"><div class="wrap two"><div>
<p class="kicker">딥러닝 기본서 · 15주 · 하루봇 시리즈 2편</p>
<h1>하루봇 2 · 두뇌 편<br><small>초파리와 주판봇이 폭주했다 — 하루를 본뜬 가상인간의 두뇌 만들기</small></h1>
<p class="lead">뉴런 한 개에서 시작해 눈(CNN), 기억(RNN·LSTM), 말(인코더-디코더), 주의(트랜스포머), 대화(GPT)까지. 주마다 두뇌 부품을 하나씩 장착하며 딥러닝을 처음부터 배웁니다.</p>
<p class="note">모든 단계에 <b>식 ↔ 코드 대응표</b>가 있습니다. 식의 기호 하나가 코드 몇 번째 줄인지 짝지어 보여 주고, 그 코드는 실제로 돌린 결과와 함께 둡니다.</p>
<p><a class="btn" href="w01_why_deep_learning.html">1주부터 시작 ▶</a> <a class="btn ghost" href="#weeks">15주 지도</a> <a class="btn ghost" href="data/fish_market_full.csv">물고기 데이터 받기</a></p></div>
<div class="center" id="brain">{hb2_svg("live", "shock", "big")}
<p class="lvline"><b class="hb-lv">Lv.1</b> · 부품 <b class="hb-cnt">0</b>/13 · 하루 패닉 <span class="panicbar"><i style="width:100%"></i></span><b class="hb-panic">100%</b></p>
<p class="cap">하루의 얼굴이 나오는 모니터와 픽셀 두뇌. 위쪽 <b>감각</b> 영역 7자리(1~7주), 아래쪽 <b>인지</b> 영역 6자리(9~14주). 주마다 퀴즈를 맞히면 부품이 장착되고, 하루의 패닉 게이지가 내려갑니다. 장착 상태는 이 브라우저에 저장됩니다.</p>
<button type="button" class="btn ghost hb-reset">부품 모두 빼고 처음부터</button></div></div>{chimg("cover", "하루봇 2 · 두뇌 편 표지 — 연구소 식구 그림")}</header>
<section id="motion" class="motionsec"><div class="wrap"><div class="mcardboard"></div></div></section>
<section id="plain" class="band"><div class="wrap"><h2>처음 오신 분께 — 이 책을 3줄로</h2>
<ol class="three"><li><b>무엇을</b> 딥러닝의 핵심 모델(퍼셉트론 → 다층 신경망 → CNN → 오토인코더·GAN → RNN·LSTM → 트랜스포머 → GPT)을 15주에 걸쳐 원리·수식·코드로 익힙니다.</li>
<li><b>왜 이 순서인가</b> 전반부(1~7주)는 <b>감각 — 어떻게 알아보는가</b>, 후반부(9~14주)는 <b>인지 — 알아본 것으로 기억하고, 떠올리고, 말하는가</b>입니다. 앞 주의 한계가 다음 주의 질문이 됩니다.</li>
<li><b>업무에서는</b> 매주 X1의 어시장 선별 공장(그리고 X2 금융·보안, X3 서비스·미디어)에 '출근 미션'이 있습니다. 언제 이 기술을 쓰고 언제 쓰지 말지를 데이터 양·비용·속도·설명 가능성으로 판단합니다.</li></ol>
<p class="nocode">코드와 수식을 몰라도 시작할 수 있습니다. 단계마다 '말로 쓴 식'이 먼저 나오고, 어려운 기호는 조수 하루가 대신 물어봅니다. 숫자는 실험 패널에서 직접 움직여 봅니다.</p></div></section>
<section id="prologue"><div class="wrap"><h2>프롤로그 — 하루봇 1이 끝난 다음 날</h2><div class="dialog">{talk(PROLOGUE)}</div>
<p class="note">하루봇 1편: <a href="https://adminmrobo.github.io/agentic_ai_crash_guide/">AI 에이전트 공식 속성 가이드</a> — 하루의 얼굴이 나오는 모니터에 아이템 13개를 장착한 챗봇 이야기.</p></div></section>
<section id="cast" class="band"><div class="wrap"><h2>등장인물</h2><ul class="cast">{cast}</ul></div></section>
<section id="bigpic"><div class="wrap"><h2>큰 그림 — 감각에서 인지로</h2><div class="mapw">
<div class="mapcol"><h3>전반부 · 감각 (1~7주)</h3><p>어떻게 알아보는가 — 뉴런 하나에서 눈까지</p><ul class="bridge" style="list-style:none;padding:0">{sense}</ul></div>
<div class="maparrow">→</div>
<div class="mapcol"><h3>후반부 · 인지 (9~14주)</h3><p>알아본 것으로 기억하고, 떠올리고, 말하고, 대화한다</p><ul class="bridge" style="list-style:none;padding:0">{cog}</ul></div></div>
<p class="note">8주 중간 보스(첫 출근 시험)와 15주 최종 보스(혼자 하루 근무)에서는 시아판 하루와 모아판 하루가 겨룹니다. 퀴즈를 먼저 풀고, 두 사람의 실습 코드에서 함정을 찾아 고치고, 평가단(X1~X3, 단장 주판봇)의 채점을 숫자로 확인합니다.</p></div></section>
<section id="weeks" class="band"><div class="wrap"><h2>15주 지도</h2><div class="weekcards">{"".join(cards)}</div></div></section>
<section id="bridge"><div class="wrap"><h2>앞에서 막힌 것 → 다음 질문</h2><ol class="bridge">{"".join(f"<li><b>{a}</b> {esc(b)}</li>" for a, b in BRIDGE)}</ol></div></section>
<section id="how" class="band"><div class="wrap"><h2>보는 법</h2><ol class="three">
<li><b>빠른 길과 전체 길</b> 주차 페이지 맨 위에 핵심만 따라가는 빠른 길과, 모든 단계와 노트북 실습까지 하는 전체 길을 안내합니다.</li>
<li><b>강의하시는 분께</b> 상단의 <a href="lecture_kit.html">강의 슬라이드 지침서</a>에서 주차와 강의 시간을 고르면, 그 시간에 맞춘 슬라이드 제작 지침서(마크다운)를 만들어 드립니다.</li>
<li><b>식 ↔ 코드</b> 파란 상자가 식과 코드의 짝입니다. 표의 '줄' 번호와 코드 왼쪽 번호를 맞춰 보세요. 아래 회색 상자는 실제 실행 결과입니다.</li>
<li><b>Colab에서 실행</b> 주차마다 <code>notebooks/</code> 폴더의 노트북을 Colab에 올리면, 데이터를 GitHub에서 바로 읽어 같은 숫자가 나옵니다.</li>
<li><b>숫자 읽는 법</b> 정확도는 늘 기준선(아무것도 배우지 않고 많은 쪽만 답하기)과 함께, 그리고 학습에 쓰지 않은 시험용 데이터에서 봅니다.</li>
<li><b>뇌 비유</b> 매주 '닮은 점 · 다른 점'을 함께 봅니다. 비유는 이해를 여는 문일 뿐, 판정은 숫자로 합니다.</li></ol></div></section>'''
    return page(META, body, "", None, [("#prologue", "프롤로그"), ("#weeks", "15주 지도"), ("w01_why_deep_learning.html", "1주"), ("w02_mlp_backprop.html", "2주"), ("w03_tensor_framework.html", "3주"), ("w04_gradient_descent.html", "4주"), ("w05_optimizer_regularization.html", "5주"), ("w06_convolution.html", "6주"), ("w07_lenet5.html", "7주"), ("w08_midterm_boss.html", "8주"), ("w09_cnn_family_transfer.html", "9주"), ("w10_autoencoder_gan.html", "10주"), ("w11_rnn_lstm_gru.html", "11주"), ("w12_pytorch_text_seq2seq.html", "12주"), ("w13_transformer.html", "13주"), ("w14_gpt_chatgpt.html", "14주"), ("w15_final_boss.html", "15주")])
