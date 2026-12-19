**[한국어](#ko) · [English](#en) · [中文](#zh) · [日本語](#ja) · [Oʻzbekcha](#uz) · [Русский](#ru) · [Tiếng Việt](#vi)**

---

<a id="ko"></a>

**[한국어](#ko) · [English](#en) · [中文](#zh) · [日本語](#ja) · [Oʻzbekcha](#uz) · [Русский](#ru) · [Tiếng Việt](#vi)**

---

<a id="ko"></a>

# 하루봇 2 · 두뇌 편 — 15주 딥러닝 기본서

초파리 연구원과 주판봇이 폭주했습니다. 조수 하루를 본뜬 가상인간 **하루봇 2**의 두뇌를 만들겠답니다. 하루는 패닉에 빠졌고, 박사는 "이건 연구 주제다"라며 눈을 반짝입니다. 인턴 시아·모아는 하루 선배가 한 명 더 생긴다고 신났고, 실루엣 X1·X2·X3는 얼굴 있는 새 NPC에 감동했습니다.

이 책은 그 두뇌를 **뉴런 한 개부터 GPT까지** 15주 동안 조립하며 딥러닝을 처음부터 배우는 인터랙티브 웹 교재입니다. 설치할 것 없이 브라우저에서 버튼을 누르면 그림과 숫자가 함께 바뀝니다.

- **보기** https://adminmrobo.github.io/deep_learning_class_lab/
- **전편** [하루봇 1 · AI 에이전트 공식 속성 가이드](https://adminmrobo.github.io/agentic_ai_crash_guide/)
- **저자** 안상선 ((주)M-Robo 대표) · [소개](https://adminmrobo.github.io/who_am_i/who_am_i.html) · [www.ahnboat.xyz](https://www.ahnboat.xyz)
- **라이선스** 글과 코드 CC BY-NC 4.0 (캐릭터 그림 제외)

## 언어

이 시리즈는 한국어 원본과 외국어판 6개로 볼 수 있다.

- 고르는 방법: 화면 최상단 메뉴의 🌐 언어 선택 상자나 오른쪽 아래 🌐 배너에서 고른다. 고른 언어는 브라우저에 기억된다.
- 자동 전환: 한국어 페이지에 처음 들어오면, 브라우저 언어가 지원 언어일 때 그 언어판으로 옮겨 간다. 번역판 주소로 들어오면 그대로 연다.
- 주소 끝에 `?lang=en`처럼 붙이면 그 언어로 바로 연다.
- 언어판 파일은 `이름.언어코드.html` 꼴이다.

<!-- i18n:langtable -->
| 언어 | 파일 이름 | 바로 보기 |
|---|---|---|
| 한국어 | `index.html` | [바로 보기](https://adminmrobo.github.io/deep_learning_class_lab/index.html) |
| English | `index.en.html` | [바로 보기](https://adminmrobo.github.io/deep_learning_class_lab/index.en.html) |
| 中文 | `index.zh.html` | [바로 보기](https://adminmrobo.github.io/deep_learning_class_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [바로 보기](https://adminmrobo.github.io/deep_learning_class_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [바로 보기](https://adminmrobo.github.io/deep_learning_class_lab/index.uz.html) |
| Русский | `index.ru.html` | [바로 보기](https://adminmrobo.github.io/deep_learning_class_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [바로 보기](https://adminmrobo.github.io/deep_learning_class_lab/index.vi.html) |
<!-- /i18n:langtable -->

## 🚀 바로 시작하기

1. [처음 화면](https://adminmrobo.github.io/deep_learning_class_lab/)에서 프롤로그를 읽습니다.
2. [1주 · 왜 딥러닝인가](https://adminmrobo.github.io/deep_learning_class_lab/w01_why_deep_learning.html)로 들어갑니다. 바쁘면 맨 위의 **빠른 길**만 따라가도 됩니다.
3. 주마다 끝의 퀴즈를 맞히면 하루봇 2에 두뇌 부품이 장착되고, 하루의 패닉 게이지가 내려갑니다.

## 이 책의 약속 — 식 ↔ 코드

모든 단계에 **식 ↔ 코드 대응표**가 있습니다. 수식의 기호 하나가 코드 몇 번째 줄인지 짝지어 보여 주고, 그 코드는 노트북에서 실제로 돌린 결과와 함께 둡니다. 페이지의 숫자는 모두 실행 결과입니다.

## 🗺 15주 목차

전반부(1~7주)는 **감각 — 어떻게 알아보는가**, 후반부(9~14주)는 **인지 — 알아본 것으로 기억하고, 떠올리고, 말하는가**입니다. 앞 주의 한계가 다음 주의 질문이 됩니다.

| 주 | 제목 | 두뇌 부품 | 상태 |
|---|---|---|---|
| 1 | [왜 딥러닝인가 — 규칙으로는 못 맞힌다](w01_why_deep_learning.html) | 첫 뉴런 씨앗 | 공개 |
| 2 | [직선 하나로는 부족하다 — 다층 퍼셉트론과 역전파](w02_mlp_backprop.html) | 은닉층 회로판 | 공개 |
| 3 | [도구를 손에 쥔다 — 텐서와 프레임워크](w03_tensor_framework.html) | 텐서 작업대 | 공개 |
| 4 | [내려가는 길을 고른다 — 경사하강법·학습률·초기화](w04_gradient_descent.html) | 학습 속도 다이얼 | 공개 |
| 5 | [덜 외우고 더 맞힌다 — 최적화기와 규제](w05_optimizer_regularization.html) | 가지치기 가위 | 공개 |
| 6 | [훑어보는 필터 — 합성곱과 풀링](w06_convolution.html) | 겹눈 렌즈 | 공개 |
| 7 | [첫 CNN — LeNet-5](w07_lenet5.html) | 숫자 읽는 눈 칩 | 공개 |
| **8** | [**중간 보스 — 첫 출근 시험**](w08_midterm_boss.html) (시아판 vs 모아판 하루) · [정답·배점](answers.html) | — | 공개 |
| 9 | [경험을 빌려 본다 — CNN 계보와 전이학습](w09_cnn_family_transfer.html) | 경험 앨범 | 공개 |
| 10 | [요약해 기억하고 떠올린다 — 오토인코더와 GAN](w10_autoencoder_gan.html) | 꿈 프로젝터 | 공개 |
| 11 | [시간 속에서 기억하고 잊는다 — RNN·LSTM·GRU](w11_rnn_lstm_gru.html) | 시간 메모장과 지우개 | 공개 |
| 12 | [듣고 이해한 뒤 말한다 — 파이토치·텍스트·인코더-디코더](w12_pytorch_text_seq2seq.html) | 통역 헤드셋 | 공개 |
| 13 | [필요한 곳에 주의를 기울인다 — 트랜스포머 구조와 조립](w13_transformer.html) | 주의 스포트라이트 | 공개 |
| 14 | [다음 말을 예상하며 대화한다 — GPT에서 ChatGPT까지](w14_gpt_chatgpt.html) | 대화 엔진 | 공개 |
| **15** | [**최종 보스 — 혼자 하루 근무**](w15_final_boss.html) (시아판 vs 모아판 하루, 하루의 동의) · [정답·배점](answers_final.html) | — | 공개 |

## 👥 연구실 식구들

| 이름 | 이번 시리즈에서 |
|---|---|
| 박사 | 가상 하루 만들기에 누구보다 큰 관심. 개념을 풀고, 판정은 숫자로 |
| 조수(하루) | 자기를 본뜬 가상인간에 패닉. 그래도 실험을 직접 돌리고, 어려운 기호를 대신 물어봄 |
| 초파리 연구원 | 폭주 ① "뉴런 하나부터!" 기준선과 처음 보는 데이터로 확인, 매주 다음 주 질문 |
| 주판봇 | 폭주 ② "제일 크게, 한 번에!" 시험 주 평가단장 |
| 시아 · 모아 | 인턴. 각자 시아판·모아판 하루를 조립해 중간·기말에 겨룸 |
| X1 · X2 · X3 | 실루엣 엑스트라. 어시장 선별 공장(X1), 금융·보안(X2), 서비스·미디어(X3)의 출근 미션 의뢰인 |

## 🧑‍🏫 강의하시는 분께

웹페이지는 혼자 읽는 교재라 수업 시간을 정하지 않았습니다. [강의 슬라이드 지침서](https://adminmrobo.github.io/deep_learning_class_lab/lecture_kit.html)에서 주차·강의 시간(50~180분)·실습 비율·청중·만들 형식을 고르면, 그 시간에 맞춘 슬라이드 제작 지침서(마크다운)를 만들어 줍니다. 슬라이드 수, 구간별 시간표, 슬라이드마다 넣을 내용과 발표자 노트, 실습 진행표가 들어 있고, 시간이 짧아도 식 ↔ 코드 슬라이드는 빼지 않습니다.

## 💻 코드 실행 (Colab)

`notebooks/` 폴더의 노트북(예: `w01_perceptron.ipynb`)을 [Colab](https://colab.research.google.com/)에 올려 위에서부터 실행하세요. 데이터는 GitHub에서 바로 읽습니다. 페이지의 '실행 결과' 상자와 같은 숫자가 나와야 합니다.

## 📊 데이터

| 파일 | 내용 |
|---|---|
| `data/fish_market_full.csv` | 물고기 7종 159마리 — 종, 무게(g), 길이 세 가지(cm), 높이(cm), 너비(cm). 출처: [ml_project_lab](https://github.com/adminmrobo/ml_project_lab) |
| `data/airline_passengers.csv` | 1949~1960 월별 국제선 승객 수(천 명). 11주에서 씀 |

## 📁 폴더

```
index.html                  처음 화면 (프롤로그 · 식구 · 두뇌 조립 현황 · 15주 지도)
w01_why_deep_learning.html  1주
w02_mlp_backprop.html       2주
w03_tensor_framework.html   3주
w04_gradient_descent.html   4주
w05_optimizer_regularization.html   5주
w06_convolution.html   6주
w07_lenet5.html   7주
w08_midterm_boss.html   8주 중간 보스
answers.html   8주 교수용 정답·배점
w09_cnn_family_transfer.html   9주
w10_autoencoder_gan.html   10주
w11_rnn_lstm_gru.html   11주
w12_pytorch_text_seq2seq.html   12주
w13_transformer.html   13주
w14_gpt_chatgpt.html   14주
w15_final_boss.html    15주 기말
answers_final.html     기말 정답·배점(교수용)
lecture_kit.html            강의 슬라이드 지침서 만들기 (강의 시간 선택)
notebooks/                  주차별 실습 노트북 (실행 결과 포함)
data/                       공통 데이터
assets/avatar/              캐릭터 표정 그림
assets/img/                 공유 미리보기 등
src/                        빌드 코드 (build.py · page_*.py · code_w*.py · engine_w*.js · brain.js · style.css · items.py)
IMG_PROMPTS.md              그림 요청 지시문
```

다시 만들기: `cd src && python3 make_nb.py 01 && python3 build.py`

## 📄 라이선스 · 출처 표기

글과 코드는 [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/)입니다. 캐릭터 그림(박사, 조수 하루, 초파리 연구원, 주판봇, 인턴 시아·모아, X1·X2·X3)은 저작권자의 허락 없이 재사용할 수 없습니다.

출처 표기 예: 「하루봇 2 · 두뇌 편 — 15주 딥러닝 기본서」, 안상선((주)M-Robo), https://adminmrobo.github.io/deep_learning_class_lab/ , CC BY-NC 4.0

---

<a id="en"></a>

# Haru 2 · Brain Edition — Week 15 deep learning primer

Fruit Fly Researcher and AbaBot went wild. They say they will build the brain of **Haru 2**, a virtual human modeled on the assistant Haru. Haru panicked, and the Doctor sparkled, saying "this is a research topic." Intern Sia and Moa were excited that a senior Haru would be added, and the silhouettes X1, X2, and X3 were moved by the new NPC with a face.

This book is an interactive web textbook where you assemble that brain over 15 weeks, from **a single neuron to GPT**, and learn deep learning from scratch. Nothing to install: press buttons in the browser and the diagrams and numbers change together.

- **Visit** https://adminmrobo.github.io/deep_learning_class_lab/index.en.html
- **Previous volume** [Haru 1 · AI Agent Official Attribute Guide](https://adminmrobo.github.io/agentic_ai_crash_guide/)
- **Author** Ahn Sangsun (CEO, M-Robo Inc.) · [About](https://adminmrobo.github.io/who_am_i/who_am_i.html) · [www.ahnboat.xyz](https://www.ahnboat.xyz)
- **License** Text and code CC BY-NC 4.0 (character illustrations excluded)

## Language

This series is available in the Korean original and six foreign-language editions.

- How to choose: pick from the 🌐 language selector box in the top menu bar or the 🌐 banner at the bottom right. The chosen language is remembered by the browser.
- Automatic switching: when you first enter a Korean page, if your browser language is a supported one, you are moved to that language's edition. Opening a translated address opens it as is.
- Appending `?lang=en` to the address opens it directly in that language.
- Language edition files take the form `name.languagecode.html`.

<!-- i18n:langtable -->
| Language | File name | Go directly |
|---|---|---|
| 한국어 | `index.html` | [Go directly](https://adminmrobo.github.io/deep_learning_class_lab/index.html) |
| English | `index.en.html` | [Go directly](https://adminmrobo.github.io/deep_learning_class_lab/index.en.html) |
| 中文 | `index.zh.html` | [Go directly](https://adminmrobo.github.io/deep_learning_class_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Go directly](https://adminmrobo.github.io/deep_learning_class_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Go directly](https://adminmrobo.github.io/deep_learning_class_lab/index.uz.html) |
| Русский | `index.ru.html` | [Go directly](https://adminmrobo.github.io/deep_learning_class_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Go directly](https://adminmrobo.github.io/deep_learning_class_lab/index.vi.html) |
<!-- /i18n:langtable -->

## 🚀 Get started

1. Read the prologue on the [home screen](https://adminmrobo.github.io/deep_learning_class_lab/index.en.html).
2. Go into [Week 1 · Why deep learning](https://adminmrobo.github.io/deep_learning_class_lab/w01_why_deep_learning.en.html). If you're busy, just follow the **quick path** at the top.
3. Each week, solving the quiz at the end attaches a brain part to Haru 2 and lowers Haru's panic gauge.

## This book's promise — equation ↔ code

Every step has an **equation ↔ code correspondence table**. It pairs each symbol in the formula with the line number in the code, and the code is shown alongside the results actually run on the laptop. Every number on the page is an execution result.

## 🗺 15-week table of contents

The first half (Weeks 1–7) is **sensation — how we recognize**, and the second half (Weeks 9–14) is **cognition — whether we remember, recall, and speak with what we recognized**. A limit of the previous week becomes the question of the next.

| Week | Title | Brain part | Status |
|---|---|---|---|
| 1 | [Why deep learning — rules can't get it right](w01_why_deep_learning.en.html) | First neuron seed | Open |
| 2 | [One line isn't enough — multilayer perceptron and backpropagation](w02_mlp_backprop.en.html) | Hidden-layer circuit board | Open |
| 3 | [Get the tools in hand — tensors and frameworks](w03_tensor_framework.en.html) | Tensor workbench | Open |
| 4 | [Choose the way down — gradient descent, learning rate, initialization](w04_gradient_descent.en.html) | Learning-rate dial | Open |
| 5 | [Memorize less, hit more — optimizers and regularization](w05_optimizer_regularization.en.html) | Pruning shears | Open |
| 6 | [Scanning filters — convolution and pooling](w06_convolution.en.html) | Compound eye lens | Open |
| 7 | [First CNN — LeNet-5](w07_lenet5.en.html) | digit-reading eye chip | Open |
| **8** | [**Midterm boss — first day of work exam**](w08_midterm_boss.en.html) (Sia's version vs Moa's version Haru) · [Answers and scoring](answers.en.html) | — | Open |
| 9 | [Borrowing experience — CNN lineage and transfer learning](w09_cnn_family_transfer.en.html) | Experience album | Open |
| 10 | [Remember and recall by summarizing — autoencoders and GANs](w10_autoencoder_gan.en.html) | Dream projector | Open |
| 11 | [Remember and forget over time — RNN, LSTM, GRU](w11_rnn_lstm_gru.en.html) | Time notepad and eraser | Open |
| 12 | [Listen, understand, then speak — PyTorch, text, encoder-decoder](w12_pytorch_text_seq2seq.en.html) | Interpreter headset | Open |
| 13 | [Pay attention where needed — transformer structure and assembly](w13_transformer.en.html) | Attention spotlight | Open |
| 14 | [Converse by anticipating the next word — from GPT to ChatGPT](w14_gpt_chatgpt.en.html) | Conversation engine | Open |
| **15** | [**Final boss — working a day alone**](w15_final_boss.en.html) (Sia's version vs Moa's version Haru, Haru's consent) · [Answers and scoring](answers_final.en.html) | — | Open |

## 👥 Lab members

| Name | In this series |
|---|---|
| Doctor | Most interested in making a virtual Haru. Explains concepts and judges with numbers |
| Assistant (Haru) | Panics at being modeled as a virtual human. Still runs experiments herself and asks about hard symbols on everyone's behalf |
| Fruit Fly Researcher | Wild ① "Start from a single neuron!" Checks with baselines and unseen data, asks next week's question each week |
| AbaBot | Wild ② "Biggest, all at once!" Chief of the evaluation panel in exam weeks |
| Sia · Moa | Interns. Each assembles a Haru of Sia's version or Moa's version and they compete in the midterm and final |
| X1 · X2 · X3 | Silhouette extras. Clients for the first-day-of-work missions at a fish auction selection plant (X1), finance and security (X2), and service and media (X3) |

## 🧑‍🏫 To instructors

The web pages are textbooks for solo reading, so no class time is set. Choose the week, lesson length (50–180 minutes), practice ratio, audience, and output format on the [lecture slide guide](https://adminmrobo.github.io/deep_learning_class_lab/lecture_kit.en.html), and it will produce a slide-making guide (Markdown) fitted to that time. It includes the number of slides, a timetable by section, content and presenter notes for each slide, and a practice progression chart; even when time is short, equation ↔ code slides are not dropped.

## 💻 Running code (Colab)

Upload the notebooks in the `notebooks/` folder (e.g., `w01_perceptron.ipynb`) to [Colab](https://colab.research.google.com/) and run them from the top. Data is read directly from GitHub. The same numbers as the 'execution result' box on the page should appear.

## 📊 Data

| Files | Content |
|---|---|
| `data/fish_market_full.csv` | 159 fish of 7 species — species, weight (g), three lengths (cm), height (cm), width (cm). Source: [ml_project_lab](https://github.com/adminmrobo/ml_project_lab) |
| `data/airline_passengers.csv` | Monthly international airline passenger counts from 1949–1960 (thousands). Used in Week 11 |

## 📁 Folders

```
index.html                  처음 화면 (프롤로그 · 식구 · 두뇌 조립 현황 · 15주 지도)
w01_why_deep_learning.html  1주
w02_mlp_backprop.html       2주
w03_tensor_framework.html   3주
w04_gradient_descent.html   4주
w05_optimizer_regularization.html   5주
w06_convolution.html   6주
w07_lenet5.html   7주
w08_midterm_boss.html   8주 중간 보스
answers.html   8주 교수용 정답·배점
w09_cnn_family_transfer.html   9주
w10_autoencoder_gan.html   10주
w11_rnn_lstm_gru.html   11주
w12_pytorch_text_seq2seq.html   12주
w13_transformer.html   13주
w14_gpt_chatgpt.html   14주
w15_final_boss.html    15주 기말
answers_final.html     기말 정답·배점(교수용)
lecture_kit.html            강의 슬라이드 지침서 만들기 (강의 시간 선택)
notebooks/                  주차별 실습 노트북 (실행 결과 포함)
data/                       공통 데이터
assets/avatar/              캐릭터 표정 그림
assets/img/                 공유 미리보기 등
src/                        빌드 코드 (build.py · page_*.py · code_w*.py · engine_w*.js · brain.js · style.css · items.py)
IMG_PROMPTS.md              그림 요청 지시문
```

To rebuild: `cd src && python3 make_nb.py 01 && python3 build.py`

## 📄 License · attribution

Text and code are [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/deed.en). The character illustrations (Doctor, Assistant Haru, Fruit Fly Researcher, AbaBot, Interns Sia and Moa, X1·X2·X3) may not be reused without permission from the copyright holder.

Attribution example: 「Haru Bot 2 · Brain Edition — 15-Week Deep Learning Basics」, Ahn Sangsun ((Ltd.) M-Robo), https://adminmrobo.github.io/deep_learning_class_lab/index.en.html , CC BY-NC 4.0

---

<a id="zh"></a>

# 哈鲁Bot 2 · 大脑篇 — 15周深度学习基础教材

果蝇研究员和算盘宝发狂了。他们说要为模仿助手 Haru 的 **Haru2** 造一个大脑。Haru 陷入恐慌，博士则两眼放光地说“这是研究课题”。实习生西娅、茉雅为多了一位 Haru 前辈而兴奋，剪影 X1、X2、X3 则为有脸的新 NPC 感动。

本书带你用 15 周时间，从**一个神经元到 GPT**，一步步组装这个大脑，从零学习深度学习的交互式网页教材。无需安装，在浏览器里点按钮，图形和数字会一起变化。

- **访问** https://adminmrobo.github.io/deep_learning_class_lab/index.zh.html
- **前篇** [Haru1 · AI 代理官方属性指南](https://adminmrobo.github.io/agentic_ai_crash_guide/)
- **作者** Ahn Sangsun（(株)M-Robo CEO） · [简介](https://adminmrobo.github.io/who_am_i/who_am_i.html) · [www.ahnboat.xyz](https://www.ahnboat.xyz)
- **许可** 文字与代码 CC BY-NC 4.0（不含角色插画）

## 语言

本系列提供韩文原版和6个外文译本。

- 选择方法：在页面最上方菜单的 🌐 语言选择框，或右下角 🌐 横幅中选择。所选语言会记存在浏览器中。
- 自动切换：首次访问韩文页面时，如果浏览器语言是支持的语言，会自动切换到该语言版本。通过译本地址访问则直接打开。
- 在网址末尾加上 `?lang=en` 之类即可直接以该语言打开。
- 语言版文件名格式为 `名称.语言代码.html`。

<!-- i18n:langtable -->
| 语言 | 文件名 | 直接打开 |
|---|---|---|
| 한국어 | `index.html` | [直接打开](https://adminmrobo.github.io/deep_learning_class_lab/index.html) |
| English | `index.en.html` | [直接打开](https://adminmrobo.github.io/deep_learning_class_lab/index.en.html) |
| 中文 | `index.zh.html` | [直接打开](https://adminmrobo.github.io/deep_learning_class_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [直接打开](https://adminmrobo.github.io/deep_learning_class_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [直接打开](https://adminmrobo.github.io/deep_learning_class_lab/index.uz.html) |
| Русский | `index.ru.html` | [直接打开](https://adminmrobo.github.io/deep_learning_class_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [直接打开](https://adminmrobo.github.io/deep_learning_class_lab/index.vi.html) |
<!-- /i18n:langtable -->

## 🚀 立即开始

1. 从 [首页](https://adminmrobo.github.io/deep_learning_class_lab/index.zh.html) 阅读序言。
2. 进入 [第1周 · 为什么是深度学习](https://adminmrobo.github.io/deep_learning_class_lab/w01_why_deep_learning.zh.html)。时间紧的话，只跟着最上方的 **快速路线** 走也可以。
3. 每周末尾答对测验，Haru2 就会装上一个大脑零件，Haru 的恐慌槽也会下降。

## 本书的约定 — 公式 ↔ 代码

每个步骤都有 **公式 ↔ 代码对照表**：把公式中的每个符号对应到代码的第几行，并附上在笔记本中实际运行的结果。页面上的数字全部都是运行结果。

## 🗺 15周目录

前半（第1~7周）是 **感觉——如何辨认**，后半（第9~14周）是 **认知——如何记住、回忆并表达所辨认的内容**。前一周的局限成为下一周的问题。

| 周 | 标题 | 大脑零件 | 状态 |
|---|---|---|---|
| 1 | [为什么是深度学习 — 规则算不出来](w01_why_deep_learning.zh.html) | 第一个神经元种子 | 公开 |
| 2 | [一条直线不够 — 多层感知机与反向传播](w02_mlp_backprop.zh.html) | 隐藏层电路板 | 公开 |
| 3 | [把工具握在手中 — 张量与框架](w03_tensor_framework.zh.html) | 张量工作台 | 公开 |
| 4 | [选择下降的路 — 梯度下降、学习率与初始化](w04_gradient_descent.zh.html) | 学习速度旋钮 | 公开 |
| 5 | [少背多对 — 优化器与正则化](w05_optimizer_regularization.zh.html) | 剪枝剪刀 | 公开 |
| 6 | [扫视的滤镜 — 卷积与池化](w06_convolution.zh.html) | 复眼镜头 | 公开 |
| 7 | [第一个 CNN — LeNet-5](w07_lenet5.zh.html) | 数字识别眼芯片 | 公开 |
| **8** | [**期中 Boss — 第一次上班考试**](w08_midterm_boss.zh.html)（西娅版 vs 茉雅版 Haru） · [答案·评分](answers.zh.html) | — | 公开 |
| 9 | [借用经验 — CNN 家族与迁移学习](w09_cnn_family_transfer.zh.html) | 经验相册 | 公开 |
| 10 | [概括后记住并回忆 — 自编码器与 GAN](w10_autoencoder_gan.zh.html) | 梦境投影仪 | 公开 |
| 11 | [在时间中记住与遗忘 — RNN·LSTM·GRU](w11_rnn_lstm_gru.zh.html) | 时间备忘录与橡皮擦 | 公开 |
| 12 | [听懂之后再说 — PyTorch、文本与编码器-解码器](w12_pytorch_text_seq2seq.zh.html) | 同声传译耳机 | 公开 |
| 13 | [在需要之处集中注意 — Transformer 结构与组装](w13_transformer.zh.html) | 注意力聚光灯 | 公开 |
| 14 | [边预测下一句边对话 — 从 GPT 到 ChatGPT](w14_gpt_chatgpt.zh.html) | 对话引擎 | 公开 |
| **15** | [**最终 Boss — 独自完成一天的工作**](w15_final_boss.zh.html)（西娅版 vs 茉雅版 Haru，Haru 的同意） · [答案·评分](answers_final.zh.html) | — | 公开 |

## 👥 实验室成员

| 名字 | 在本系列中 |
|---|---|
| 博士 | 对打造虚拟 Haru 最感兴趣。讲解概念，判定用数字 |
| 助手（哈鲁） | 因为自己被模仿成虚拟人而恐慌。但仍亲自运行实验，代为询问难懂的符号 |
| 果蝇研究员 | 发狂 ①“先从一个神经元开始！”用基准线和未见过的数据确认，每周提出下一周的问题 |
| 算盘宝 | 发狂 ②“要最大，一次到位！”测验周的评审团长 |
| 西娅 · 茉雅 | 实习生。各自组装西娅版、茉雅版 Haru，在期中期末对决 |
| X1 · X2 · X3 | 剪影群众演员。鱼市分拣工厂（X1）、金融安全（X2）、服务媒体（X3）的上班任务委托人 |

## 🧑‍🏫 致授课教师

网页是供独自阅读的教材，因此没有设定上课时间。在 [讲义幻灯片指南](https://adminmrobo.github.io/deep_learning_class_lab/lecture_kit.zh.html) 中选择周次、授课时长（50~180 分钟）、实践比例、听众和输出格式，即可生成按该时长定制的幻灯片制作指南（Markdown）。包含幻灯片数量、各部分时间表、每张幻灯片的内容与讲者备注、实践进度表；即使时间很短，公式 ↔ 代码幻灯片也不会省略。

## 💻 运行代码（Colab）

把 `notebooks/` 文件夹中的笔记本（例如 `w01_perceptron.ipynb`）上传到 [Colab](https://colab.research.google.com/)，从上到下运行即可。数据直接从 GitHub 读取。应得到与页面“运行结果”框中相同的数字。

## 📊 数据

| 文件 | 内容 |
|---|---|
| `data/fish_market_full.csv` | 7 种鱼 159 条 — 种类、重量(g)、三种长度(cm)、高度(cm)、宽度(cm)。出处：[ml_project_lab](https://github.com/adminmrobo/ml_project_lab) |
| `data/airline_passengers.csv` | 1949~1960 年每月国际航线乘客数（千人）。第11周使用 |

## 📁 文件夹

```
index.html                  처음 화면 (프롤로그 · 식구 · 두뇌 조립 현황 · 15주 지도)
w01_why_deep_learning.html  1주
w02_mlp_backprop.html       2주
w03_tensor_framework.html   3주
w04_gradient_descent.html   4주
w05_optimizer_regularization.html   5주
w06_convolution.html   6주
w07_lenet5.html   7주
w08_midterm_boss.html   8주 중간 보스
answers.html   8주 교수용 정답·배점
w09_cnn_family_transfer.html   9주
w10_autoencoder_gan.html   10주
w11_rnn_lstm_gru.html   11주
w12_pytorch_text_seq2seq.html   12주
w13_transformer.html   13주
w14_gpt_chatgpt.html   14주
w15_final_boss.html    15주 기말
answers_final.html     기말 정답·배점(교수용)
lecture_kit.html            강의 슬라이드 지침서 만들기 (강의 시간 선택)
notebooks/                  주차별 실습 노트북 (실행 결과 포함)
data/                       공통 데이터
assets/avatar/              캐릭터 표정 그림
assets/img/                 공유 미리보기 등
src/                        빌드 코드 (build.py · page_*.py · code_w*.py · engine_w*.js · brain.js · style.css · items.py)
IMG_PROMPTS.md              그림 요청 지시문
```

重新生成：`cd src && python3 make_nb.py 01 && python3 build.py`

## 📄 许可 · 署名

文字与代码遵循 [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/deed.zh-hans)。角色插画（博士、助手 Haru、果蝇研究员、算盘宝、实习生西娅·茉雅、X1·X2·X3）未经版权人许可不得再利用。

来源标注示例：「Haru Bot 2 · 大脑篇 — 15周深度学习入门书」，Ahn Sangsun（M-Robo 有限公司），https://adminmrobo.github.io/deep_learning_class_lab/index.zh.html ，CC BY-NC 4.0

---

<a id="ja"></a>

# ハル2 · 脳編 — 15週 ディープラーニング基本書

ショウジョウバエ研究員と主算ボットが暴走しました。助手ハルをまねた仮想人間 **ハル2** の脳を作るというのです。ハルはパニックに陥り、博士は「これは研究テーマだ」と目を輝かせています。インターンのシア・モアはハル先輩がもう一人増えると喜び、シルエットのX1・X2・X3は顔のある新しいNPCに感動しました。

この本はその脳を **ニューロン一つからGPTまで** 15週かけて組み立て、ディープラーニングを一から学ぶインタラクティブなウェブ教材です。インストールは不要で、ブラウザでボタンを押すと図と数字が一緒に変わります。

- **閲覧** https://adminmrobo.github.io/deep_learning_class_lab/index.ja.html
- **前編** [ハル1 · AIエージェント公式属性ガイド](https://adminmrobo.github.io/agentic_ai_crash_guide/)
- **著者** Ahn Sangsun（(株)M-Robo 代表） · [紹介](https://adminmrobo.github.io/who_am_i/who_am_i.html) · [www.ahnboat.xyz](https://www.ahnboat.xyz)
- **ライセンス** 文章とコードは CC BY-NC 4.0（キャラクターの絵を除く）

## 言語

このシリーズは韓国語の原本と外国語版6つで見ることができます。

- 選び方: 画面最上部のメニューの 🌐 言語選択ボックス、または右下の 🌐 バナーから選びます。選んだ言語はブラウザに記憶されます。
- 自動切り替え: 韓国語ページに初めて入ると、ブラウザの言語が対応言語の場合にその言語版へ移ります。翻訳版のアドレスで入った場合はそのまま開きます。
- アドレスの末尾に `?lang=en` のように付けると、その言語ですぐ開きます。
- 言語版のファイルは `名前.言語コード.html` の形です。

<!-- i18n:langtable -->
| 言語 | ファイル名 | すぐ見る |
|---|---|---|
| 한국어 | `index.html` | [すぐ見る](https://adminmrobo.github.io/deep_learning_class_lab/index.html) |
| English | `index.en.html` | [すぐ見る](https://adminmrobo.github.io/deep_learning_class_lab/index.en.html) |
| 中文 | `index.zh.html` | [すぐ見る](https://adminmrobo.github.io/deep_learning_class_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [すぐ見る](https://adminmrobo.github.io/deep_learning_class_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [すぐ見る](https://adminmrobo.github.io/deep_learning_class_lab/index.uz.html) |
| Русский | `index.ru.html` | [すぐ見る](https://adminmrobo.github.io/deep_learning_class_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [すぐ見る](https://adminmrobo.github.io/deep_learning_class_lab/index.vi.html) |
<!-- /i18n:langtable -->

## 🚀 すぐに始める

1. [最初の画面](https://adminmrobo.github.io/deep_learning_class_lab/index.ja.html)でプロローグを読みます。
2. [1週 · なぜディープラーニングか](https://adminmrobo.github.io/deep_learning_class_lab/w01_why_deep_learning.ja.html)に進みます。忙しければ、いちばん上の **近道** だけをたどってもかまいません。
3. 各週の終わりのクイズに正解すると、ハル2に脳の部品が取り付けられ、ハルのパニックゲージが下がります。

## この本の約束 — 式 ↔ コード

どのステップにも **式 ↔ コードの対応表** があります。数式の記号一つがコードの何行目に対応するかを結びつけて示し、そのコードはノートで実際に実行した結果とともに置いてあります。ページの数字はすべて実行結果です。

## 🗺 15週の目次

前半（1〜7週）は **感覚 — どうやって見分けるか**、後半（9〜14週）は **認知 — 見分けたものを覚え、思い出し、話すか** です。前の週の限界が次の週の問いになります。

| 週 | タイトル | 脳の部品 | 状態 |
|---|---|---|---|
| 1 | [なぜディープラーニングか — 規則では当てられない](w01_why_deep_learning.ja.html) | 最初のニューロンの種 | 公開 |
| 2 | [直線一本では足りない — 多層パーセプトロンと誤差逆伝播法](w02_mlp_backprop.ja.html) | 隠れ層の回路板 | 公開 |
| 3 | [道具を手にする — テンソルとフレームワーク](w03_tensor_framework.ja.html) | テンソルの作業台 | 公開 |
| 4 | [下る道を選ぶ — 勾配降下法・学習率・初期化](w04_gradient_descent.ja.html) | 学習速度のダイヤル | 公開 |
| 5 | [丸暗記せず、より当てる — オプティマイザと正則化](w05_optimizer_regularization.ja.html) | 枝刈りのハサミ | 公開 |
| 6 | [走査するフィルタ — 畳み込みとプーリング](w06_convolution.ja.html) | 複眼レンズ | 公開 |
| 7 | [最初のCNN — LeNet-5](w07_lenet5.ja.html) | 数字を読む目のチップ | 公開 |
| **8** | [**中間ボス — 初出勤の試験**](w08_midterm_boss.ja.html)（シア版 vs モア版のハル） · [正解・配点](answers.ja.html) | — | 公開 |
| 9 | [経験を借りる — CNNの系譜と転移学習](w09_cnn_family_transfer.ja.html) | 経験のアルバム | 公開 |
| 10 | [要約して覚え、思い出す — オートエンコーダとGAN](w10_autoencoder_gan.ja.html) | 夢のプロジェクター | 公開 |
| 11 | [時間の中で覚え、忘れる — RNN・LSTM・GRU](w11_rnn_lstm_gru.ja.html) | 時間メモ帳と消しゴム | 公開 |
| 12 | 聞いて理解してから話す — PyTorch・テキスト・エンコーダ-デコーダ](w12_pytorch_text_seq2seq.ja.html) | 通訳ヘッドセット | 公開 |
| 13 | 必要なところに注意を向ける — Transformerの構造と組み立て](w13_transformer.ja.html) | 注意のスポットライト | 公開 |
| 14 | 次の言葉を予想しながら会話する — GPTからChatGPTまで](w14_gpt_chatgpt.ja.html) | 会話エンジン | 公開 |
| **15** | [**最終ボス — ひとりでハル勤務**](w15_final_boss.ja.html)（シア版 vs モア版のハル、ハルの同意） · [正解・配点](answers_final.ja.html) | — | 公開 |

## 👥 研究室のみなさん

| 名前 | このシリーズでの役割 |
|---|---|
| 博士 | 仮想のハルを作ることに誰より関心。概念を解き、判定は数字で |
| 助手（ハル） | 自分をまねた仮想人間にパニック。それでも実験を自分で回し、難しい記号を代わりに尋ねる |
| ショウジョウバエ研究員 | 暴走① 「ニューロン一つから！」基準線と初めて見るデータで確かめ、毎週次週の問いを出す |
| 主算ボット | 暴走② 「いちばん大きく、一度に！」試験週の評価団長 |
| シア · モア | インターン。それぞれシア版・モア版のハルを組み立て、中間・期末で競う |
| X1 · X2 · X3 | シルエットのエキストラ。魚市場の選別工場（X1）、金融・セキュリティ（X2）、サービス・メディア（X3）の出勤ミションの依頼人 |

## 🧑‍🏫 講義をされる方へ

ウェブページは一人で読む教材なので、授業時間は決めていません。[講義スライド指針書](https://adminmrobo.github.io/deep_learning_class_lab/lecture_kit.ja.html)で週・講義時間（50〜180分）・実習の割合・聴衆・作りたい形式を選ぶと、その時間に合わせたスライド制作指針書（マークダウン）を作ります。スライド数、区間ごとの時間割、スライドごとに入れる内容と発表者ノート、実習の進行表が入っており、時間が短くても式 ↔ コードのスライドは省きません。

## 💻 コードの実行（Colab）

`notebooks/` フォルダのノート（例: `w01_perceptron.ipynb`）を [Colab](https://colab.research.google.com/) に上げ、上から順に実行してください。データはGitHubから直接読みます。ページの「実行結果」の箱と同じ数字が出るはずです。

## 📊 データ

| ファイル | 内容 |
|---|---|
| `data/fish_market_full.csv` | 魚7種159匹 — 種、重さ（g）、長さ三つ（cm）、高さ（cm）、幅（cm）。出典: [ml_project_lab](https://github.com/adminmrobo/ml_project_lab) |
| `data/airline_passengers.csv` | 1949〜1960年の月別国際線旅客数（千人）。11週で使用 |

## 📁 フォルダ

```
index.html                  처음 화면 (프롤로그 · 식구 · 두뇌 조립 현황 · 15주 지도)
w01_why_deep_learning.html  1주
w02_mlp_backprop.html       2주
w03_tensor_framework.html   3주
w04_gradient_descent.html   4주
w05_optimizer_regularization.html   5주
w06_convolution.html   6주
w07_lenet5.html   7주
w08_midterm_boss.html   8주 중간 보스
answers.html   8주 교수용 정답·배점
w09_cnn_family_transfer.html   9주
w10_autoencoder_gan.html   10주
w11_rnn_lstm_gru.html   11주
w12_pytorch_text_seq2seq.html   12주
w13_transformer.html   13주
w14_gpt_chatgpt.html   14주
w15_final_boss.html    15주 기말
answers_final.html     기말 정답·배점(교수용)
lecture_kit.html            강의 슬라이드 지침서 만들기 (강의 시간 선택)
notebooks/                  주차별 실습 노트북 (실행 결과 포함)
data/                       공통 데이터
assets/avatar/              캐릭터 표정 그림
assets/img/                 공유 미리보기 등
src/                        빌드 코드 (build.py · page_*.py · code_w*.py · engine_w*.js · brain.js · style.css · items.py)
IMG_PROMPTS.md              그림 요청 지시문
```

作り直し: `cd src && python3 make_nb.py 01 && python3 build.py`

## 📄 ライセンス · 出典表記

文章とコードは [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/deed.ja) です。キャラクターの絵（博士、助手ハル、ショウジョウバエ研究員、主算ボット、インターンのシア・モア、X1・X2・X3）は著作権者の許可なく再利用できません。

出典の表記例：「ハルボット 2 · 脳編 — 15週 ディープラーニング基本書」、Ahn Sangsun（(株)M-Robo）、https://adminmrobo.github.io/deep_learning_class_lab/index.ja.html 、CC BY-NC 4.0

---

<a id="uz"></a>

# Haru-2 · miya qismi — 15 haftalik chuqur o‘rganish asosiy darsligi

Meva pashshasi tadqiqotchisi va Xisobchi bot jinnilik qilishdi. Yordamchi Haruni andoza qilgan virtual odam **Haru-2** miyasini yasamoqchi bo‘lishdi. Haru vahimaga tushdi, Doktor “bu tadqiqot mavzusi” deb ko‘zlari yonib ketdi. Stajyorlar Sia va Moa Haru opasi yana bitta bo‘lishidan xursand bo‘lishdi, siluet X1, X2, X3 esa yuzli yangi NPC’lardan hayratga tushdi.

Bu kitob o‘sha miyani **bitta neyrondan GPT gacha** 15 hafta davomida yig‘ib, chuqur o‘rganishni noldan o‘rgatadigan interaktiv veb darslikdir. Hech narsa o‘rnatmasdan, brauzerda tugmani bossangiz rasm va raqamlar birga o‘zgaradi.

- **Ko‘rish** https://adminmrobo.github.io/deep_learning_class_lab/index.uz.html
- **Oldingi qism** [Haru-1 · AI agentining rasmiy xususiyatlar qo‘llanmasi](https://adminmrobo.github.io/agentic_ai_crash_guide/)
- **Muallif** Ahn Sangsun ((M-Robo MCHJ rahbari) · [Tanishuv](https://adminmrobo.github.io/who_am_i/who_am_i.html) · [www.ahnboat.xyz](https://www.ahnboat.xyz)
- **Litsenziya** Matn va kod CC BY-NC 4.0 (personaj rasmlari bundan mustasno)

## Til

Bu seriya koreys tilidagi asl nusxasi va 6 ta chet tili tarjimasi bilan o‘qiladi.

- Tanlash: sahifaning eng yuqori menyusidagi 🌐 til tanlash qutisi yoki pastki o‘ng burchakdagi 🌐 bannerdan tanlang. Tanlangan til brauzerda eslab qolinadi.
- Avtomatik o‘tish: koreyscha sahifaga birinchi marta kirganda, brauzer tili qo‘llab-quvvatlanadigan bo‘lsa, o‘sha tildagi nusxaga o‘tkaziladi. Tarjima manzili orqali kirilsa, shu sahifa ochiladi.
- Manzil oxiriga `?lang=en` kabi qo‘shsangiz, o‘sha tilda to‘g‘ridan-to‘g‘ri ochiladi.
- Tilli fayllar `nom.tilkodi.html` ko‘rinishida.

<!-- i18n:langtable -->
| Til | Fayl nomi | To‘g‘ridan-to‘g‘ri ochish |
|---|---|---|
| 한국어 | `index.html` | [Ochish](https://adminmrobo.github.io/deep_learning_class_lab/index.html) |
| English | `index.en.html` | [Ochish](https://adminmrobo.github.io/deep_learning_class_lab/index.en.html) |
| 中文 | `index.zh.html` | [Ochish](https://adminmrobo.github.io/deep_learning_class_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Ochish](https://adminmrobo.github.io/deep_learning_class_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Ochish](https://adminmrobo.github.io/deep_learning_class_lab/index.uz.html) |
| Русский | `index.ru.html` | [Ochish](https://adminmrobo.github.io/deep_learning_class_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Ochish](https://adminmrobo.github.io/deep_learning_class_lab/index.vi.html) |
<!-- /i18n:langtable -->

## 🚀 Darhol boshlash

1. [Bosh sahifada](https://adminmrobo.github.io/deep_learning_class_lab/index.uz.html) kirish qismini o‘qing.
2. [1-hafta · Nega chuqur o‘rganish](https://adminmrobo.github.io/deep_learning_class_lab/w01_why_deep_learning.uz.html) ga kiring. Vaqtingiz kam bo‘lsa, eng yuqoridagi **qisqa yo‘l**ni kuzatishingiz mumkin.
3. Har hafta oxiridagi testga to‘g‘ri javob bersangiz, Haru-2 ga miya qismi o‘rnatiladi va Haruning vahima o‘lchagichi pasayadi.

## Bu kitobning shartnomasi — formula ↔ kod

Har bir bosqichda **formula ↔ kod moslik jadvali** bor. Formuladagi har bir belgi kodning qaysi qatoriga mos kelishini ko‘rsatadi va o‘sha kod noutbukda haqiqatan ishga tushirilgan natija bilan birga beriladi. Sahifadagi raqamlarning hammasi ishga tushirish natijasidir.

## 🗺 15 haftalik mundarija

Birinchi yarmi (1–7-hafta) **sezgi — qanday tanish**, ikkinchi yarmi (9–14-hafta) **idrok — tanilgan narsani eslab qolish, eslash va gapirish** haqida. Oldingi haftaning cheklovi keyingi haftaning savoliga aylanadi.

| Hafta | Sarlavha | Miya qismi | Holat |
|---|---|---|---|
| 1 | [Nega chuqur o‘rganish — qoidalar bilan topib bo‘lmaydi](w01_why_deep_learning.uz.html) | Birinchi neyron urug‘i | Ochiq |
| 2 | [Bitta to‘g‘ri chiziq yetmaydi — ko‘p qatlamli perseptron va teskari tarqalish](w02_mlp_backprop.uz.html) | Yashirin qatlam platasi | Ochiq |
| 3 | [Vositani qo‘lga olish — tenzor va freymvork](w03_tensor_framework.uz.html) | Tenzor ish stoli | Ochiq |
| 4 | [Pastga tushish yo‘lini tanlash — gradiyent tushish, o‘rganish tezligi, initsializatsiya](w04_gradient_descent.uz.html) | O‘rganish tezligi tugmasi | Ochiq |
| 5 | [Kamroq yodlab ko‘proq topish — optimizator va muntazamlashtirish](w05_optimizer_regularization.uz.html) | Shoxlarni kesuvchi qaychi | Ochiq |
| 6 | [Ko‘zdan kechiruvchi filtr — konvolyutsiya va pooling](w06_convolution.uz.html) | Ko‘p ko‘zli linza | Ochiq |
| 7 | [Birinchi CNN — LeNet-5](w07_lenet5.uz.html) | Raqam o‘qiydigan ko‘z chip | Ochiq |
| **8** | [**O‘rta boss — birinchi ish kuni imtihoni**](w08_midterm_boss.uz.html) (Sia varianti vs Moa varianti Haru) · [Javoblar va ball](answers.uz.html) | — | Ochiq |
| 9 | [Tajribani qarz olish — CNN avlodlari va transfer o‘rganish](w09_cnn_family_transfer.uz.html) | Tajriba albomi | Ochiq |
| 10 | [Qisqartirib eslab qolish va eslash — avtoenkoder va GAN](w10_autoencoder_gan.uz.html) | Tush proyektori | Ochiq |
| 11 | [Vaqt ichida eslab qolish va unutish — RNN·LSTM·GRU](w11_rnn_lstm_gru.uz.html) | Vaqt daftari va oʻchirgich | Ochiq |
| 12 | [Eshitib tushunib keyin gapirish — PyTorch, matn, kodlovchi-dekoder](w12_pytorch_text_seq2seq.uz.html) | Tarjima quloqchini | Ochiq |
| 13 | [Kerakli joyga e’tibor qaratish — transformer tuzilishi va yig‘ish](w13_transformer.uz.html) | E’tibor projektori | Ochiq |
| 14 | [Keyingi so‘zni oldindan kutib suhbat — GPTdan ChatGPTgacha](w14_gpt_chatgpt.uz.html) | Suhbat dvigateli | Ochiq |
| **15** | [**Yakuniy boss — Haru bir o‘zi ish kuni**](w15_final_boss.uz.html) (Sia varianti vs Moa varianti Haru, Haruning roziligi) · [Javoblar va ball](answers_final.uz.html) | — | Ochiq |

## 👥 Laboratoriya oila a’zolari

| Ism | Bu seriyada |
|---|---|
| Doktor | Virtual Haru yasashga hammadan ko‘p qiziqadi. Tushunchalarni tushuntiradi, hukmni raqam bilan beradi |
| Yordamchi (Haru) | O‘zini andoza qilgan virtual odamdan vahimaga tushadi. Shunga qaramay tajribalarni o‘zi ishga tushiradi va murakkab belgilarni so‘rab turadi |
| Meva pashshasi tadqiqotchisi | Jinnilik ① “Avval bitta neyron!” Asos va yangi ma’lumot bilan tekshiradi, har hafta keyingi hafta savolini beradi |
| Xisobchi bot | Jinnilik ② “Eng katta, bir zarbada!” Test haftalarining baholash boshlig‘i |
| Sia · Moa | Stajyorlar. Har biri o‘z Sia va Moa Harusini yig‘ib o‘rta va yakuniy imtihonda bellashadi |
| X1 · X2 · X3 | Siluet statistlar. Baliq saralash zavodi (X1), moliya va xavfsizlik (X2), xizmat va media (X3) mijozlari ish kuni topshiriqlarini beradi |

## 🧑‍🏫 Ma’ruzachiga

Veb sahifa mustaqil o‘qiladigan darslik bo‘lgani uchun dars vaqtini belgilamadik. [Ma’ruza slaydi ko‘rsatmasi](https://adminmrobo.github.io/deep_learning_class_lab/lecture_kit.uz.html) sahifasida hafta, ma’ruza vaqti (50–180 daqiqa), amaliyot ulushi, tinglovchilar va yaratiladigan shaklni tanlasangiz, shu vaqtga moslangan slayd tuzish ko‘rsatmasi (markdown) yaratiladi. Slaydlar soni, bosqichlar bo‘yicha vaqt jadvali, har bir slaydga kiradigan mazmun va ma’ruzachi izohlari, amaliyot jadvali bo‘ladi. Vaqt qisqa bo‘lsa ham formula ↔ kod slaydlari olib tashlanmaydi.

## 💻 Kodni ishga tushirish (Colab)

`notebooks/` papkasidagi noutbukni (masalan, `w01_perceptron.ipynb`) [Colab](https://colab.research.google.com/) ga yuklab, tepadan boshlab ishga tushiring. Ma’lumot GitHubdan to‘g‘ridan-to‘g‘ri o‘qiladi. Sahifadagi “Ishga tushirish natijasi” qutisidagi bilan bir xil raqamlar chiqishi kerak.

## 📊 Ma’lumotlar

| Fayllar | Mazmun |
|---|---|
| `data/fish_market_full.csv` | 7 turdagi 159 ta baliq — tur, og‘irlik (g), uzunlik uchta (sm), balandlik (sm), kenglik (sm). Manba: [ml_project_lab](https://github.com/adminmrobo/ml_project_lab) |
| `data/airline_passengers.csv` | 1949–1960 yillardagi oylik xalqaro reys yo‘lovchilari soni (ming kishi). 11-haftada ishlatiladi |

## 📁 Papkalar

```
index.html                  처음 화면 (프롤로그 · 식구 · 두뇌 조립 현황 · 15주 지도)
w01_why_deep_learning.html  1주
w02_mlp_backprop.html       2주
w03_tensor_framework.html   3주
w04_gradient_descent.html   4주
w05_optimizer_regularization.html   5주
w06_convolution.html   6주
w07_lenet5.html   7주
w08_midterm_boss.html   8주 중간 보스
answers.html   8주 교수용 정답·배점
w09_cnn_family_transfer.html   9주
w10_autoencoder_gan.html   10주
w11_rnn_lstm_gru.html   11주
w12_pytorch_text_seq2seq.html   12주
w13_transformer.html   13주
w14_gpt_chatgpt.html   14주
w15_final_boss.html    15주 기말
answers_final.html     기말 정답·배점(교수용)
lecture_kit.html            강의 슬라이드 지침서 만들기 (강의 시간 선택)
notebooks/                  주차별 실습 노트북 (실행 결과 포함)
data/                       공통 데이터
assets/avatar/              캐릭터 표정 그림
assets/img/                 공유 미리보기 등
src/                        빌드 코드 (build.py · page_*.py · code_w*.py · engine_w*.js · brain.js · style.css · items.py)
IMG_PROMPTS.md              그림 요청 지시문
```

Qayta yaratish: `cd src && python3 make_nb.py 01 && python3 build.py`

## 📄 Litsenziya · manba ko‘rsatish

Matn va kod [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/deed.en) asosida. Personaj rasmlari (Doktor, Yordamchi Haru, Meva pashshasi tadqiqotchisi, Xisobchi bot, stajyorlar Sia va Moa, X1·X2·X3) mualliflik huquqi egasining ruxsatisiz qayta ishlatilishi mumkin emas.

Manba koʻrsatish namunasi: «HaruBot 2 · Miya qismi — 15 haftalik chuqur oʻrganish asosiy qoʻllanma», Ahn Sangsun ((Ltd.) M-Robo), https://adminmrobo.github.io/deep_learning_class_lab/index.uz.html , CC BY-NC 4.0

---

<a id="ru"></a>

# Хару-2 · мозг — базовый учебник по глубокому обучению, 15 недель

Исследователь-дрозофила и АбаБот сошли с ума. Они хотят создать мозг виртуального человека **Хару-2** по образцу ассистента Хару. Хару в панике, Доктор говорит «это тема для исследования» и блестит глазами. Стажёрки Сия и Моа в восторге, что у них появился старший коллега Хару, а силуэты X1, X2 и X3 растроганы новыми NPC с лицами.

Эта книга — интерактивный веб-учебник: за 15 недель шаг за шагом собираем этот мозг, от **одного нейрона до GPT**, и учим глубокое обучение с нуля. Ничего устанавливать не нужно: нажимаете кнопки в браузере, и рисунки и числа меняются вместе.

- **Открыть** https://adminmrobo.github.io/deep_learning_class_lab/index.ru.html
- **Предыдущая часть** [Хару-1 · официальный гид по свойствам ИИ-агентов](https://adminmrobo.github.io/agentic_ai_crash_guide/)
- **Автор** Ан Сансон (генеральный директор M-Robo) · [О себе](https://adminmrobo.github.io/who_am_i/who_am_i.html) · [www.ahnboat.xyz](https://www.ahnboat.xyz)
- **Лицензия** тексты и код CC BY-NC 4.0 (кроме изображений персонажей)

## Языки

Эту серию можно читать на корейском оригинале и на шести иностранных переводах.

- Как выбрать: в верхнем меню выберите поле 🌐 Язык или баннер 🌐 в правом нижнем углу. Выбранный язык запоминается в браузере.
- Автоматический переход: при первом заходе на корейскую страницу, если язык браузера поддерживается, вас перенаправит на перевод. Если вы открыли адрес перевода, он откроется как есть.
- Чтобы сразу открыть нужный язык, добавьте в конец адреса что-то вроде `?lang=en`.
- Файлы переводов называются `имя.код_языка.html`.

<!-- i18n:langtable -->
| Языки | Имя файла | Открыть |
|---|---|---|
| 한국어 | `index.html` | [Открыть](https://adminmrobo.github.io/deep_learning_class_lab/index.html) |
| English | `index.en.html` | [Открыть](https://adminmrobo.github.io/deep_learning_class_lab/index.en.html) |
| 中文 | `index.zh.html` | [Открыть](https://adminmrobo.github.io/deep_learning_class_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Открыть](https://adminmrobo.github.io/deep_learning_class_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Открыть](https://adminmrobo.github.io/deep_learning_class_lab/index.uz.html) |
| Русский | `index.ru.html` | [Открыть](https://adminmrobo.github.io/deep_learning_class_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Открыть](https://adminmrobo.github.io/deep_learning_class_lab/index.vi.html) |
<!-- /i18n:langtable -->

## 🚀 Быстрый старт

1. Начните с [главной страницы](https://adminmrobo.github.io/deep_learning_class_lab/index.ru.html) и прочитайте пролог.
2. Затем перейдите к [Неделя 1 · Зачем глубокое обучение](https://adminmrobo.github.io/deep_learning_class_lab/w01_why_deep_learning.ru.html). Если времени мало, достаточно пройти **короткий путь** в самом верху.
3. Каждая неделя заканчивается викториной. Правильный ответ ставит на Хару-2 деталь мозга, и паника Хару снижается.

## Правило этой книги — формула ↔ код

На каждом шаге есть **таблица соответствия формула ↔ код**. Она показывает, какой символ формулы соответствует какой строке кода, а код дан вместе с результатом, полученным в ноутбуке. Все числа на страницах — результаты запусков.

## 🗺 Оглавление на 15 недель

Первая половина (недели 1–7) — **ощущение: как мы что-то распознаём**; вторая (недели 9–14) — **познание: запоминаем, вспоминаем и говорим ли то, что распознали**. Ограничение предыдущей недели становится вопросом следующей.

| Неделя | Название | Деталь мозга | Статус |
|---|---|---|---|
| 1 | [Зачем глубокое обучение — правила не угадают](w01_why_deep_learning.ru.html) | Зерно первого нейрона | Открыто |
| 2 | [Одной прямой мало — многослойный перцептрон и обратное распространение](w02_mlp_backprop.ru.html) | Плата скрытого слоя | Открыто |
| 3 | [Берём инструмент в руки — тензоры и фреймворки](w03_tensor_framework.ru.html) | Тензорный верстак | Открыто |
| 4 | [Выбираем путь вниз — градиентный спуск, скорость обучения, инициализация](w04_gradient_descent.ru.html) | Регулятор скорости обучения | Открыто |
| 5 | [Запоминать меньше, угадывать лучше — оптимизаторы и регуляризация](w05_optimizer_regularization.ru.html) | Ножницы для обрезки ветвей | Открыто |
| 6 | [Фильтр, который скользит по изображению — свёртка и пулинг](w06_convolution.ru.html) | Фасеточная линза | Открыто |
| 7 | [Первая CNN — LeNet-5](w07_lenet5.ru.html) | Глаз для чтения цифр | Открыто |
| **8** | [**Промежуточный босс — экзамен первого рабочего дня**](w08_midterm_boss.ru.html) (Сия против Моа-Хару) · [Ответы и баллы](answers.ru.html) | — | Открыто |
| 9 | [Берём чужой опыт — семейство CNN и transfer learning](w09_cnn_family_transfer.ru.html) | Альбом опыта | Открыто |
| 10 | [Запоминать через сжатие и вспоминать — автоэнкодеры и GAN](w10_autoencoder_gan.ru.html) | Проектор снов | Открыто |
| 11 | [Помнить и забывать во времени — RNN, LSTM, GRU](w11_rnn_lstm_gru.ru.html) | Записная бумажка с ластиком | Открыто |
| 12 | [Выслушать, понять, потом говорить — PyTorch, текст, encoder-decoder](w12_pytorch_text_seq2seq.ru.html) | Переводческая гарнитура | Открыто |
| 13 | [Уделять внимание там, где нужно — структура трансформера и сборка](w13_transformer.ru.html) | Прожектор внимания | Открыто |
| 14 | [Говорить, предугадывая следующее слово — от GPT до ChatGPT](w14_gpt_chatgpt.ru.html) | Движок диалога | Открыто |
| **15** | [**Финальный босс — один день работы в одиночку**](w15_final_boss.ru.html) (Хару-Сия против Хару-Моа, согласие Хару) · [Ответы и баллы](answers_final.ru.html) | — | Открыто |

## 👥 Сотрудники лаборатории

| Имя | Роль в этой серии |
|---|---|
| Доктор | Больше всех увлечён созданием виртуального Хару. Объясняет понятия, а вердикты выносит по цифрам |
| Ассистент (Хару) | Запаниковала, увидев свою виртуальную копию. Тем не менее сама запускает опыты и помогает разобраться в сложных символах |
| Исследователь-дрозофила | Безумие ① «Сначала один нейрон!» Проверяет на базовой линии и на новых данных, каждую неделю задаёт вопрос на следующую |
| АбаБот | Безумие ② «Сразу самое большое, и всё вместе!» Судья по тестовым неделям |
| Сия · Моа | Стажёрки. Каждая собирает своего Хару — Сию и Моа — и они соревнуются на промежуточном и финальном экзаменах |
| X1 · X2 · X3 | Силуэты-статисты. X1 — сортировочная фабрика морепродуктов, X2 — финансы и безопасность, X3 — сервисы и медиа: заказчики задач на выход на работу |

## 🧑‍🏫 Для преподавателей

Веб-страницы — учебник для самостоятельного чтения, поэтому время занятий не задано. В [руководстве по слайдам](https://adminmrobo.github.io/deep_learning_class_lab/lecture_kit.ru.html) выберите номер недели, длительность занятия (50–180 минут), долю практики, аудиторию и формат — и получите руководство по созданию слайдов (Markdown) под это время. Там есть число слайдов, тайминг по блокам, содержание каждого слайда и заметки докладчика, план практики. Даже при коротком занятии слайды «формула ↔ код» не выпадут.

## 💻 Запуск кода (Colab)

Загрузите ноутбук из папки `notebooks/` (например, `w01_perceptron.ipynb`) в [Colab](https://colab.research.google.com/) и запускайте сверху вниз. Данные читаются прямо с GitHub. Должны получиться те же числа, что в окне «Результат запуска» на странице.

## 📊 Данные

| Файлы | Содержание |
|---|---|
| `data/fish_market_full.csv` | 159 рыб 7 видов — вид, вес (г) и три размера (см): длина, высота, ширина. Источник: [ml_project_lab](https://github.com/adminmrobo/ml_project_lab) |
| `data/airline_passengers.csv` | Помесячное число пассажиров международных рейсов, 1949–1960 (тыс. человек). Используется на 11-й неделе |

## 📁 Папки

```
index.html                  처음 화면 (프롤로그 · 식구 · 두뇌 조립 현황 · 15주 지도)
w01_why_deep_learning.html  1주
w02_mlp_backprop.html       2주
w03_tensor_framework.html   3주
w04_gradient_descent.html   4주
w05_optimizer_regularization.html   5주
w06_convolution.html   6주
w07_lenet5.html   7주
w08_midterm_boss.html   8주 중간 보스
answers.html   8주 교수용 정답·배점
w09_cnn_family_transfer.html   9주
w10_autoencoder_gan.html   10주
w11_rnn_lstm_gru.html   11주
w12_pytorch_text_seq2seq.html   12주
w13_transformer.html   13주
w14_gpt_chatgpt.html   14주
w15_final_boss.html    15주 기말
answers_final.html     기말 정답·배점(교수용)
lecture_kit.html            강의 슬라이드 지침서 만들기 (강의 시간 선택)
notebooks/                  주차별 실습 노트북 (실행 결과 포함)
data/                       공통 데이터
assets/avatar/              캐릭터 표정 그림
assets/img/                 공유 미리보기 등
src/                        빌드 코드 (build.py · page_*.py · code_w*.py · engine_w*.js · brain.js · style.css · items.py)
IMG_PROMPTS.md              그림 요청 지시문
```

Пересборка: `cd src && python3 make_nb.py 01 && python3 build.py`

## 📄 Лицензия · указание источника

Тексты и код — [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/deed.ru). Изображения персонажей (Доктор, ассистент Хару, Исследователь-дрозофила, АбаБот, стажёрки Сия и Моа, X1, X2, X3) нельзя использовать повторно без разрешения правообладателя.

Пример указания источника: «ХАРУ-бот 2 · Часть Мозг — 15-недельное базовое руководство по глубокому обучению», Ahn Sangsun ((ООО) M-Robo), https://adminmrobo.github.io/deep_learning_class_lab/index.ru.html , CC BY-NC 4.0

---

<a id="vi"></a>

# Haru-bot 2 · Bản bộ não — Sách giáo khoa học sâu 15 tuần

Nhà nghiên cứu Ruồi giấm và AbaBot đã phát điên. Họ định tạo **Haru-bot 2**, một nhân vật ảo mô phỏng trợ lý Haru, và xây bộ não cho nó. Haru hoảng loạn, còn Tiến sĩ thì mắt sáng lên: 'Đây là đề tài nghiên cứu!'. Thực tập sinh Sia và Moa vui mừng vì sẽ có thêm một đàn chị Haru, còn các bóng đen X1·X2·X3 thì xúc động trước NPC mới có khuôn mặt.

Cuốn sách này là giáo trình web tương tác để lắp ráp bộ não đó **từ một nơ-ron đến GPT** trong 15 tuần, học học sâu từ đầu. Không cần cài đặt gì, chỉ cần bấm nút trên trình duyệt là hình vẽ và con số cùng thay đổi.

- **Xem** https://adminmrobo.github.io/deep_learning_class_lab/index.vi.html
- **Phần trước** [Haru-bot 1 · Hướng dẫn thuộc tính chính thức của tác nhân AI](https://adminmrobo.github.io/agentic_ai_crash_guide/)
- **Tác giả** Ahn Sangsun (Giám đốc (Cty) M-Robo) · [Giới thiệu](https://adminmrobo.github.io/who_am_i/who_am_i.html) · [www.ahnboat.xyz](https://www.ahnboat.xyz)
- **Giấy phép** Văn bản và mã theo CC BY-NC 4.0 (trừ tranh nhân vật)

## Ngôn ngữ

Bộ sách này có thể xem bằng bản gốc tiếng Hàn và 6 bản ngoại ngữ.

- Cách chọn: chọn trong hộp 🌐 Ngôn ngữ ở menu trên cùng hoặc băng 🌐 góc dưới bên phải. Ngôn ngữ đã chọn được trình duyệt ghi nhớ.
- Tự chuyển: lần đầu vào trang tiếng Hàn, nếu ngôn ngữ trình duyệt được hỗ trợ thì chuyển sang bản ngôn ngữ đó. Nếu vào bằng địa chỉ bản dịch thì mở đúng bản đó.
- Thêm `?lang=en` vào cuối địa chỉ để mở ngay bằng ngôn ngữ đó.
- Tệp bản ngôn ngữ có dạng `tên.mã_ngôn_ngữ.html`.

<!-- i18n:langtable -->
| Ngôn ngữ | Tên tệp | Xem ngay |
|---|---|---|
| 한국어 | `index.html` | [Xem ngay](https://adminmrobo.github.io/deep_learning_class_lab/index.html) |
| English | `index.en.html` | [Xem ngay](https://adminmrobo.github.io/deep_learning_class_lab/index.en.html) |
| 中文 | `index.zh.html` | [Xem ngay](https://adminmrobo.github.io/deep_learning_class_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Xem ngay](https://adminmrobo.github.io/deep_learning_class_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Xem ngay](https://adminmrobo.github.io/deep_learning_class_lab/index.uz.html) |
| Русский | `index.ru.html` | [Xem ngay](https://adminmrobo.github.io/deep_learning_class_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Xem ngay](https://adminmrobo.github.io/deep_learning_class_lab/index.vi.html) |
<!-- /i18n:langtable -->

## 🚀 Bắt đầu ngay

1. Đọc phần mở đầu ở [trang đầu](https://adminmrobo.github.io/deep_learning_class_lab/index.vi.html).
2. Vào [Tuần 1 · Vì sao là học sâu](https://adminmrobo.github.io/deep_learning_class_lab/w01_why_deep_learning.vi.html). Nếu bận thì chỉ cần đi theo **đường tắt** ở đầu trang.
3. Mỗi tuần, trả lời đúng quiz cuối bài sẽ lắp một linh kiện não vào Haru-bot 2, và thanh hoảng loạn của Haru giảm xuống.

## Cam kết của cuốn sách — công thức ↔ mã

Mỗi bước đều có **bảng đối chiếu công thức ↔ mã**. Nó chỉ ra từng ký hiệu trong công thức tương ứng với dòng mã thứ mấy, và kèm theo mã đó cùng kết quả đã chạy thực tế trên notebook. Mọi con số trên trang đều là kết quả chạy.

## 🗺 Mục lục 15 tuần

Nửa đầu (tuần 1~7) là **cảm giác — nhận ra bằng cách nào**, nửa sau (tuần 9~14) là **nhận thức — ghi nhớ, nhớ lại và nói bằng cái đã nhận ra**. Giới hạn của tuần trước trở thành câu hỏi của tuần sau.

| Tuần | Tiêu đề | Linh kiện não | Trạng thái |
|---|---|---|---|
| 1 | [Vì sao là học sâu — quy tắc không đoán nổi](w01_why_deep_learning.vi.html) | Hạt giống neuron đầu tiên | Mở |
| 2 | [Một đường thẳng là chưa đủ — perceptron nhiều lớp và lan truyền ngược](w02_mlp_backprop.vi.html) | Bảng mạch lớp ẩn | Mở |
| 3 | [Cầm công cụ trong tay — tensor và framework](w03_tensor_framework.vi.html) | Bàn tensor | Mở |
| 4 | [Chọn đường đi xuống — hạ gradient·tốc độ học·khởi tạo](w04_gradient_descent.vi.html) | Núm tốc độ học | Mở |
| 5 | [Nhớ ít hơn mà đoán đúng hơn — bộ tối ưu và điều chuẩn](w05_optimizer_regularization.vi.html) | Kéo tỉa nhánh | Mở |
| 6 | [Bộ lọc quét qua — tích chập và gộp](w06_convolution.vi.html) | Thấu kính mắt kép | Mở |
| 7 | [CNN đầu tiên — LeNet-5](w07_lenet5.vi.html) | Con chip mắt đọc số | Mở |
| **8** | [**Boss giữa kỳ — kỳ thi ngày đầu đi làm**](w08_midterm_boss.vi.html) (Sia-bản vs Moa-bản Haru) · [Đáp án·thang điểm](answers.vi.html) | — | Mở |
| 9 | [Mượn kinh nghiệm — dòng họ CNN và học chuyển giao](w09_cnn_family_transfer.vi.html) | Album kinh nghiệm | Mở |
| 10 | [Tóm tắt để ghi nhớ và nhớ lại — autoencoder và GAN](w10_autoencoder_gan.vi.html) | Máy chiếu giấc mơ | Mở |
| 11 | [Nhớ và quên theo thời gian — RNN·LSTM·GRU](w11_rnn_lstm_gru.vi.html) | Sổ ghi nhớ thời gian và tẩy | Mở |
| 12 | [Nghe, hiểu rồi nói — PyTorch·văn bản·encoder-decoder](w12_pytorch_text_seq2seq.vi.html) | Tai nghe phiên dịch | Mở |
| 13 | [Chú ý đúng chỗ cần — cấu trúc và lắp ráp Transformer](w13_transformer.vi.html) | Đèn sân khấu chú ý | Mở |
| 14 | [Trò chuyện đoán trước lời tiếp theo — từ GPT đến ChatGPT](w14_gpt_chatgpt.vi.html) | Động cơ hội thoại | Mở |
| **15** | [**Boss cuối — làm việc một ngày một mình**](w15_final_boss.vi.html) (Sia-bản vs Moa-bản Haru, sự đồng ý của Haru) · [Đáp án·thang điểm](answers_final.vi.html) | — | Mở |

## 👥 Các thành viên phòng nghiên cứu

| Tên | Trong bộ này |
|---|---|
| Tiến sĩ | Quan tâm nhất đến việc tạo ra Haru ảo. Giải thích khái niệm, phán quyết bằng số |
| Trợ lý (Haru) | Hoảng loạn vì bị mô phỏng thành người ảo. Nhưng vẫn tự chạy thí nghiệm và hỏi thay những ký hiệu khó |
| Nhà nghiên cứu Ruồi giấm | Phát điên ① "Từ một nơ-ron!" Kiểm chứng bằng đường cơ sở và dữ liệu chưa thấy, mỗi tuần đặt câu hỏi cho tuần sau |
| AbaBot | Phát điên ② "To nhất, một lần!" Trưởng ban chấm điểm các tuần thi |
| Sia · Moa | Thực tập sinh. Mỗi người lắp Haru bản Sia và bản Moa, thi đấu giữa kỳ và cuối kỳ |
| X1 · X2 · X3 | Bóng đen phụ. Người ủy thác nhiệm vụ đi làm: nhà máy phân loại hải sản (X1), tài chính·bảo mật (X2), dịch vụ·truyền thông (X3) |

## 🧑‍🏫 Gửi giảng viên

Trang web là giáo trình để đọc một mình nên không định sẵn giờ học. Ở [hướng dẫn bộ slide bài giảng](https://adminmrobo.github.io/deep_learning_class_lab/lecture_kit.vi.html), bạn chọn tuần, thời lượng (50~180 phút), tỉ lệ thực hành, đối tượng và định dạng muốn làm, rồi nhận được hướng dẫn làm slide (markdown) đúng với thời gian đó. Gồm số slide, lịch thời gian theo từng phần, nội dung từng slide và ghi chú người thuyết trình, cùng bảng tiến trình thực hành. Dù thời gian ngắn cũng không bỏ slide công thức ↔ mã.

## 💻 Chạy mã (Colab)

Tải notebook trong thư mục `notebooks/` (ví dụ `w01_perceptron.ipynb`) lên [Colab](https://colab.research.google.com/) và chạy từ trên xuống. Dữ liệu được đọc trực tiếp từ GitHub. Kết quả phải ra các số giống hộp 'Kết quả chạy' của trang.

## 📊 Dữ liệu

| Tệp | Nội dung |
|---|---|
| `data/fish_market_full.csv` | 159 con cá 7 loài — loài, khối lượng (g), ba kích thước dài (cm), cao (cm), rộng (cm). Nguồn: [ml_project_lab](https://github.com/adminmrobo/ml_project_lab) |
| `data/airline_passengers.csv` | Số hành khách quốc tế theo tháng 1949~1960 (nghìn người). Dùng ở tuần 11 |

## 📁 Thư mục

```
index.html                  처음 화면 (프롤로그 · 식구 · 두뇌 조립 현황 · 15주 지도)
w01_why_deep_learning.html  1주
w02_mlp_backprop.html       2주
w03_tensor_framework.html   3주
w04_gradient_descent.html   4주
w05_optimizer_regularization.html   5주
w06_convolution.html   6주
w07_lenet5.html   7주
w08_midterm_boss.html   8주 중간 보스
answers.html   8주 교수용 정답·배점
w09_cnn_family_transfer.html   9주
w10_autoencoder_gan.html   10주
w11_rnn_lstm_gru.html   11주
w12_pytorch_text_seq2seq.html   12주
w13_transformer.html   13주
w14_gpt_chatgpt.html   14주
w15_final_boss.html    15주 기말
answers_final.html     기말 정답·배점(교수용)
lecture_kit.html            강의 슬라이드 지침서 만들기 (강의 시간 선택)
notebooks/                  주차별 실습 노트북 (실행 결과 포함)
data/                       공통 데이터
assets/avatar/              캐릭터 표정 그림
assets/img/                 공유 미리보기 등
src/                        빌드 코드 (build.py · page_*.py · code_w*.py · engine_w*.js · brain.js · style.css · items.py)
IMG_PROMPTS.md              그림 요청 지시문
```

Tạo lại: `cd src && python3 make_nb.py 01 && python3 build.py`

## 📄 Giấy phép · ghi nguồn

Văn bản và mã theo [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/deed.vi). Tranh nhân vật (Tiến sĩ, trợ lý Haru, Nhà nghiên cứu Ruồi giấm, AbaBot, thực tập sinh Sia·Moa, X1·X2·X3) không được tái sử dụng khi chưa có sự cho phép của tác giả.

Ví dụ ghi nguồn: 「Haru bot 2 · Phần bộ não — Giáo trình học sâu tuần 15」, Ahn Sangsun (M-Robo), https://adminmrobo.github.io/deep_learning_class_lab/index.vi.html , CC BY-NC 4.0

---

<a id="en"></a>

**[한국어](#ko) · [English](#en) · [中文](#zh) · [日本語](#ja) · [Oʻzbekcha](#uz) · [Русский](#ru) · [Tiếng Việt](#vi)**

---

<a id="ko"></a>

# Haru 2 · Brain Edition — Week 15 deep learning primer

Fruit Fly Researcher and AbaBot went wild. They say they will build the brain of **Haru 2**, a virtual human modeled on the assistant Haru. Haru panicked, and the Doctor sparkled, saying "this is a research topic." Intern Sia and Moa were excited that a senior Haru would be added, and the silhouettes X1, X2, and X3 were moved by the new NPC with a face.

This book is an interactive web textbook where you assemble that brain over 15 weeks, from **a single neuron to GPT**, and learn deep learning from scratch. Nothing to install: press buttons in the browser and the diagrams and numbers change together.

- **Visit** https://adminmrobo.github.io/deep_learning_class_lab/index.en.html
- **Previous volume** [Haru 1 · AI Agent Official Attribute Guide](https://adminmrobo.github.io/agentic_ai_crash_guide/)
- **Author** Ahn Sangsun (CEO, M-Robo Inc.) · [About](https://adminmrobo.github.io/who_am_i/who_am_i.html) · [www.ahnboat.xyz](https://www.ahnboat.xyz)
- **License** Text and code CC BY-NC 4.0 (character illustrations excluded)

## Language

This series is available in the Korean original and six foreign-language editions.

- How to choose: pick from the 🌐 language selector box in the top menu bar or the 🌐 banner at the bottom right. The chosen language is remembered by the browser.
- Automatic switching: when you first enter a Korean page, if your browser language is a supported one, you are moved to that language's edition. Opening a translated address opens it as is.
- Appending `?lang=en` to the address opens it directly in that language.
- Language edition files take the form `name.languagecode.html`.

<!-- i18n:langtable -->
| Language | File name | Go directly |
|---|---|---|
| 한국어 | `index.html` | [Go directly](https://adminmrobo.github.io/deep_learning_class_lab/index.html) |
| English | `index.en.html` | [Go directly](https://adminmrobo.github.io/deep_learning_class_lab/index.en.html) |
| 中文 | `index.zh.html` | [Go directly](https://adminmrobo.github.io/deep_learning_class_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Go directly](https://adminmrobo.github.io/deep_learning_class_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Go directly](https://adminmrobo.github.io/deep_learning_class_lab/index.uz.html) |
| Русский | `index.ru.html` | [Go directly](https://adminmrobo.github.io/deep_learning_class_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Go directly](https://adminmrobo.github.io/deep_learning_class_lab/index.vi.html) |
<!-- /i18n:langtable -->

## 🚀 Get started

1. Read the prologue on the [home screen](https://adminmrobo.github.io/deep_learning_class_lab/index.en.html).
2. Go into [Week 1 · Why deep learning](https://adminmrobo.github.io/deep_learning_class_lab/w01_why_deep_learning.en.html). If you're busy, just follow the **quick path** at the top.
3. Each week, solving the quiz at the end attaches a brain part to Haru 2 and lowers Haru's panic gauge.

## This book's promise — equation ↔ code

Every step has an **equation ↔ code correspondence table**. It pairs each symbol in the formula with the line number in the code, and the code is shown alongside the results actually run on the laptop. Every number on the page is an execution result.

## 🗺 15-week table of contents

The first half (Weeks 1–7) is **sensation — how we recognize**, and the second half (Weeks 9–14) is **cognition — whether we remember, recall, and speak with what we recognized**. A limit of the previous week becomes the question of the next.

| Week | Title | Brain part | Status |
|---|---|---|---|
| 1 | [Why deep learning — rules can't get it right](w01_why_deep_learning.en.html) | First neuron seed | Open |
| 2 | [One line isn't enough — multilayer perceptron and backpropagation](w02_mlp_backprop.en.html) | Hidden-layer circuit board | Open |
| 3 | [Get the tools in hand — tensors and frameworks](w03_tensor_framework.en.html) | Tensor workbench | Open |
| 4 | [Choose the way down — gradient descent, learning rate, initialization](w04_gradient_descent.en.html) | Learning-rate dial | Open |
| 5 | [Memorize less, hit more — optimizers and regularization](w05_optimizer_regularization.en.html) | Pruning shears | Open |
| 6 | [Scanning filters — convolution and pooling](w06_convolution.en.html) | Compound eye lens | Open |
| 7 | [First CNN — LeNet-5](w07_lenet5.en.html) | digit-reading eye chip | Open |
| **8** | [**Midterm boss — first day of work exam**](w08_midterm_boss.en.html) (Sia's version vs Moa's version Haru) · [Answers and scoring](answers.en.html) | — | Open |
| 9 | [Borrowing experience — CNN lineage and transfer learning](w09_cnn_family_transfer.en.html) | Experience album | Open |
| 10 | [Remember and recall by summarizing — autoencoders and GANs](w10_autoencoder_gan.en.html) | Dream projector | Open |
| 11 | [Remember and forget over time — RNN, LSTM, GRU](w11_rnn_lstm_gru.en.html) | Time notepad and eraser | Open |
| 12 | [Listen, understand, then speak — PyTorch, text, encoder-decoder](w12_pytorch_text_seq2seq.en.html) | Interpreter headset | Open |
| 13 | [Pay attention where needed — transformer structure and assembly](w13_transformer.en.html) | Attention spotlight | Open |
| 14 | [Converse by anticipating the next word — from GPT to ChatGPT](w14_gpt_chatgpt.en.html) | Conversation engine | Open |
| **15** | [**Final boss — working a day alone**](w15_final_boss.en.html) (Sia's version vs Moa's version Haru, Haru's consent) · [Answers and scoring](answers_final.en.html) | — | Open |

## 👥 Lab members

| Name | In this series |
|---|---|
| Doctor | Most interested in making a virtual Haru. Explains concepts and judges with numbers |
| Assistant (Haru) | Panics at being modeled as a virtual human. Still runs experiments herself and asks about hard symbols on everyone's behalf |
| Fruit Fly Researcher | Wild ① "Start from a single neuron!" Checks with baselines and unseen data, asks next week's question each week |
| AbaBot | Wild ② "Biggest, all at once!" Chief of the evaluation panel in exam weeks |
| Sia · Moa | Interns. Each assembles a Haru of Sia's version or Moa's version and they compete in the midterm and final |
| X1 · X2 · X3 | Silhouette extras. Clients for the first-day-of-work missions at a fish auction selection plant (X1), finance and security (X2), and service and media (X3) |

## 🧑‍🏫 To instructors

The web pages are textbooks for solo reading, so no class time is set. Choose the week, lesson length (50–180 minutes), practice ratio, audience, and output format on the [lecture slide guide](https://adminmrobo.github.io/deep_learning_class_lab/lecture_kit.en.html), and it will produce a slide-making guide (Markdown) fitted to that time. It includes the number of slides, a timetable by section, content and presenter notes for each slide, and a practice progression chart; even when time is short, equation ↔ code slides are not dropped.

## 💻 Running code (Colab)

Upload the notebooks in the `notebooks/` folder (e.g., `w01_perceptron.ipynb`) to [Colab](https://colab.research.google.com/) and run them from the top. Data is read directly from GitHub. The same numbers as the 'execution result' box on the page should appear.

## 📊 Data

| Files | Content |
|---|---|
| `data/fish_market_full.csv` | 159 fish of 7 species — species, weight (g), three lengths (cm), height (cm), width (cm). Source: [ml_project_lab](https://github.com/adminmrobo/ml_project_lab) |
| `data/airline_passengers.csv` | Monthly international airline passenger counts from 1949–1960 (thousands). Used in Week 11 |

## 📁 Folders

```
index.html                  처음 화면 (프롤로그 · 식구 · 두뇌 조립 현황 · 15주 지도)
w01_why_deep_learning.html  1주
w02_mlp_backprop.html       2주
w03_tensor_framework.html   3주
w04_gradient_descent.html   4주
w05_optimizer_regularization.html   5주
w06_convolution.html   6주
w07_lenet5.html   7주
w08_midterm_boss.html   8주 중간 보스
answers.html   8주 교수용 정답·배점
w09_cnn_family_transfer.html   9주
w10_autoencoder_gan.html   10주
w11_rnn_lstm_gru.html   11주
w12_pytorch_text_seq2seq.html   12주
w13_transformer.html   13주
w14_gpt_chatgpt.html   14주
w15_final_boss.html    15주 기말
answers_final.html     기말 정답·배점(교수용)
lecture_kit.html            강의 슬라이드 지침서 만들기 (강의 시간 선택)
notebooks/                  주차별 실습 노트북 (실행 결과 포함)
data/                       공통 데이터
assets/avatar/              캐릭터 표정 그림
assets/img/                 공유 미리보기 등
src/                        빌드 코드 (build.py · page_*.py · code_w*.py · engine_w*.js · brain.js · style.css · items.py)
IMG_PROMPTS.md              그림 요청 지시문
```

To rebuild: `cd src && python3 make_nb.py 01 && python3 build.py`

## 📄 License · attribution

Text and code are [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/deed.en). The character illustrations (Doctor, Assistant Haru, Fruit Fly Researcher, AbaBot, Interns Sia and Moa, X1·X2·X3) may not be reused without permission from the copyright holder.

Attribution example: 「Haru Bot 2 · Brain Edition — 15-Week Deep Learning Basics」, Ahn Sangsun ((Ltd.) M-Robo), https://adminmrobo.github.io/deep_learning_class_lab/index.en.html , CC BY-NC 4.0

---

<a id="en"></a>

# Haru 2 · Brain Edition — Week 15 deep learning primer

Fruit Fly Researcher and AbaBot went wild. They say they will build the brain of **Haru 2**, a virtual human modeled on the assistant Haru. Haru panicked, and the Doctor sparkled, saying "this is a research topic." Intern Sia and Moa were excited that a senior Haru would be added, and the silhouettes X1, X2, and X3 were moved by the new NPC with a face.

This book is an interactive web textbook where you assemble that brain over 15 weeks, from **a single neuron to GPT**, and learn deep learning from scratch. Nothing to install: press buttons in the browser and the diagrams and numbers change together.

- **Visit** https://adminmrobo.github.io/deep_learning_class_lab/index.en.html
- **Previous volume** [Haru 1 · AI Agent Official Attribute Guide](https://adminmrobo.github.io/agentic_ai_crash_guide/)
- **Author** Ahn Sangsun (CEO, M-Robo Inc.) · [About](https://adminmrobo.github.io/who_am_i/who_am_i.html) · [www.ahnboat.xyz](https://www.ahnboat.xyz)
- **License** Text and code CC BY-NC 4.0 (character illustrations excluded)

## Language

This series is available in the Korean original and six foreign-language editions.

- How to choose: pick from the 🌐 language selector box in the top menu bar or the 🌐 banner at the bottom right. The chosen language is remembered by the browser.
- Automatic switching: when you first enter a Korean page, if your browser language is a supported one, you are moved to that language's edition. Opening a translated address opens it as is.
- Appending `?lang=en` to the address opens it directly in that language.
- Language edition files take the form `name.languagecode.html`.

<!-- i18n:langtable -->
| Language | File name | Go directly |
|---|---|---|
| 한국어 | `index.html` | [Go directly](https://adminmrobo.github.io/deep_learning_class_lab/index.html) |
| English | `index.en.html` | [Go directly](https://adminmrobo.github.io/deep_learning_class_lab/index.en.html) |
| 中文 | `index.zh.html` | [Go directly](https://adminmrobo.github.io/deep_learning_class_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Go directly](https://adminmrobo.github.io/deep_learning_class_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Go directly](https://adminmrobo.github.io/deep_learning_class_lab/index.uz.html) |
| Русский | `index.ru.html` | [Go directly](https://adminmrobo.github.io/deep_learning_class_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Go directly](https://adminmrobo.github.io/deep_learning_class_lab/index.vi.html) |
<!-- /i18n:langtable -->

## 🚀 Get started

1. Read the prologue on the [home screen](https://adminmrobo.github.io/deep_learning_class_lab/index.en.html).
2. Go into [Week 1 · Why deep learning](https://adminmrobo.github.io/deep_learning_class_lab/w01_why_deep_learning.en.html). If you're busy, just follow the **quick path** at the top.
3. Each week, solving the quiz at the end attaches a brain part to Haru 2 and lowers Haru's panic gauge.

## This book's promise — equation ↔ code

Every step has an **equation ↔ code correspondence table**. It pairs each symbol in the formula with the line number in the code, and the code is shown alongside the results actually run on the laptop. Every number on the page is an execution result.

## 🗺 15-week table of contents

The first half (Weeks 1–7) is **sensation — how we recognize**, and the second half (Weeks 9–14) is **cognition — whether we remember, recall, and speak with what we recognized**. A limit of the previous week becomes the question of the next.

| Week | Title | Brain part | Status |
|---|---|---|---|
| 1 | [Why deep learning — rules can't get it right](w01_why_deep_learning.en.html) | First neuron seed | Open |
| 2 | [One line isn't enough — multilayer perceptron and backpropagation](w02_mlp_backprop.en.html) | Hidden-layer circuit board | Open |
| 3 | [Get the tools in hand — tensors and frameworks](w03_tensor_framework.en.html) | Tensor workbench | Open |
| 4 | [Choose the way down — gradient descent, learning rate, initialization](w04_gradient_descent.en.html) | Learning-rate dial | Open |
| 5 | [Memorize less, hit more — optimizers and regularization](w05_optimizer_regularization.en.html) | Pruning shears | Open |
| 6 | [Scanning filters — convolution and pooling](w06_convolution.en.html) | Compound eye lens | Open |
| 7 | [First CNN — LeNet-5](w07_lenet5.en.html) | digit-reading eye chip | Open |
| **8** | [**Midterm boss — first day of work exam**](w08_midterm_boss.en.html) (Sia's version vs Moa's version Haru) · [Answers and scoring](answers.en.html) | — | Open |
| 9 | [Borrowing experience — CNN lineage and transfer learning](w09_cnn_family_transfer.en.html) | Experience album | Open |
| 10 | [Remember and recall by summarizing — autoencoders and GANs](w10_autoencoder_gan.en.html) | Dream projector | Open |
| 11 | [Remember and forget over time — RNN, LSTM, GRU](w11_rnn_lstm_gru.en.html) | Time notepad and eraser | Open |
| 12 | [Listen, understand, then speak — PyTorch, text, encoder-decoder](w12_pytorch_text_seq2seq.en.html) | Interpreter headset | Open |
| 13 | [Pay attention where needed — transformer structure and assembly](w13_transformer.en.html) | Attention spotlight | Open |
| 14 | [Converse by anticipating the next word — from GPT to ChatGPT](w14_gpt_chatgpt.en.html) | Conversation engine | Open |
| **15** | [**Final boss — working a day alone**](w15_final_boss.en.html) (Sia's version vs Moa's version Haru, Haru's consent) · [Answers and scoring](answers_final.en.html) | — | Open |

## 👥 Lab members

| Name | In this series |
|---|---|
| Doctor | Most interested in making a virtual Haru. Explains concepts and judges with numbers |
| Assistant (Haru) | Panics at being modeled as a virtual human. Still runs experiments herself and asks about hard symbols on everyone's behalf |
| Fruit Fly Researcher | Wild ① "Start from a single neuron!" Checks with baselines and unseen data, asks next week's question each week |
| AbaBot | Wild ② "Biggest, all at once!" Chief of the evaluation panel in exam weeks |
| Sia · Moa | Interns. Each assembles a Haru of Sia's version or Moa's version and they compete in the midterm and final |
| X1 · X2 · X3 | Silhouette extras. Clients for the first-day-of-work missions at a fish auction selection plant (X1), finance and security (X2), and service and media (X3) |

## 🧑‍🏫 To instructors

The web pages are textbooks for solo reading, so no class time is set. Choose the week, lesson length (50–180 minutes), practice ratio, audience, and output format on the [lecture slide guide](https://adminmrobo.github.io/deep_learning_class_lab/lecture_kit.en.html), and it will produce a slide-making guide (Markdown) fitted to that time. It includes the number of slides, a timetable by section, content and presenter notes for each slide, and a practice progression chart; even when time is short, equation ↔ code slides are not dropped.

## 💻 Running code (Colab)

Upload the notebooks in the `notebooks/` folder (e.g., `w01_perceptron.ipynb`) to [Colab](https://colab.research.google.com/) and run them from the top. Data is read directly from GitHub. The same numbers as the 'execution result' box on the page should appear.

## 📊 Data

| Files | Content |
|---|---|
| `data/fish_market_full.csv` | 159 fish of 7 species — species, weight (g), three lengths (cm), height (cm), width (cm). Source: [ml_project_lab](https://github.com/adminmrobo/ml_project_lab) |
| `data/airline_passengers.csv` | Monthly international airline passenger counts from 1949–1960 (thousands). Used in Week 11 |

## 📁 Folders

```
index.html                  처음 화면 (프롤로그 · 식구 · 두뇌 조립 현황 · 15주 지도)
w01_why_deep_learning.html  1주
w02_mlp_backprop.html       2주
w03_tensor_framework.html   3주
w04_gradient_descent.html   4주
w05_optimizer_regularization.html   5주
w06_convolution.html   6주
w07_lenet5.html   7주
w08_midterm_boss.html   8주 중간 보스
answers.html   8주 교수용 정답·배점
w09_cnn_family_transfer.html   9주
w10_autoencoder_gan.html   10주
w11_rnn_lstm_gru.html   11주
w12_pytorch_text_seq2seq.html   12주
w13_transformer.html   13주
w14_gpt_chatgpt.html   14주
w15_final_boss.html    15주 기말
answers_final.html     기말 정답·배점(교수용)
lecture_kit.html            강의 슬라이드 지침서 만들기 (강의 시간 선택)
notebooks/                  주차별 실습 노트북 (실행 결과 포함)
data/                       공통 데이터
assets/avatar/              캐릭터 표정 그림
assets/img/                 공유 미리보기 등
src/                        빌드 코드 (build.py · page_*.py · code_w*.py · engine_w*.js · brain.js · style.css · items.py)
IMG_PROMPTS.md              그림 요청 지시문
```

To rebuild: `cd src && python3 make_nb.py 01 && python3 build.py`

## 📄 License · attribution

Text and code are [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/deed.en). The character illustrations (Doctor, Assistant Haru, Fruit Fly Researcher, AbaBot, Interns Sia and Moa, X1·X2·X3) may not be reused without permission from the copyright holder.

Attribution example: 「Haru Bot 2 · Brain Edition — 15-Week Deep Learning Basics」, Ahn Sangsun ((Ltd.) M-Robo), https://adminmrobo.github.io/deep_learning_class_lab/index.en.html , CC BY-NC 4.0

---

<a id="zh"></a>

# 哈鲁Bot 2 · 大脑篇 — 15周深度学习基础教材

果蝇研究员和算盘宝发狂了。他们说要为模仿助手 Haru 的 **Haru2** 造一个大脑。Haru 陷入恐慌，博士则两眼放光地说“这是研究课题”。实习生西娅、茉雅为多了一位 Haru 前辈而兴奋，剪影 X1、X2、X3 则为有脸的新 NPC 感动。

本书带你用 15 周时间，从**一个神经元到 GPT**，一步步组装这个大脑，从零学习深度学习的交互式网页教材。无需安装，在浏览器里点按钮，图形和数字会一起变化。

- **访问** https://adminmrobo.github.io/deep_learning_class_lab/index.zh.html
- **前篇** [Haru1 · AI 代理官方属性指南](https://adminmrobo.github.io/agentic_ai_crash_guide/)
- **作者** Ahn Sangsun（(株)M-Robo CEO） · [简介](https://adminmrobo.github.io/who_am_i/who_am_i.html) · [www.ahnboat.xyz](https://www.ahnboat.xyz)
- **许可** 文字与代码 CC BY-NC 4.0（不含角色插画）

## 语言

本系列提供韩文原版和6个外文译本。

- 选择方法：在页面最上方菜单的 🌐 语言选择框，或右下角 🌐 横幅中选择。所选语言会记存在浏览器中。
- 自动切换：首次访问韩文页面时，如果浏览器语言是支持的语言，会自动切换到该语言版本。通过译本地址访问则直接打开。
- 在网址末尾加上 `?lang=en` 之类即可直接以该语言打开。
- 语言版文件名格式为 `名称.语言代码.html`。

<!-- i18n:langtable -->
| 语言 | 文件名 | 直接打开 |
|---|---|---|
| 한국어 | `index.html` | [直接打开](https://adminmrobo.github.io/deep_learning_class_lab/index.html) |
| English | `index.en.html` | [直接打开](https://adminmrobo.github.io/deep_learning_class_lab/index.en.html) |
| 中文 | `index.zh.html` | [直接打开](https://adminmrobo.github.io/deep_learning_class_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [直接打开](https://adminmrobo.github.io/deep_learning_class_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [直接打开](https://adminmrobo.github.io/deep_learning_class_lab/index.uz.html) |
| Русский | `index.ru.html` | [直接打开](https://adminmrobo.github.io/deep_learning_class_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [直接打开](https://adminmrobo.github.io/deep_learning_class_lab/index.vi.html) |
<!-- /i18n:langtable -->

## 🚀 立即开始

1. 从 [首页](https://adminmrobo.github.io/deep_learning_class_lab/index.zh.html) 阅读序言。
2. 进入 [第1周 · 为什么是深度学习](https://adminmrobo.github.io/deep_learning_class_lab/w01_why_deep_learning.zh.html)。时间紧的话，只跟着最上方的 **快速路线** 走也可以。
3. 每周末尾答对测验，Haru2 就会装上一个大脑零件，Haru 的恐慌槽也会下降。

## 本书的约定 — 公式 ↔ 代码

每个步骤都有 **公式 ↔ 代码对照表**：把公式中的每个符号对应到代码的第几行，并附上在笔记本中实际运行的结果。页面上的数字全部都是运行结果。

## 🗺 15周目录

前半（第1~7周）是 **感觉——如何辨认**，后半（第9~14周）是 **认知——如何记住、回忆并表达所辨认的内容**。前一周的局限成为下一周的问题。

| 周 | 标题 | 大脑零件 | 状态 |
|---|---|---|---|
| 1 | [为什么是深度学习 — 规则算不出来](w01_why_deep_learning.zh.html) | 第一个神经元种子 | 公开 |
| 2 | [一条直线不够 — 多层感知机与反向传播](w02_mlp_backprop.zh.html) | 隐藏层电路板 | 公开 |
| 3 | [把工具握在手中 — 张量与框架](w03_tensor_framework.zh.html) | 张量工作台 | 公开 |
| 4 | [选择下降的路 — 梯度下降、学习率与初始化](w04_gradient_descent.zh.html) | 学习速度旋钮 | 公开 |
| 5 | [少背多对 — 优化器与正则化](w05_optimizer_regularization.zh.html) | 剪枝剪刀 | 公开 |
| 6 | [扫视的滤镜 — 卷积与池化](w06_convolution.zh.html) | 复眼镜头 | 公开 |
| 7 | [第一个 CNN — LeNet-5](w07_lenet5.zh.html) | 数字识别眼芯片 | 公开 |
| **8** | [**期中 Boss — 第一次上班考试**](w08_midterm_boss.zh.html)（西娅版 vs 茉雅版 Haru） · [答案·评分](answers.zh.html) | — | 公开 |
| 9 | [借用经验 — CNN 家族与迁移学习](w09_cnn_family_transfer.zh.html) | 经验相册 | 公开 |
| 10 | [概括后记住并回忆 — 自编码器与 GAN](w10_autoencoder_gan.zh.html) | 梦境投影仪 | 公开 |
| 11 | [在时间中记住与遗忘 — RNN·LSTM·GRU](w11_rnn_lstm_gru.zh.html) | 时间备忘录与橡皮擦 | 公开 |
| 12 | [听懂之后再说 — PyTorch、文本与编码器-解码器](w12_pytorch_text_seq2seq.zh.html) | 同声传译耳机 | 公开 |
| 13 | [在需要之处集中注意 — Transformer 结构与组装](w13_transformer.zh.html) | 注意力聚光灯 | 公开 |
| 14 | [边预测下一句边对话 — 从 GPT 到 ChatGPT](w14_gpt_chatgpt.zh.html) | 对话引擎 | 公开 |
| **15** | [**最终 Boss — 独自完成一天的工作**](w15_final_boss.zh.html)（西娅版 vs 茉雅版 Haru，Haru 的同意） · [答案·评分](answers_final.zh.html) | — | 公开 |

## 👥 实验室成员

| 名字 | 在本系列中 |
|---|---|
| 博士 | 对打造虚拟 Haru 最感兴趣。讲解概念，判定用数字 |
| 助手（哈鲁） | 因为自己被模仿成虚拟人而恐慌。但仍亲自运行实验，代为询问难懂的符号 |
| 果蝇研究员 | 发狂 ①“先从一个神经元开始！”用基准线和未见过的数据确认，每周提出下一周的问题 |
| 算盘宝 | 发狂 ②“要最大，一次到位！”测验周的评审团长 |
| 西娅 · 茉雅 | 实习生。各自组装西娅版、茉雅版 Haru，在期中期末对决 |
| X1 · X2 · X3 | 剪影群众演员。鱼市分拣工厂（X1）、金融安全（X2）、服务媒体（X3）的上班任务委托人 |

## 🧑‍🏫 致授课教师

网页是供独自阅读的教材，因此没有设定上课时间。在 [讲义幻灯片指南](https://adminmrobo.github.io/deep_learning_class_lab/lecture_kit.zh.html) 中选择周次、授课时长（50~180 分钟）、实践比例、听众和输出格式，即可生成按该时长定制的幻灯片制作指南（Markdown）。包含幻灯片数量、各部分时间表、每张幻灯片的内容与讲者备注、实践进度表；即使时间很短，公式 ↔ 代码幻灯片也不会省略。

## 💻 运行代码（Colab）

把 `notebooks/` 文件夹中的笔记本（例如 `w01_perceptron.ipynb`）上传到 [Colab](https://colab.research.google.com/)，从上到下运行即可。数据直接从 GitHub 读取。应得到与页面“运行结果”框中相同的数字。

## 📊 数据

| 文件 | 内容 |
|---|---|
| `data/fish_market_full.csv` | 7 种鱼 159 条 — 种类、重量(g)、三种长度(cm)、高度(cm)、宽度(cm)。出处：[ml_project_lab](https://github.com/adminmrobo/ml_project_lab) |
| `data/airline_passengers.csv` | 1949~1960 年每月国际航线乘客数（千人）。第11周使用 |

## 📁 文件夹

```
index.html                  처음 화면 (프롤로그 · 식구 · 두뇌 조립 현황 · 15주 지도)
w01_why_deep_learning.html  1주
w02_mlp_backprop.html       2주
w03_tensor_framework.html   3주
w04_gradient_descent.html   4주
w05_optimizer_regularization.html   5주
w06_convolution.html   6주
w07_lenet5.html   7주
w08_midterm_boss.html   8주 중간 보스
answers.html   8주 교수용 정답·배점
w09_cnn_family_transfer.html   9주
w10_autoencoder_gan.html   10주
w11_rnn_lstm_gru.html   11주
w12_pytorch_text_seq2seq.html   12주
w13_transformer.html   13주
w14_gpt_chatgpt.html   14주
w15_final_boss.html    15주 기말
answers_final.html     기말 정답·배점(교수용)
lecture_kit.html            강의 슬라이드 지침서 만들기 (강의 시간 선택)
notebooks/                  주차별 실습 노트북 (실행 결과 포함)
data/                       공통 데이터
assets/avatar/              캐릭터 표정 그림
assets/img/                 공유 미리보기 등
src/                        빌드 코드 (build.py · page_*.py · code_w*.py · engine_w*.js · brain.js · style.css · items.py)
IMG_PROMPTS.md              그림 요청 지시문
```

重新生成：`cd src && python3 make_nb.py 01 && python3 build.py`

## 📄 许可 · 署名

文字与代码遵循 [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/deed.en)。角色插画（博士、助手 Haru、果蝇研究员、算盘宝、实习生西娅·茉雅、X1·X2·X3）未经版权人许可不得再利用。

来源标注示例：「Haru Bot 2 · 大脑篇 — 15周深度学习入门书」，Ahn Sangsun（M-Robo 有限公司），https://adminmrobo.github.io/deep_learning_class_lab/index.zh.html ，CC BY-NC 4.0

---

<a id="ja"></a>

# ハル2 · 脳編 — 15週 ディープラーニング基本書

ショウジョウバエ研究員と主算ボットが暴走しました。助手ハルをまねた仮想人間 **ハル2** の脳を作るというのです。ハルはパニックに陥り、博士は「これは研究テーマだ」と目を輝かせています。インターンのシア・モアはハル先輩がもう一人増えると喜び、シルエットのX1・X2・X3は顔のある新しいNPCに感動しました。

この本はその脳を **ニューロン一つからGPTまで** 15週かけて組み立て、ディープラーニングを一から学ぶインタラクティブなウェブ教材です。インストールは不要で、ブラウザでボタンを押すと図と数字が一緒に変わります。

- **閲覧** https://adminmrobo.github.io/deep_learning_class_lab/index.ja.html
- **前編** [ハル1 · AIエージェント公式属性ガイド](https://adminmrobo.github.io/agentic_ai_crash_guide/)
- **著者** Ahn Sangsun（(株)M-Robo 代表） · [紹介](https://adminmrobo.github.io/who_am_i/who_am_i.html) · [www.ahnboat.xyz](https://www.ahnboat.xyz)
- **ライセンス** 文章とコードは CC BY-NC 4.0（キャラクターの絵を除く）

## 言語

このシリーズは韓国語の原本と外国語版6つで見ることができます。

- 選び方: 画面最上部のメニューの 🌐 言語選択ボックス、または右下の 🌐 バナーから選びます。選んだ言語はブラウザに記憶されます。
- 自動切り替え: 韓国語ページに初めて入ると、ブラウザの言語が対応言語の場合にその言語版へ移ります。翻訳版のアドレスで入った場合はそのまま開きます。
- アドレスの末尾に `?lang=en` のように付けると、その言語ですぐ開きます。
- 言語版のファイルは `名前.言語コード.html` の形です。

<!-- i18n:langtable -->
| 言語 | ファイル名 | すぐ見る |
|---|---|---|
| 한국어 | `index.html` | [すぐ見る](https://adminmrobo.github.io/deep_learning_class_lab/index.html) |
| English | `index.en.html` | [すぐ見る](https://adminmrobo.github.io/deep_learning_class_lab/index.en.html) |
| 中文 | `index.zh.html` | [すぐ見る](https://adminmrobo.github.io/deep_learning_class_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [すぐ見る](https://adminmrobo.github.io/deep_learning_class_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [すぐ見る](https://adminmrobo.github.io/deep_learning_class_lab/index.uz.html) |
| Русский | `index.ru.html` | [すぐ見る](https://adminmrobo.github.io/deep_learning_class_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [すぐ見る](https://adminmrobo.github.io/deep_learning_class_lab/index.vi.html) |
<!-- /i18n:langtable -->

## 🚀 すぐに始める

1. [最初の画面](https://adminmrobo.github.io/deep_learning_class_lab/index.ja.html)でプロローグを読みます。
2. [1週 · なぜディープラーニングか](https://adminmrobo.github.io/deep_learning_class_lab/w01_why_deep_learning.ja.html)に進みます。忙しければ、いちばん上の **近道** だけをたどってもかまいません。
3. 各週の終わりのクイズに正解すると、ハル2に脳の部品が取り付けられ、ハルのパニックゲージが下がります。

## この本の約束 — 式 ↔ コード

どのステップにも **式 ↔ コードの対応表** があります。数式の記号一つがコードの何行目に対応するかを結びつけて示し、そのコードはノートで実際に実行した結果とともに置いてあります。ページの数字はすべて実行結果です。

## 🗺 15週の目次

前半（1〜7週）は **感覚 — どうやって見分けるか**、後半（9〜14週）は **認知 — 見分けたものを覚え、思い出し、話すか** です。前の週の限界が次の週の問いになります。

| 週 | タイトル | 脳の部品 | 状態 |
|---|---|---|---|
| 1 | [なぜディープラーニングか — 規則では当てられない](w01_why_deep_learning.ja.html) | 最初のニューロンの種 | 公開 |
| 2 | [直線一本では足りない — 多層パーセプトロンと誤差逆伝播法](w02_mlp_backprop.ja.html) | 隠れ層の回路板 | 公開 |
| 3 | [道具を手にする — テンソルとフレームワーク](w03_tensor_framework.ja.html) | テンソルの作業台 | 公開 |
| 4 | [下る道を選ぶ — 勾配降下法・学習率・初期化](w04_gradient_descent.ja.html) | 学習速度のダイヤル | 公開 |
| 5 | [丸暗記せず、より当てる — オプティマイザと正則化](w05_optimizer_regularization.ja.html) | 枝刈りのハサミ | 公開 |
| 6 | [走査するフィルタ — 畳み込みとプーリング](w06_convolution.ja.html) | 複眼レンズ | 公開 |
| 7 | [最初のCNN — LeNet-5](w07_lenet5.ja.html) | 数字を読む目のチップ | 公開 |
| **8** | [**中間ボス — 初出勤の試験**](w08_midterm_boss.ja.html)（シア版 vs モア版のハル） · [正解・配点](answers.ja.html) | — | 公開 |
| 9 | [経験を借りる — CNNの系譜と転移学習](w09_cnn_family_transfer.ja.html) | 経験のアルバム | 公開 |
| 10 | [要約して覚え、思い出す — オートエンコーダとGAN](w10_autoencoder_gan.ja.html) | 夢のプロジェクター | 公開 |
| 11 | [時間の中で覚え、忘れる — RNN・LSTM・GRU](w11_rnn_lstm_gru.ja.html) | 時間メモ帳と消しゴム | 公開 |
| 12 | 聞いて理解してから話す — PyTorch・テキスト・エンコーダ-デコーダ](w12_pytorch_text_seq2seq.ja.html) | 通訳ヘッドセット | 公開 |
| 13 | 必要なところに注意を向ける — Transformerの構造と組み立て](w13_transformer.ja.html) | 注意のスポットライト | 公開 |
| 14 | 次の言葉を予想しながら会話する — GPTからChatGPTまで](w14_gpt_chatgpt.ja.html) | 会話エンジン | 公開 |
| **15** | [**最終ボス — ひとりでハル勤務**](w15_final_boss.ja.html)（シア版 vs モア版のハル、ハルの同意） · [正解・配点](answers_final.ja.html) | — | 公開 |

## 👥 研究室のみなさん

| 名前 | このシリーズでの役割 |
|---|---|
| 博士 | 仮想のハルを作ることに誰より関心。概念を解き、判定は数字で |
| 助手（ハル） | 自分をまねた仮想人間にパニック。それでも実験を自分で回し、難しい記号を代わりに尋ねる |
| ショウジョウバエ研究員 | 暴走① 「ニューロン一つから！」基準線と初めて見るデータで確かめ、毎週次週の問いを出す |
| 主算ボット | 暴走② 「いちばん大きく、一度に！」試験週の評価団長 |
| シア · モア | インターン。それぞれシア版・モア版のハルを組み立て、中間・期末で競う |
| X1 · X2 · X3 | シルエットのエキストラ。魚市場の選別工場（X1）、金融・セキュリティ（X2）、サービス・メディア（X3）の出勤ミションの依頼人 |

## 🧑‍🏫 講義をされる方へ

ウェブページは一人で読む教材なので、授業時間は決めていません。[講義スライド指針書](https://adminmrobo.github.io/deep_learning_class_lab/lecture_kit.ja.html)で週・講義時間（50〜180分）・実習の割合・聴衆・作りたい形式を選ぶと、その時間に合わせたスライド制作指針書（マークダウン）を作ります。スライド数、区間ごとの時間割、スライドごとに入れる内容と発表者ノート、実習の進行表が入っており、時間が短くても式 ↔ コードのスライドは省きません。

## 💻 コードの実行（Colab）

`notebooks/` フォルダのノート（例: `w01_perceptron.ipynb`）を [Colab](https://colab.research.google.com/) に上げ、上から順に実行してください。データはGitHubから直接読みます。ページの「実行結果」の箱と同じ数字が出るはずです。

## 📊 データ

| ファイル | 内容 |
|---|---|
| `data/fish_market_full.csv` | 魚7種159匹 — 種、重さ（g）、長さ三つ（cm）、高さ（cm）、幅（cm）。出典: [ml_project_lab](https://github.com/adminmrobo/ml_project_lab) |
| `data/airline_passengers.csv` | 1949〜1960年の月別国際線旅客数（千人）。11週で使用 |

## 📁 フォルダ

```
index.html                  처음 화면 (프롤로그 · 식구 · 두뇌 조립 현황 · 15주 지도)
w01_why_deep_learning.html  1주
w02_mlp_backprop.html       2주
w03_tensor_framework.html   3주
w04_gradient_descent.html   4주
w05_optimizer_regularization.html   5주
w06_convolution.html   6주
w07_lenet5.html   7주
w08_midterm_boss.html   8주 중간 보스
answers.html   8주 교수용 정답·배점
w09_cnn_family_transfer.html   9주
w10_autoencoder_gan.html   10주
w11_rnn_lstm_gru.html   11주
w12_pytorch_text_seq2seq.html   12주
w13_transformer.html   13주
w14_gpt_chatgpt.html   14주
w15_final_boss.html    15주 기말
answers_final.html     기말 정답·배점(교수용)
lecture_kit.html            강의 슬라이드 지침서 만들기 (강의 시간 선택)
notebooks/                  주차별 실습 노트북 (실행 결과 포함)
data/                       공통 데이터
assets/avatar/              캐릭터 표정 그림
assets/img/                 공유 미리보기 등
src/                        빌드 코드 (build.py · page_*.py · code_w*.py · engine_w*.js · brain.js · style.css · items.py)
IMG_PROMPTS.md              그림 요청 지시문
```

作り直し: `cd src && python3 make_nb.py 01 && python3 build.py`

## 📄 ライセンス · 出典表記

文章とコードは [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/deed.en) です。キャラクターの絵（博士、助手ハル、ショウジョウバエ研究員、主算ボット、インターンのシア・モア、X1・X2・X3）は著作権者の許可なく再利用できません。

出典の表記例：「ハルボット 2 · 脳編 — 15週 ディープラーニング基本書」、Ahn Sangsun（(株)M-Robo）、https://adminmrobo.github.io/deep_learning_class_lab/index.ja.html 、CC BY-NC 4.0

---

<a id="uz"></a>

# Haru-2 · miya qismi — 15 haftalik chuqur o‘rganish asosiy darsligi

Meva pashshasi tadqiqotchisi va Xisobchi bot jinnilik qilishdi. Yordamchi Haruni andoza qilgan virtual odam **Haru-2** miyasini yasamoqchi bo‘lishdi. Haru vahimaga tushdi, Doktor “bu tadqiqot mavzusi” deb ko‘zlari yonib ketdi. Stajyorlar Sia va Moa Haru opasi yana bitta bo‘lishidan xursand bo‘lishdi, siluet X1, X2, X3 esa yuzli yangi NPC’lardan hayratga tushdi.

Bu kitob o‘sha miyani **bitta neyrondan GPT gacha** 15 hafta davomida yig‘ib, chuqur o‘rganishni noldan o‘rgatadigan interaktiv veb darslikdir. Hech narsa o‘rnatmasdan, brauzerda tugmani bossangiz rasm va raqamlar birga o‘zgaradi.

- **Ko‘rish** https://adminmrobo.github.io/deep_learning_class_lab/index.uz.html
- **Oldingi qism** [Haru-1 · AI agentining rasmiy xususiyatlar qo‘llanmasi](https://adminmrobo.github.io/agentic_ai_crash_guide/)
- **Muallif** Ahn Sangsun ((M-Robo MCHJ rahbari) · [Tanishuv](https://adminmrobo.github.io/who_am_i/who_am_i.html) · [www.ahnboat.xyz](https://www.ahnboat.xyz)
- **Litsenziya** Matn va kod CC BY-NC 4.0 (personaj rasmlari bundan mustasno)

## Til

Bu seriya koreys tilidagi asl nusxasi va 6 ta chet tili tarjimasi bilan o‘qiladi.

- Tanlash: sahifaning eng yuqori menyusidagi 🌐 til tanlash qutisi yoki pastki o‘ng burchakdagi 🌐 bannerdan tanlang. Tanlangan til brauzerda eslab qolinadi.
- Avtomatik o‘tish: koreyscha sahifaga birinchi marta kirganda, brauzer tili qo‘llab-quvvatlanadigan bo‘lsa, o‘sha tildagi nusxaga o‘tkaziladi. Tarjima manzili orqali kirilsa, shu sahifa ochiladi.
- Manzil oxiriga `?lang=en` kabi qo‘shsangiz, o‘sha tilda to‘g‘ridan-to‘g‘ri ochiladi.
- Tilli fayllar `nom.tilkodi.html` ko‘rinishida.

<!-- i18n:langtable -->
| Til | Fayl nomi | To‘g‘ridan-to‘g‘ri ochish |
|---|---|---|
| 한국어 | `index.html` | [Ochish](https://adminmrobo.github.io/deep_learning_class_lab/index.html) |
| English | `index.en.html` | [Ochish](https://adminmrobo.github.io/deep_learning_class_lab/index.en.html) |
| 中文 | `index.zh.html` | [Ochish](https://adminmrobo.github.io/deep_learning_class_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Ochish](https://adminmrobo.github.io/deep_learning_class_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Ochish](https://adminmrobo.github.io/deep_learning_class_lab/index.uz.html) |
| Русский | `index.ru.html` | [Ochish](https://adminmrobo.github.io/deep_learning_class_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Ochish](https://adminmrobo.github.io/deep_learning_class_lab/index.vi.html) |
<!-- /i18n:langtable -->

## 🚀 Darhol boshlash

1. [Bosh sahifada](https://adminmrobo.github.io/deep_learning_class_lab/index.uz.html) kirish qismini o‘qing.
2. [1-hafta · Nega chuqur o‘rganish](https://adminmrobo.github.io/deep_learning_class_lab/w01_why_deep_learning.uz.html) ga kiring. Vaqtingiz kam bo‘lsa, eng yuqoridagi **qisqa yo‘l**ni kuzatishingiz mumkin.
3. Har hafta oxiridagi testga to‘g‘ri javob bersangiz, Haru-2 ga miya qismi o‘rnatiladi va Haruning vahima o‘lchagichi pasayadi.

## Bu kitobning shartnomasi — formula ↔ kod

Har bir bosqichda **formula ↔ kod moslik jadvali** bor. Formuladagi har bir belgi kodning qaysi qatoriga mos kelishini ko‘rsatadi va o‘sha kod noutbukda haqiqatan ishga tushirilgan natija bilan birga beriladi. Sahifadagi raqamlarning hammasi ishga tushirish natijasidir.

## 🗺 15 haftalik mundarija

Birinchi yarmi (1–7-hafta) **sezgi — qanday tanish**, ikkinchi yarmi (9–14-hafta) **idrok — tanilgan narsani eslab qolish, eslash va gapirish** haqida. Oldingi haftaning cheklovi keyingi haftaning savoliga aylanadi.

| Hafta | Sarlavha | Miya qismi | Holat |
|---|---|---|---|
| 1 | [Nega chuqur o‘rganish — qoidalar bilan topib bo‘lmaydi](w01_why_deep_learning.uz.html) | Birinchi neyron urug‘i | Ochiq |
| 2 | [Bitta to‘g‘ri chiziq yetmaydi — ko‘p qatlamli perseptron va teskari tarqalish](w02_mlp_backprop.uz.html) | Yashirin qatlam platasi | Ochiq |
| 3 | [Vositani qo‘lga olish — tenzor va freymvork](w03_tensor_framework.uz.html) | Tenzor ish stoli | Ochiq |
| 4 | [Pastga tushish yo‘lini tanlash — gradiyent tushish, o‘rganish tezligi, initsializatsiya](w04_gradient_descent.uz.html) | O‘rganish tezligi tugmasi | Ochiq |
| 5 | [Kamroq yodlab ko‘proq topish — optimizator va muntazamlashtirish](w05_optimizer_regularization.uz.html) | Shoxlarni kesuvchi qaychi | Ochiq |
| 6 | [Ko‘zdan kechiruvchi filtr — konvolyutsiya va pooling](w06_convolution.uz.html) | Ko‘p ko‘zli linza | Ochiq |
| 7 | [Birinchi CNN — LeNet-5](w07_lenet5.uz.html) | Raqam o‘qiydigan ko‘z chip | Ochiq |
| **8** | [**O‘rta boss — birinchi ish kuni imtihoni**](w08_midterm_boss.uz.html) (Sia varianti vs Moa varianti Haru) · [Javoblar va ball](answers.uz.html) | — | Ochiq |
| 9 | [Tajribani qarz olish — CNN avlodlari va transfer o‘rganish](w09_cnn_family_transfer.uz.html) | Tajriba albomi | Ochiq |
| 10 | [Qisqartirib eslab qolish va eslash — avtoenkoder va GAN](w10_autoencoder_gan.uz.html) | Tush proyektori | Ochiq |
| 11 | [Vaqt ichida eslab qolish va unutish — RNN·LSTM·GRU](w11_rnn_lstm_gru.uz.html) | Vaqt daftari va oʻchirgich | Ochiq |
| 12 | [Eshitib tushunib keyin gapirish — PyTorch, matn, kodlovchi-dekoder](w12_pytorch_text_seq2seq.uz.html) | Tarjima quloqchini | Ochiq |
| 13 | [Kerakli joyga e’tibor qaratish — transformer tuzilishi va yig‘ish](w13_transformer.uz.html) | E’tibor projektori | Ochiq |
| 14 | [Keyingi so‘zni oldindan kutib suhbat — GPTdan ChatGPTgacha](w14_gpt_chatgpt.uz.html) | Suhbat dvigateli | Ochiq |
| **15** | [**Yakuniy boss — Haru bir o‘zi ish kuni**](w15_final_boss.uz.html) (Sia varianti vs Moa varianti Haru, Haruning roziligi) · [Javoblar va ball](answers_final.uz.html) | — | Ochiq |

## 👥 Laboratoriya oila a’zolari

| Ism | Bu seriyada |
|---|---|
| Doktor | Virtual Haru yasashga hammadan ko‘p qiziqadi. Tushunchalarni tushuntiradi, hukmni raqam bilan beradi |
| Yordamchi (Haru) | O‘zini andoza qilgan virtual odamdan vahimaga tushadi. Shunga qaramay tajribalarni o‘zi ishga tushiradi va murakkab belgilarni so‘rab turadi |
| Meva pashshasi tadqiqotchisi | Jinnilik ① “Avval bitta neyron!” Asos va yangi ma’lumot bilan tekshiradi, har hafta keyingi hafta savolini beradi |
| Xisobchi bot | Jinnilik ② “Eng katta, bir zarbada!” Test haftalarining baholash boshlig‘i |
| Sia · Moa | Stajyorlar. Har biri o‘z Sia va Moa Harusini yig‘ib o‘rta va yakuniy imtihonda bellashadi |
| X1 · X2 · X3 | Siluet statistlar. Baliq saralash zavodi (X1), moliya va xavfsizlik (X2), xizmat va media (X3) mijozlari ish kuni topshiriqlarini beradi |

## 🧑‍🏫 Ma’ruzachiga

Veb sahifa mustaqil o‘qiladigan darslik bo‘lgani uchun dars vaqtini belgilamadik. [Ma’ruza slaydi ko‘rsatmasi](https://adminmrobo.github.io/deep_learning_class_lab/lecture_kit.uz.html) sahifasida hafta, ma’ruza vaqti (50–180 daqiqa), amaliyot ulushi, tinglovchilar va yaratiladigan shaklni tanlasangiz, shu vaqtga moslangan slayd tuzish ko‘rsatmasi (markdown) yaratiladi. Slaydlar soni, bosqichlar bo‘yicha vaqt jadvali, har bir slaydga kiradigan mazmun va ma’ruzachi izohlari, amaliyot jadvali bo‘ladi. Vaqt qisqa bo‘lsa ham formula ↔ kod slaydlari olib tashlanmaydi.

## 💻 Kodni ishga tushirish (Colab)

`notebooks/` papkasidagi noutbukni (masalan, `w01_perceptron.ipynb`) [Colab](https://colab.research.google.com/) ga yuklab, tepadan boshlab ishga tushiring. Ma’lumot GitHubdan to‘g‘ridan-to‘g‘ri o‘qiladi. Sahifadagi “Ishga tushirish natijasi” qutisidagi bilan bir xil raqamlar chiqishi kerak.

## 📊 Ma’lumotlar

| Fayllar | Mazmun |
|---|---|
| `data/fish_market_full.csv` | 7 turdagi 159 ta baliq — tur, og‘irlik (g), uzunlik uchta (sm), balandlik (sm), kenglik (sm). Manba: [ml_project_lab](https://github.com/adminmrobo/ml_project_lab) |
| `data/airline_passengers.csv` | 1949–1960 yillardagi oylik xalqaro reys yo‘lovchilari soni (ming kishi). 11-haftada ishlatiladi |

## 📁 Papkalar

```
index.html                  처음 화면 (프롤로그 · 식구 · 두뇌 조립 현황 · 15주 지도)
w01_why_deep_learning.html  1주
w02_mlp_backprop.html       2주
w03_tensor_framework.html   3주
w04_gradient_descent.html   4주
w05_optimizer_regularization.html   5주
w06_convolution.html   6주
w07_lenet5.html   7주
w08_midterm_boss.html   8주 중간 보스
answers.html   8주 교수용 정답·배점
w09_cnn_family_transfer.html   9주
w10_autoencoder_gan.html   10주
w11_rnn_lstm_gru.html   11주
w12_pytorch_text_seq2seq.html   12주
w13_transformer.html   13주
w14_gpt_chatgpt.html   14주
w15_final_boss.html    15주 기말
answers_final.html     기말 정답·배점(교수용)
lecture_kit.html            강의 슬라이드 지침서 만들기 (강의 시간 선택)
notebooks/                  주차별 실습 노트북 (실행 결과 포함)
data/                       공통 데이터
assets/avatar/              캐릭터 표정 그림
assets/img/                 공유 미리보기 등
src/                        빌드 코드 (build.py · page_*.py · code_w*.py · engine_w*.js · brain.js · style.css · items.py)
IMG_PROMPTS.md              그림 요청 지시문
```

Qayta yaratish: `cd src && python3 make_nb.py 01 && python3 build.py`

## 📄 Litsenziya · manba ko‘rsatish

Matn va kod [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/deed.en) asosida. Personaj rasmlari (Doktor, Yordamchi Haru, Meva pashshasi tadqiqotchisi, Xisobchi bot, stajyorlar Sia va Moa, X1·X2·X3) mualliflik huquqi egasining ruxsatisiz qayta ishlatilishi mumkin emas.

Manba koʻrsatish namunasi: «HaruBot 2 · Miya qismi — 15 haftalik chuqur oʻrganish asosiy qoʻllanma», Ahn Sangsun ((Ltd.) M-Robo), https://adminmrobo.github.io/deep_learning_class_lab/index.uz.html , CC BY-NC 4.0

---

<a id="ru"></a>

# Хару-2 · мозг — базовый учебник по глубокому обучению, 15 недель

Исследователь-дрозофила и АбаБот сошли с ума. Они хотят создать мозг виртуального человека **Хару-2** по образцу ассистента Хару. Хару в панике, Доктор говорит «это тема для исследования» и блестит глазами. Стажёрки Сия и Моа в восторге, что у них появился старший коллега Хару, а силуэты X1, X2 и X3 растроганы новыми NPC с лицами.

Эта книга — интерактивный веб-учебник: за 15 недель шаг за шагом собираем этот мозг, от **одного нейрона до GPT**, и учим глубокое обучение с нуля. Ничего устанавливать не нужно: нажимаете кнопки в браузере, и рисунки и числа меняются вместе.

- **Открыть** https://adminmrobo.github.io/deep_learning_class_lab/index.ru.html
- **Предыдущая часть** [Хару-1 · официальный гид по свойствам ИИ-агентов](https://adminmrobo.github.io/agentic_ai_crash_guide/)
- **Автор** Ан Сансон (генеральный директор M-Robo) · [О себе](https://adminmrobo.github.io/who_am_i/who_am_i.html) · [www.ahnboat.xyz](https://www.ahnboat.xyz)
- **Лицензия** тексты и код CC BY-NC 4.0 (кроме изображений персонажей)

## Языки

Эту серию можно читать на корейском оригинале и на шести иностранных переводах.

- Как выбрать: в верхнем меню выберите поле 🌐 Язык или баннер 🌐 в правом нижнем углу. Выбранный язык запоминается в браузере.
- Автоматический переход: при первом заходе на корейскую страницу, если язык браузера поддерживается, вас перенаправит на перевод. Если вы открыли адрес перевода, он откроется как есть.
- Чтобы сразу открыть нужный язык, добавьте в конец адреса что-то вроде `?lang=en`.
- Файлы переводов называются `имя.код_языка.html`.

<!-- i18n:langtable -->
| Языки | Имя файла | Открыть |
|---|---|---|
| 한국어 | `index.html` | [Открыть](https://adminmrobo.github.io/deep_learning_class_lab/index.html) |
| English | `index.en.html` | [Открыть](https://adminmrobo.github.io/deep_learning_class_lab/index.en.html) |
| 中文 | `index.zh.html` | [Открыть](https://adminmrobo.github.io/deep_learning_class_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Открыть](https://adminmrobo.github.io/deep_learning_class_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Открыть](https://adminmrobo.github.io/deep_learning_class_lab/index.uz.html) |
| Русский | `index.ru.html` | [Открыть](https://adminmrobo.github.io/deep_learning_class_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Открыть](https://adminmrobo.github.io/deep_learning_class_lab/index.vi.html) |
<!-- /i18n:langtable -->

## 🚀 Быстрый старт

1. Начните с [главной страницы](https://adminmrobo.github.io/deep_learning_class_lab/index.ru.html) и прочитайте пролог.
2. Затем перейдите к [Неделя 1 · Зачем глубокое обучение](https://adminmrobo.github.io/deep_learning_class_lab/w01_why_deep_learning.ru.html). Если времени мало, достаточно пройти **короткий путь** в самом верху.
3. Каждая неделя заканчивается викториной. Правильный ответ ставит на Хару-2 деталь мозга, и паника Хару снижается.

## Правило этой книги — формула ↔ код

На каждом шаге есть **таблица соответствия формула ↔ код**. Она показывает, какой символ формулы соответствует какой строке кода, а код дан вместе с результатом, полученным в ноутбуке. Все числа на страницах — результаты запусков.

## 🗺 Оглавление на 15 недель

Первая половина (недели 1–7) — **ощущение: как мы что-то распознаём**; вторая (недели 9–14) — **познание: запоминаем, вспоминаем и говорим ли то, что распознали**. Ограничение предыдущей недели становится вопросом следующей.

| Неделя | Название | Деталь мозга | Статус |
|---|---|---|---|
| 1 | [Зачем глубокое обучение — правила не угадают](w01_why_deep_learning.ru.html) | Зерно первого нейрона | Открыто |
| 2 | [Одной прямой мало — многослойный перцептрон и обратное распространение](w02_mlp_backprop.ru.html) | Плата скрытого слоя | Открыто |
| 3 | [Берём инструмент в руки — тензоры и фреймворки](w03_tensor_framework.ru.html) | Тензорный верстак | Открыто |
| 4 | [Выбираем путь вниз — градиентный спуск, скорость обучения, инициализация](w04_gradient_descent.ru.html) | Регулятор скорости обучения | Открыто |
| 5 | [Запоминать меньше, угадывать лучше — оптимизаторы и регуляризация](w05_optimizer_regularization.ru.html) | Ножницы для обрезки ветвей | Открыто |
| 6 | [Фильтр, который скользит по изображению — свёртка и пулинг](w06_convolution.ru.html) | Фасеточная линза | Открыто |
| 7 | [Первая CNN — LeNet-5](w07_lenet5.ru.html) | Глаз для чтения цифр | Открыто |
| **8** | [**Промежуточный босс — экзамен первого рабочего дня**](w08_midterm_boss.ru.html) (Сия против Моа-Хару) · [Ответы и баллы](answers.ru.html) | — | Открыто |
| 9 | [Берём чужой опыт — семейство CNN и transfer learning](w09_cnn_family_transfer.ru.html) | Альбом опыта | Открыто |
| 10 | [Запоминать через сжатие и вспоминать — автоэнкодеры и GAN](w10_autoencoder_gan.ru.html) | Проектор снов | Открыто |
| 11 | [Помнить и забывать во времени — RNN, LSTM, GRU](w11_rnn_lstm_gru.ru.html) | Записная бумажка с ластиком | Открыто |
| 12 | [Выслушать, понять, потом говорить — PyTorch, текст, encoder-decoder](w12_pytorch_text_seq2seq.ru.html) | Переводческая гарнитура | Открыто |
| 13 | [Уделять внимание там, где нужно — структура трансформера и сборка](w13_transformer.ru.html) | Прожектор внимания | Открыто |
| 14 | [Говорить, предугадывая следующее слово — от GPT до ChatGPT](w14_gpt_chatgpt.ru.html) | Движок диалога | Открыто |
| **15** | [**Финальный босс — один день работы в одиночку**](w15_final_boss.ru.html) (Хару-Сия против Хару-Моа, согласие Хару) · [Ответы и баллы](answers_final.ru.html) | — | Открыто |

## 👥 Сотрудники лаборатории

| Имя | Роль в этой серии |
|---|---|
| Доктор | Больше всех увлечён созданием виртуального Хару. Объясняет понятия, а вердикты выносит по цифрам |
| Ассистент (Хару) | Запаниковала, увидев свою виртуальную копию. Тем не менее сама запускает опыты и помогает разобраться в сложных символах |
| Исследователь-дрозофила | Безумие ① «Сначала один нейрон!» Проверяет на базовой линии и на новых данных, каждую неделю задаёт вопрос на следующую |
| АбаБот | Безумие ② «Сразу самое большое, и всё вместе!» Судья по тестовым неделям |
| Сия · Моа | Стажёрки. Каждая собирает своего Хару — Сию и Моа — и они соревнуются на промежуточном и финальном экзаменах |
| X1 · X2 · X3 | Силуэты-статисты. X1 — сортировочная фабрика морепродуктов, X2 — финансы и безопасность, X3 — сервисы и медиа: заказчики задач на выход на работу |

## 🧑‍🏫 Для преподавателей

Веб-страницы — учебник для самостоятельного чтения, поэтому время занятий не задано. В [руководстве по слайдам](https://adminmrobo.github.io/deep_learning_class_lab/lecture_kit.ru.html) выберите номер недели, длительность занятия (50–180 минут), долю практики, аудиторию и формат — и получите руководство по созданию слайдов (Markdown) под это время. Там есть число слайдов, тайминг по блокам, содержание каждого слайда и заметки докладчика, план практики. Даже при коротком занятии слайды «формула ↔ код» не выпадут.

## 💻 Запуск кода (Colab)

Загрузите ноутбук из папки `notebooks/` (например, `w01_perceptron.ipynb`) в [Colab](https://colab.research.google.com/) и запускайте сверху вниз. Данные читаются прямо с GitHub. Должны получиться те же числа, что в окне «Результат запуска» на странице.

## 📊 Данные

| Файлы | Содержание |
|---|---|
| `data/fish_market_full.csv` | 159 рыб 7 видов — вид, вес (г) и три размера (см): длина, высота, ширина. Источник: [ml_project_lab](https://github.com/adminmrobo/ml_project_lab) |
| `data/airline_passengers.csv` | Помесячное число пассажиров международных рейсов, 1949–1960 (тыс. человек). Используется на 11-й неделе |

## 📁 Папки

```
index.html                  처음 화면 (프롤로그 · 식구 · 두뇌 조립 현황 · 15주 지도)
w01_why_deep_learning.html  1주
w02_mlp_backprop.html       2주
w03_tensor_framework.html   3주
w04_gradient_descent.html   4주
w05_optimizer_regularization.html   5주
w06_convolution.html   6주
w07_lenet5.html   7주
w08_midterm_boss.html   8주 중간 보스
answers.html   8주 교수용 정답·배점
w09_cnn_family_transfer.html   9주
w10_autoencoder_gan.html   10주
w11_rnn_lstm_gru.html   11주
w12_pytorch_text_seq2seq.html   12주
w13_transformer.html   13주
w14_gpt_chatgpt.html   14주
w15_final_boss.html    15주 기말
answers_final.html     기말 정답·배점(교수용)
lecture_kit.html            강의 슬라이드 지침서 만들기 (강의 시간 선택)
notebooks/                  주차별 실습 노트북 (실행 결과 포함)
data/                       공통 데이터
assets/avatar/              캐릭터 표정 그림
assets/img/                 공유 미리보기 등
src/                        빌드 코드 (build.py · page_*.py · code_w*.py · engine_w*.js · brain.js · style.css · items.py)
IMG_PROMPTS.md              그림 요청 지시문
```

Пересборка: `cd src && python3 make_nb.py 01 && python3 build.py`

## 📄 Лицензия · указание источника

Тексты и код — [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/deed.en). Изображения персонажей (Доктор, ассистент Хару, Исследователь-дрозофила, АбаБот, стажёрки Сия и Моа, X1, X2, X3) нельзя использовать повторно без разрешения правообладателя.

Пример указания источника: «ХАРУ-бот 2 · Часть Мозг — 15-недельное базовое руководство по глубокому обучению», Ahn Sangsun ((ООО) M-Robo), https://adminmrobo.github.io/deep_learning_class_lab/index.ru.html , CC BY-NC 4.0

---

<a id="vi"></a>

# Haru-bot 2 · Bản bộ não — Sách giáo khoa học sâu 15 tuần

Nhà nghiên cứu Ruồi giấm và AbaBot đã phát điên. Họ định tạo **Haru-bot 2**, một nhân vật ảo mô phỏng trợ lý Haru, và xây bộ não cho nó. Haru hoảng loạn, còn Tiến sĩ thì mắt sáng lên: 'Đây là đề tài nghiên cứu!'. Thực tập sinh Sia và Moa vui mừng vì sẽ có thêm một đàn chị Haru, còn các bóng đen X1·X2·X3 thì xúc động trước NPC mới có khuôn mặt.

Cuốn sách này là giáo trình web tương tác để lắp ráp bộ não đó **từ một nơ-ron đến GPT** trong 15 tuần, học học sâu từ đầu. Không cần cài đặt gì, chỉ cần bấm nút trên trình duyệt là hình vẽ và con số cùng thay đổi.

- **Xem** https://adminmrobo.github.io/deep_learning_class_lab/index.vi.html
- **Phần trước** [Haru-bot 1 · Hướng dẫn thuộc tính chính thức của tác nhân AI](https://adminmrobo.github.io/agentic_ai_crash_guide/)
- **Tác giả** Ahn Sangsun (Giám đốc (Cty) M-Robo) · [Giới thiệu](https://adminmrobo.github.io/who_am_i/who_am_i.html) · [www.ahnboat.xyz](https://www.ahnboat.xyz)
- **Giấy phép** Văn bản và mã theo CC BY-NC 4.0 (trừ tranh nhân vật)

## Ngôn ngữ

Bộ sách này có thể xem bằng bản gốc tiếng Hàn và 6 bản ngoại ngữ.

- Cách chọn: chọn trong hộp 🌐 Ngôn ngữ ở menu trên cùng hoặc băng 🌐 góc dưới bên phải. Ngôn ngữ đã chọn được trình duyệt ghi nhớ.
- Tự chuyển: lần đầu vào trang tiếng Hàn, nếu ngôn ngữ trình duyệt được hỗ trợ thì chuyển sang bản ngôn ngữ đó. Nếu vào bằng địa chỉ bản dịch thì mở đúng bản đó.
- Thêm `?lang=en` vào cuối địa chỉ để mở ngay bằng ngôn ngữ đó.
- Tệp bản ngôn ngữ có dạng `tên.mã_ngôn_ngữ.html`.

<!-- i18n:langtable -->
| Ngôn ngữ | Tên tệp | Xem ngay |
|---|---|---|
| 한국어 | `index.html` | [Xem ngay](https://adminmrobo.github.io/deep_learning_class_lab/index.html) |
| English | `index.en.html` | [Xem ngay](https://adminmrobo.github.io/deep_learning_class_lab/index.en.html) |
| 中文 | `index.zh.html` | [Xem ngay](https://adminmrobo.github.io/deep_learning_class_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Xem ngay](https://adminmrobo.github.io/deep_learning_class_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Xem ngay](https://adminmrobo.github.io/deep_learning_class_lab/index.uz.html) |
| Русский | `index.ru.html` | [Xem ngay](https://adminmrobo.github.io/deep_learning_class_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Xem ngay](https://adminmrobo.github.io/deep_learning_class_lab/index.vi.html) |
<!-- /i18n:langtable -->

## 🚀 Bắt đầu ngay

1. Đọc phần mở đầu ở [trang đầu](https://adminmrobo.github.io/deep_learning_class_lab/index.vi.html).
2. Vào [Tuần 1 · Vì sao là học sâu](https://adminmrobo.github.io/deep_learning_class_lab/w01_why_deep_learning.vi.html). Nếu bận thì chỉ cần đi theo **đường tắt** ở đầu trang.
3. Mỗi tuần, trả lời đúng quiz cuối bài sẽ lắp một linh kiện não vào Haru-bot 2, và thanh hoảng loạn của Haru giảm xuống.

## Cam kết của cuốn sách — công thức ↔ mã

Mỗi bước đều có **bảng đối chiếu công thức ↔ mã**. Nó chỉ ra từng ký hiệu trong công thức tương ứng với dòng mã thứ mấy, và kèm theo mã đó cùng kết quả đã chạy thực tế trên notebook. Mọi con số trên trang đều là kết quả chạy.

## 🗺 Mục lục 15 tuần

Nửa đầu (tuần 1~7) là **cảm giác — nhận ra bằng cách nào**, nửa sau (tuần 9~14) là **nhận thức — ghi nhớ, nhớ lại và nói bằng cái đã nhận ra**. Giới hạn của tuần trước trở thành câu hỏi của tuần sau.

| Tuần | Tiêu đề | Linh kiện não | Trạng thái |
|---|---|---|---|
| 1 | [Vì sao là học sâu — quy tắc không đoán nổi](w01_why_deep_learning.vi.html) | Hạt giống neuron đầu tiên | Mở |
| 2 | [Một đường thẳng là chưa đủ — perceptron nhiều lớp và lan truyền ngược](w02_mlp_backprop.vi.html) | Bảng mạch lớp ẩn | Mở |
| 3 | [Cầm công cụ trong tay — tensor và framework](w03_tensor_framework.vi.html) | Bàn tensor | Mở |
| 4 | [Chọn đường đi xuống — hạ gradient·tốc độ học·khởi tạo](w04_gradient_descent.vi.html) | Núm tốc độ học | Mở |
| 5 | [Nhớ ít hơn mà đoán đúng hơn — bộ tối ưu và điều chuẩn](w05_optimizer_regularization.vi.html) | Kéo tỉa nhánh | Mở |
| 6 | [Bộ lọc quét qua — tích chập và gộp](w06_convolution.vi.html) | Thấu kính mắt kép | Mở |
| 7 | [CNN đầu tiên — LeNet-5](w07_lenet5.vi.html) | Con chip mắt đọc số | Mở |
| **8** | [**Boss giữa kỳ — kỳ thi ngày đầu đi làm**](w08_midterm_boss.vi.html) (Sia-bản vs Moa-bản Haru) · [Đáp án·thang điểm](answers.vi.html) | — | Mở |
| 9 | [Mượn kinh nghiệm — dòng họ CNN và học chuyển giao](w09_cnn_family_transfer.vi.html) | Album kinh nghiệm | Mở |
| 10 | [Tóm tắt để ghi nhớ và nhớ lại — autoencoder và GAN](w10_autoencoder_gan.vi.html) | Máy chiếu giấc mơ | Mở |
| 11 | [Nhớ và quên theo thời gian — RNN·LSTM·GRU](w11_rnn_lstm_gru.vi.html) | Sổ ghi nhớ thời gian và tẩy | Mở |
| 12 | [Nghe, hiểu rồi nói — PyTorch·văn bản·encoder-decoder](w12_pytorch_text_seq2seq.vi.html) | Tai nghe phiên dịch | Mở |
| 13 | [Chú ý đúng chỗ cần — cấu trúc và lắp ráp Transformer](w13_transformer.vi.html) | Đèn sân khấu chú ý | Mở |
| 14 | [Trò chuyện đoán trước lời tiếp theo — từ GPT đến ChatGPT](w14_gpt_chatgpt.vi.html) | Động cơ hội thoại | Mở |
| **15** | [**Boss cuối — làm việc một ngày một mình**](w15_final_boss.vi.html) (Sia-bản vs Moa-bản Haru, sự đồng ý của Haru) · [Đáp án·thang điểm](answers_final.vi.html) | — | Mở |

## 👥 Các thành viên phòng nghiên cứu

| Tên | Trong bộ này |
|---|---|
| Tiến sĩ | Quan tâm nhất đến việc tạo ra Haru ảo. Giải thích khái niệm, phán quyết bằng số |
| Trợ lý (Haru) | Hoảng loạn vì bị mô phỏng thành người ảo. Nhưng vẫn tự chạy thí nghiệm và hỏi thay những ký hiệu khó |
| Nhà nghiên cứu Ruồi giấm | Phát điên ① "Từ một nơ-ron!" Kiểm chứng bằng đường cơ sở và dữ liệu chưa thấy, mỗi tuần đặt câu hỏi cho tuần sau |
| AbaBot | Phát điên ② "To nhất, một lần!" Trưởng ban chấm điểm các tuần thi |
| Sia · Moa | Thực tập sinh. Mỗi người lắp Haru bản Sia và bản Moa, thi đấu giữa kỳ và cuối kỳ |
| X1 · X2 · X3 | Bóng đen phụ. Người ủy thác nhiệm vụ đi làm: nhà máy phân loại hải sản (X1), tài chính·bảo mật (X2), dịch vụ·truyền thông (X3) |

## 🧑‍🏫 Gửi giảng viên

Trang web là giáo trình để đọc một mình nên không định sẵn giờ học. Ở [hướng dẫn bộ slide bài giảng](https://adminmrobo.github.io/deep_learning_class_lab/lecture_kit.vi.html), bạn chọn tuần, thời lượng (50~180 phút), tỉ lệ thực hành, đối tượng và định dạng muốn làm, rồi nhận được hướng dẫn làm slide (markdown) đúng với thời gian đó. Gồm số slide, lịch thời gian theo từng phần, nội dung từng slide và ghi chú người thuyết trình, cùng bảng tiến trình thực hành. Dù thời gian ngắn cũng không bỏ slide công thức ↔ mã.

## 💻 Chạy mã (Colab)

Tải notebook trong thư mục `notebooks/` (ví dụ `w01_perceptron.ipynb`) lên [Colab](https://colab.research.google.com/) và chạy từ trên xuống. Dữ liệu được đọc trực tiếp từ GitHub. Kết quả phải ra các số giống hộp 'Kết quả chạy' của trang.

## 📊 Dữ liệu

| Tệp | Nội dung |
|---|---|
| `data/fish_market_full.csv` | 159 con cá 7 loài — loài, khối lượng (g), ba kích thước dài (cm), cao (cm), rộng (cm). Nguồn: [ml_project_lab](https://github.com/adminmrobo/ml_project_lab) |
| `data/airline_passengers.csv` | Số hành khách quốc tế theo tháng 1949~1960 (nghìn người). Dùng ở tuần 11 |

## 📁 Thư mục

```
index.html                  처음 화면 (프롤로그 · 식구 · 두뇌 조립 현황 · 15주 지도)
w01_why_deep_learning.html  1주
w02_mlp_backprop.html       2주
w03_tensor_framework.html   3주
w04_gradient_descent.html   4주
w05_optimizer_regularization.html   5주
w06_convolution.html   6주
w07_lenet5.html   7주
w08_midterm_boss.html   8주 중간 보스
answers.html   8주 교수용 정답·배점
w09_cnn_family_transfer.html   9주
w10_autoencoder_gan.html   10주
w11_rnn_lstm_gru.html   11주
w12_pytorch_text_seq2seq.html   12주
w13_transformer.html   13주
w14_gpt_chatgpt.html   14주
w15_final_boss.html    15주 기말
answers_final.html     기말 정답·배점(교수용)
lecture_kit.html            강의 슬라이드 지침서 만들기 (강의 시간 선택)
notebooks/                  주차별 실습 노트북 (실행 결과 포함)
data/                       공통 데이터
assets/avatar/              캐릭터 표정 그림
assets/img/                 공유 미리보기 등
src/                        빌드 코드 (build.py · page_*.py · code_w*.py · engine_w*.js · brain.js · style.css · items.py)
IMG_PROMPTS.md              그림 요청 지시문
```

Tạo lại: `cd src && python3 make_nb.py 01 && python3 build.py`

## 📄 Giấy phép · ghi nguồn

Văn bản và mã theo [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/deed.en). Tranh nhân vật (Tiến sĩ, trợ lý Haru, Nhà nghiên cứu Ruồi giấm, AbaBot, thực tập sinh Sia·Moa, X1·X2·X3) không được tái sử dụng khi chưa có sự cho phép của tác giả.

Ví dụ ghi nguồn: 「Haru bot 2 · Phần bộ não — Giáo trình học sâu tuần 15」, Ahn Sangsun (M-Robo), https://adminmrobo.github.io/deep_learning_class_lab/index.vi.html , CC BY-NC 4.0

---

<a id="zh"></a>

**[한국어](#ko) · [English](#en) · [中文](#zh) · [日本語](#ja) · [Oʻzbekcha](#uz) · [Русский](#ru) · [Tiếng Việt](#vi)**

---

<a id="ko"></a>

# 哈鲁Bot 2 · 大脑篇 — 15周深度学习基础教材

果蝇研究员和算盘宝发狂了。他们说要为模仿助手 Haru 的 **Haru2** 造一个大脑。Haru 陷入恐慌，博士则两眼放光地说“这是研究课题”。实习生西娅、茉雅为多了一位 Haru 前辈而兴奋，剪影 X1、X2、X3 则为有脸的新 NPC 感动。

本书带你用 15 周时间，从**一个神经元到 GPT**，一步步组装这个大脑，从零学习深度学习的交互式网页教材。无需安装，在浏览器里点按钮，图形和数字会一起变化。

- **访问** https://adminmrobo.github.io/deep_learning_class_lab/index.zh.html
- **前篇** [Haru1 · AI 代理官方属性指南](https://adminmrobo.github.io/agentic_ai_crash_guide/)
- **作者** Ahn Sangsun（(株)M-Robo CEO） · [简介](https://adminmrobo.github.io/who_am_i/who_am_i.html) · [www.ahnboat.xyz](https://www.ahnboat.xyz)
- **许可** 文字与代码 CC BY-NC 4.0（不含角色插画）

## 语言

本系列提供韩文原版和6个外文译本。

- 选择方法：在页面最上方菜单的 🌐 语言选择框，或右下角 🌐 横幅中选择。所选语言会记存在浏览器中。
- 自动切换：首次访问韩文页面时，如果浏览器语言是支持的语言，会自动切换到该语言版本。通过译本地址访问则直接打开。
- 在网址末尾加上 `?lang=en` 之类即可直接以该语言打开。
- 语言版文件名格式为 `名称.语言代码.html`。

<!-- i18n:langtable -->
| 语言 | 文件名 | 直接打开 |
|---|---|---|
| 한국어 | `index.html` | [直接打开](https://adminmrobo.github.io/deep_learning_class_lab/index.html) |
| English | `index.en.html` | [直接打开](https://adminmrobo.github.io/deep_learning_class_lab/index.en.html) |
| 中文 | `index.zh.html` | [直接打开](https://adminmrobo.github.io/deep_learning_class_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [直接打开](https://adminmrobo.github.io/deep_learning_class_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [直接打开](https://adminmrobo.github.io/deep_learning_class_lab/index.uz.html) |
| Русский | `index.ru.html` | [直接打开](https://adminmrobo.github.io/deep_learning_class_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [直接打开](https://adminmrobo.github.io/deep_learning_class_lab/index.vi.html) |
<!-- /i18n:langtable -->

## 🚀 立即开始

1. 从 [首页](https://adminmrobo.github.io/deep_learning_class_lab/index.zh.html) 阅读序言。
2. 进入 [第1周 · 为什么是深度学习](https://adminmrobo.github.io/deep_learning_class_lab/w01_why_deep_learning.zh.html)。时间紧的话，只跟着最上方的 **快速路线** 走也可以。
3. 每周末尾答对测验，Haru2 就会装上一个大脑零件，Haru 的恐慌槽也会下降。

## 本书的约定 — 公式 ↔ 代码

每个步骤都有 **公式 ↔ 代码对照表**：把公式中的每个符号对应到代码的第几行，并附上在笔记本中实际运行的结果。页面上的数字全部都是运行结果。

## 🗺 15周目录

前半（第1~7周）是 **感觉——如何辨认**，后半（第9~14周）是 **认知——如何记住、回忆并表达所辨认的内容**。前一周的局限成为下一周的问题。

| 周 | 标题 | 大脑零件 | 状态 |
|---|---|---|---|
| 1 | [为什么是深度学习 — 规则算不出来](w01_why_deep_learning.zh.html) | 第一个神经元种子 | 公开 |
| 2 | [一条直线不够 — 多层感知机与反向传播](w02_mlp_backprop.zh.html) | 隐藏层电路板 | 公开 |
| 3 | [把工具握在手中 — 张量与框架](w03_tensor_framework.zh.html) | 张量工作台 | 公开 |
| 4 | [选择下降的路 — 梯度下降、学习率与初始化](w04_gradient_descent.zh.html) | 学习速度旋钮 | 公开 |
| 5 | [少背多对 — 优化器与正则化](w05_optimizer_regularization.zh.html) | 剪枝剪刀 | 公开 |
| 6 | [扫视的滤镜 — 卷积与池化](w06_convolution.zh.html) | 复眼镜头 | 公开 |
| 7 | [第一个 CNN — LeNet-5](w07_lenet5.zh.html) | 数字识别眼芯片 | 公开 |
| **8** | [**期中 Boss — 第一次上班考试**](w08_midterm_boss.zh.html)（西娅版 vs 茉雅版 Haru） · [答案·评分](answers.zh.html) | — | 公开 |
| 9 | [借用经验 — CNN 家族与迁移学习](w09_cnn_family_transfer.zh.html) | 经验相册 | 公开 |
| 10 | [概括后记住并回忆 — 自编码器与 GAN](w10_autoencoder_gan.zh.html) | 梦境投影仪 | 公开 |
| 11 | [在时间中记住与遗忘 — RNN·LSTM·GRU](w11_rnn_lstm_gru.zh.html) | 时间备忘录与橡皮擦 | 公开 |
| 12 | [听懂之后再说 — PyTorch、文本与编码器-解码器](w12_pytorch_text_seq2seq.zh.html) | 同声传译耳机 | 公开 |
| 13 | [在需要之处集中注意 — Transformer 结构与组装](w13_transformer.zh.html) | 注意力聚光灯 | 公开 |
| 14 | [边预测下一句边对话 — 从 GPT 到 ChatGPT](w14_gpt_chatgpt.zh.html) | 对话引擎 | 公开 |
| **15** | [**最终 Boss — 独自完成一天的工作**](w15_final_boss.zh.html)（西娅版 vs 茉雅版 Haru，Haru 的同意） · [答案·评分](answers_final.zh.html) | — | 公开 |

## 👥 实验室成员

| 名字 | 在本系列中 |
|---|---|
| 博士 | 对打造虚拟 Haru 最感兴趣。讲解概念，判定用数字 |
| 助手（哈鲁） | 因为自己被模仿成虚拟人而恐慌。但仍亲自运行实验，代为询问难懂的符号 |
| 果蝇研究员 | 发狂 ①“先从一个神经元开始！”用基准线和未见过的数据确认，每周提出下一周的问题 |
| 算盘宝 | 发狂 ②“要最大，一次到位！”测验周的评审团长 |
| 西娅 · 茉雅 | 实习生。各自组装西娅版、茉雅版 Haru，在期中期末对决 |
| X1 · X2 · X3 | 剪影群众演员。鱼市分拣工厂（X1）、金融安全（X2）、服务媒体（X3）的上班任务委托人 |

## 🧑‍🏫 致授课教师

网页是供独自阅读的教材，因此没有设定上课时间。在 [讲义幻灯片指南](https://adminmrobo.github.io/deep_learning_class_lab/lecture_kit.zh.html) 中选择周次、授课时长（50~180 分钟）、实践比例、听众和输出格式，即可生成按该时长定制的幻灯片制作指南（Markdown）。包含幻灯片数量、各部分时间表、每张幻灯片的内容与讲者备注、实践进度表；即使时间很短，公式 ↔ 代码幻灯片也不会省略。

## 💻 运行代码（Colab）

把 `notebooks/` 文件夹中的笔记本（例如 `w01_perceptron.ipynb`）上传到 [Colab](https://colab.research.google.com/)，从上到下运行即可。数据直接从 GitHub 读取。应得到与页面“运行结果”框中相同的数字。

## 📊 数据

| 文件 | 内容 |
|---|---|
| `data/fish_market_full.csv` | 7 种鱼 159 条 — 种类、重量(g)、三种长度(cm)、高度(cm)、宽度(cm)。出处：[ml_project_lab](https://github.com/adminmrobo/ml_project_lab) |
| `data/airline_passengers.csv` | 1949~1960 年每月国际航线乘客数（千人）。第11周使用 |

## 📁 文件夹

```
index.html                  처음 화면 (프롤로그 · 식구 · 두뇌 조립 현황 · 15주 지도)
w01_why_deep_learning.html  1주
w02_mlp_backprop.html       2주
w03_tensor_framework.html   3주
w04_gradient_descent.html   4주
w05_optimizer_regularization.html   5주
w06_convolution.html   6주
w07_lenet5.html   7주
w08_midterm_boss.html   8주 중간 보스
answers.html   8주 교수용 정답·배점
w09_cnn_family_transfer.html   9주
w10_autoencoder_gan.html   10주
w11_rnn_lstm_gru.html   11주
w12_pytorch_text_seq2seq.html   12주
w13_transformer.html   13주
w14_gpt_chatgpt.html   14주
w15_final_boss.html    15주 기말
answers_final.html     기말 정답·배점(교수용)
lecture_kit.html            강의 슬라이드 지침서 만들기 (강의 시간 선택)
notebooks/                  주차별 실습 노트북 (실행 결과 포함)
data/                       공통 데이터
assets/avatar/              캐릭터 표정 그림
assets/img/                 공유 미리보기 등
src/                        빌드 코드 (build.py · page_*.py · code_w*.py · engine_w*.js · brain.js · style.css · items.py)
IMG_PROMPTS.md              그림 요청 지시문
```

重新生成：`cd src && python3 make_nb.py 01 && python3 build.py`

## 📄 许可 · 署名

文字与代码遵循 [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/deed.zh-hans)。角色插画（博士、助手 Haru、果蝇研究员、算盘宝、实习生西娅·茉雅、X1·X2·X3）未经版权人许可不得再利用。

来源标注示例：「Haru Bot 2 · 大脑篇 — 15周深度学习入门书」，Ahn Sangsun（M-Robo 有限公司），https://adminmrobo.github.io/deep_learning_class_lab/index.zh.html ，CC BY-NC 4.0

---

<a id="en"></a>

# Haru 2 · Brain Edition — Week 15 deep learning primer

Fruit Fly Researcher and AbaBot went wild. They say they will build the brain of **Haru 2**, a virtual human modeled on the assistant Haru. Haru panicked, and the Doctor sparkled, saying "this is a research topic." Intern Sia and Moa were excited that a senior Haru would be added, and the silhouettes X1, X2, and X3 were moved by the new NPC with a face.

This book is an interactive web textbook where you assemble that brain over 15 weeks, from **a single neuron to GPT**, and learn deep learning from scratch. Nothing to install: press buttons in the browser and the diagrams and numbers change together.

- **Visit** https://adminmrobo.github.io/deep_learning_class_lab/index.en.html
- **Previous volume** [Haru 1 · AI Agent Official Attribute Guide](https://adminmrobo.github.io/agentic_ai_crash_guide/)
- **Author** Ahn Sangsun (CEO, M-Robo Inc.) · [About](https://adminmrobo.github.io/who_am_i/who_am_i.html) · [www.ahnboat.xyz](https://www.ahnboat.xyz)
- **License** Text and code CC BY-NC 4.0 (character illustrations excluded)

## Language

This series is available in the Korean original and six foreign-language editions.

- How to choose: pick from the 🌐 language selector box in the top menu bar or the 🌐 banner at the bottom right. The chosen language is remembered by the browser.
- Automatic switching: when you first enter a Korean page, if your browser language is a supported one, you are moved to that language's edition. Opening a translated address opens it as is.
- Appending `?lang=en` to the address opens it directly in that language.
- Language edition files take the form `name.languagecode.html`.

<!-- i18n:langtable -->
| Language | File name | Go directly |
|---|---|---|
| 한국어 | `index.html` | [Go directly](https://adminmrobo.github.io/deep_learning_class_lab/index.html) |
| English | `index.en.html` | [Go directly](https://adminmrobo.github.io/deep_learning_class_lab/index.en.html) |
| 中文 | `index.zh.html` | [Go directly](https://adminmrobo.github.io/deep_learning_class_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Go directly](https://adminmrobo.github.io/deep_learning_class_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Go directly](https://adminmrobo.github.io/deep_learning_class_lab/index.uz.html) |
| Русский | `index.ru.html` | [Go directly](https://adminmrobo.github.io/deep_learning_class_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Go directly](https://adminmrobo.github.io/deep_learning_class_lab/index.vi.html) |
<!-- /i18n:langtable -->

## 🚀 Get started

1. Read the prologue on the [home screen](https://adminmrobo.github.io/deep_learning_class_lab/index.en.html).
2. Go into [Week 1 · Why deep learning](https://adminmrobo.github.io/deep_learning_class_lab/w01_why_deep_learning.en.html). If you're busy, just follow the **quick path** at the top.
3. Each week, solving the quiz at the end attaches a brain part to Haru 2 and lowers Haru's panic gauge.

## This book's promise — equation ↔ code

Every step has an **equation ↔ code correspondence table**. It pairs each symbol in the formula with the line number in the code, and the code is shown alongside the results actually run on the laptop. Every number on the page is an execution result.

## 🗺 15-week table of contents

The first half (Weeks 1–7) is **sensation — how we recognize**, and the second half (Weeks 9–14) is **cognition — whether we remember, recall, and speak with what we recognized**. A limit of the previous week becomes the question of the next.

| Week | Title | Brain part | Status |
|---|---|---|---|
| 1 | [Why deep learning — rules can't get it right](w01_why_deep_learning.en.html) | First neuron seed | Open |
| 2 | [One line isn't enough — multilayer perceptron and backpropagation](w02_mlp_backprop.en.html) | Hidden-layer circuit board | Open |
| 3 | [Get the tools in hand — tensors and frameworks](w03_tensor_framework.en.html) | Tensor workbench | Open |
| 4 | [Choose the way down — gradient descent, learning rate, initialization](w04_gradient_descent.en.html) | Learning-rate dial | Open |
| 5 | [Memorize less, hit more — optimizers and regularization](w05_optimizer_regularization.en.html) | Pruning shears | Open |
| 6 | [Scanning filters — convolution and pooling](w06_convolution.en.html) | Compound eye lens | Open |
| 7 | [First CNN — LeNet-5](w07_lenet5.en.html) | digit-reading eye chip | Open |
| **8** | [**Midterm boss — first day of work exam**](w08_midterm_boss.en.html) (Sia's version vs Moa's version Haru) · [Answers and scoring](answers.en.html) | — | Open |
| 9 | [Borrowing experience — CNN lineage and transfer learning](w09_cnn_family_transfer.en.html) | Experience album | Open |
| 10 | [Remember and recall by summarizing — autoencoders and GANs](w10_autoencoder_gan.en.html) | Dream projector | Open |
| 11 | [Remember and forget over time — RNN, LSTM, GRU](w11_rnn_lstm_gru.en.html) | Time notepad and eraser | Open |
| 12 | [Listen, understand, then speak — PyTorch, text, encoder-decoder](w12_pytorch_text_seq2seq.en.html) | Interpreter headset | Open |
| 13 | [Pay attention where needed — transformer structure and assembly](w13_transformer.en.html) | Attention spotlight | Open |
| 14 | [Converse by anticipating the next word — from GPT to ChatGPT](w14_gpt_chatgpt.en.html) | Conversation engine | Open |
| **15** | [**Final boss — working a day alone**](w15_final_boss.en.html) (Sia's version vs Moa's version Haru, Haru's consent) · [Answers and scoring](answers_final.en.html) | — | Open |

## 👥 Lab members

| Name | In this series |
|---|---|
| Doctor | Most interested in making a virtual Haru. Explains concepts and judges with numbers |
| Assistant (Haru) | Panics at being modeled as a virtual human. Still runs experiments herself and asks about hard symbols on everyone's behalf |
| Fruit Fly Researcher | Wild ① "Start from a single neuron!" Checks with baselines and unseen data, asks next week's question each week |
| AbaBot | Wild ② "Biggest, all at once!" Chief of the evaluation panel in exam weeks |
| Sia · Moa | Interns. Each assembles a Haru of Sia's version or Moa's version and they compete in the midterm and final |
| X1 · X2 · X3 | Silhouette extras. Clients for the first-day-of-work missions at a fish auction selection plant (X1), finance and security (X2), and service and media (X3) |

## 🧑‍🏫 To instructors

The web pages are textbooks for solo reading, so no class time is set. Choose the week, lesson length (50–180 minutes), practice ratio, audience, and output format on the [lecture slide guide](https://adminmrobo.github.io/deep_learning_class_lab/lecture_kit.en.html), and it will produce a slide-making guide (Markdown) fitted to that time. It includes the number of slides, a timetable by section, content and presenter notes for each slide, and a practice progression chart; even when time is short, equation ↔ code slides are not dropped.

## 💻 Running code (Colab)

Upload the notebooks in the `notebooks/` folder (e.g., `w01_perceptron.ipynb`) to [Colab](https://colab.research.google.com/) and run them from the top. Data is read directly from GitHub. The same numbers as the 'execution result' box on the page should appear.

## 📊 Data

| Files | Content |
|---|---|
| `data/fish_market_full.csv` | 159 fish of 7 species — species, weight (g), three lengths (cm), height (cm), width (cm). Source: [ml_project_lab](https://github.com/adminmrobo/ml_project_lab) |
| `data/airline_passengers.csv` | Monthly international airline passenger counts from 1949–1960 (thousands). Used in Week 11 |

## 📁 Folders

```
index.html                  처음 화면 (프롤로그 · 식구 · 두뇌 조립 현황 · 15주 지도)
w01_why_deep_learning.html  1주
w02_mlp_backprop.html       2주
w03_tensor_framework.html   3주
w04_gradient_descent.html   4주
w05_optimizer_regularization.html   5주
w06_convolution.html   6주
w07_lenet5.html   7주
w08_midterm_boss.html   8주 중간 보스
answers.html   8주 교수용 정답·배점
w09_cnn_family_transfer.html   9주
w10_autoencoder_gan.html   10주
w11_rnn_lstm_gru.html   11주
w12_pytorch_text_seq2seq.html   12주
w13_transformer.html   13주
w14_gpt_chatgpt.html   14주
w15_final_boss.html    15주 기말
answers_final.html     기말 정답·배점(교수용)
lecture_kit.html            강의 슬라이드 지침서 만들기 (강의 시간 선택)
notebooks/                  주차별 실습 노트북 (실행 결과 포함)
data/                       공통 데이터
assets/avatar/              캐릭터 표정 그림
assets/img/                 공유 미리보기 등
src/                        빌드 코드 (build.py · page_*.py · code_w*.py · engine_w*.js · brain.js · style.css · items.py)
IMG_PROMPTS.md              그림 요청 지시문
```

To rebuild: `cd src && python3 make_nb.py 01 && python3 build.py`

## 📄 License · attribution

Text and code are [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/deed.zh-hans). The character illustrations (Doctor, Assistant Haru, Fruit Fly Researcher, AbaBot, Interns Sia and Moa, X1·X2·X3) may not be reused without permission from the copyright holder.

Attribution example: 「Haru Bot 2 · Brain Edition — 15-Week Deep Learning Basics」, Ahn Sangsun ((Ltd.) M-Robo), https://adminmrobo.github.io/deep_learning_class_lab/index.en.html , CC BY-NC 4.0

---

<a id="zh"></a>

# 哈鲁Bot 2 · 大脑篇 — 15周深度学习基础教材

果蝇研究员和算盘宝发狂了。他们说要为模仿助手 Haru 的 **Haru2** 造一个大脑。Haru 陷入恐慌，博士则两眼放光地说“这是研究课题”。实习生西娅、茉雅为多了一位 Haru 前辈而兴奋，剪影 X1、X2、X3 则为有脸的新 NPC 感动。

本书带你用 15 周时间，从**一个神经元到 GPT**，一步步组装这个大脑，从零学习深度学习的交互式网页教材。无需安装，在浏览器里点按钮，图形和数字会一起变化。

- **访问** https://adminmrobo.github.io/deep_learning_class_lab/index.zh.html
- **前篇** [Haru1 · AI 代理官方属性指南](https://adminmrobo.github.io/agentic_ai_crash_guide/)
- **作者** Ahn Sangsun（(株)M-Robo CEO） · [简介](https://adminmrobo.github.io/who_am_i/who_am_i.html) · [www.ahnboat.xyz](https://www.ahnboat.xyz)
- **许可** 文字与代码 CC BY-NC 4.0（不含角色插画）

## 语言

本系列提供韩文原版和6个外文译本。

- 选择方法：在页面最上方菜单的 🌐 语言选择框，或右下角 🌐 横幅中选择。所选语言会记存在浏览器中。
- 自动切换：首次访问韩文页面时，如果浏览器语言是支持的语言，会自动切换到该语言版本。通过译本地址访问则直接打开。
- 在网址末尾加上 `?lang=en` 之类即可直接以该语言打开。
- 语言版文件名格式为 `名称.语言代码.html`。

<!-- i18n:langtable -->
| 语言 | 文件名 | 直接打开 |
|---|---|---|
| 한국어 | `index.html` | [直接打开](https://adminmrobo.github.io/deep_learning_class_lab/index.html) |
| English | `index.en.html` | [直接打开](https://adminmrobo.github.io/deep_learning_class_lab/index.en.html) |
| 中文 | `index.zh.html` | [直接打开](https://adminmrobo.github.io/deep_learning_class_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [直接打开](https://adminmrobo.github.io/deep_learning_class_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [直接打开](https://adminmrobo.github.io/deep_learning_class_lab/index.uz.html) |
| Русский | `index.ru.html` | [直接打开](https://adminmrobo.github.io/deep_learning_class_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [直接打开](https://adminmrobo.github.io/deep_learning_class_lab/index.vi.html) |
<!-- /i18n:langtable -->

## 🚀 立即开始

1. 从 [首页](https://adminmrobo.github.io/deep_learning_class_lab/index.zh.html) 阅读序言。
2. 进入 [第1周 · 为什么是深度学习](https://adminmrobo.github.io/deep_learning_class_lab/w01_why_deep_learning.zh.html)。时间紧的话，只跟着最上方的 **快速路线** 走也可以。
3. 每周末尾答对测验，Haru2 就会装上一个大脑零件，Haru 的恐慌槽也会下降。

## 本书的约定 — 公式 ↔ 代码

每个步骤都有 **公式 ↔ 代码对照表**：把公式中的每个符号对应到代码的第几行，并附上在笔记本中实际运行的结果。页面上的数字全部都是运行结果。

## 🗺 15周目录

前半（第1~7周）是 **感觉——如何辨认**，后半（第9~14周）是 **认知——如何记住、回忆并表达所辨认的内容**。前一周的局限成为下一周的问题。

| 周 | 标题 | 大脑零件 | 状态 |
|---|---|---|---|
| 1 | [为什么是深度学习 — 规则算不出来](w01_why_deep_learning.zh.html) | 第一个神经元种子 | 公开 |
| 2 | [一条直线不够 — 多层感知机与反向传播](w02_mlp_backprop.zh.html) | 隐藏层电路板 | 公开 |
| 3 | [把工具握在手中 — 张量与框架](w03_tensor_framework.zh.html) | 张量工作台 | 公开 |
| 4 | [选择下降的路 — 梯度下降、学习率与初始化](w04_gradient_descent.zh.html) | 学习速度旋钮 | 公开 |
| 5 | [少背多对 — 优化器与正则化](w05_optimizer_regularization.zh.html) | 剪枝剪刀 | 公开 |
| 6 | [扫视的滤镜 — 卷积与池化](w06_convolution.zh.html) | 复眼镜头 | 公开 |
| 7 | [第一个 CNN — LeNet-5](w07_lenet5.zh.html) | 数字识别眼芯片 | 公开 |
| **8** | [**期中 Boss — 第一次上班考试**](w08_midterm_boss.zh.html)（西娅版 vs 茉雅版 Haru） · [答案·评分](answers.zh.html) | — | 公开 |
| 9 | [借用经验 — CNN 家族与迁移学习](w09_cnn_family_transfer.zh.html) | 经验相册 | 公开 |
| 10 | [概括后记住并回忆 — 自编码器与 GAN](w10_autoencoder_gan.zh.html) | 梦境投影仪 | 公开 |
| 11 | [在时间中记住与遗忘 — RNN·LSTM·GRU](w11_rnn_lstm_gru.zh.html) | 时间备忘录与橡皮擦 | 公开 |
| 12 | [听懂之后再说 — PyTorch、文本与编码器-解码器](w12_pytorch_text_seq2seq.zh.html) | 同声传译耳机 | 公开 |
| 13 | [在需要之处集中注意 — Transformer 结构与组装](w13_transformer.zh.html) | 注意力聚光灯 | 公开 |
| 14 | [边预测下一句边对话 — 从 GPT 到 ChatGPT](w14_gpt_chatgpt.zh.html) | 对话引擎 | 公开 |
| **15** | [**最终 Boss — 独自完成一天的工作**](w15_final_boss.zh.html)（西娅版 vs 茉雅版 Haru，Haru 的同意） · [答案·评分](answers_final.zh.html) | — | 公开 |

## 👥 实验室成员

| 名字 | 在本系列中 |
|---|---|
| 博士 | 对打造虚拟 Haru 最感兴趣。讲解概念，判定用数字 |
| 助手（哈鲁） | 因为自己被模仿成虚拟人而恐慌。但仍亲自运行实验，代为询问难懂的符号 |
| 果蝇研究员 | 发狂 ①“先从一个神经元开始！”用基准线和未见过的数据确认，每周提出下一周的问题 |
| 算盘宝 | 发狂 ②“要最大，一次到位！”测验周的评审团长 |
| 西娅 · 茉雅 | 实习生。各自组装西娅版、茉雅版 Haru，在期中期末对决 |
| X1 · X2 · X3 | 剪影群众演员。鱼市分拣工厂（X1）、金融安全（X2）、服务媒体（X3）的上班任务委托人 |

## 🧑‍🏫 致授课教师

网页是供独自阅读的教材，因此没有设定上课时间。在 [讲义幻灯片指南](https://adminmrobo.github.io/deep_learning_class_lab/lecture_kit.zh.html) 中选择周次、授课时长（50~180 分钟）、实践比例、听众和输出格式，即可生成按该时长定制的幻灯片制作指南（Markdown）。包含幻灯片数量、各部分时间表、每张幻灯片的内容与讲者备注、实践进度表；即使时间很短，公式 ↔ 代码幻灯片也不会省略。

## 💻 运行代码（Colab）

把 `notebooks/` 文件夹中的笔记本（例如 `w01_perceptron.ipynb`）上传到 [Colab](https://colab.research.google.com/)，从上到下运行即可。数据直接从 GitHub 读取。应得到与页面“运行结果”框中相同的数字。

## 📊 数据

| 文件 | 内容 |
|---|---|
| `data/fish_market_full.csv` | 7 种鱼 159 条 — 种类、重量(g)、三种长度(cm)、高度(cm)、宽度(cm)。出处：[ml_project_lab](https://github.com/adminmrobo/ml_project_lab) |
| `data/airline_passengers.csv` | 1949~1960 年每月国际航线乘客数（千人）。第11周使用 |

## 📁 文件夹

```
index.html                  처음 화면 (프롤로그 · 식구 · 두뇌 조립 현황 · 15주 지도)
w01_why_deep_learning.html  1주
w02_mlp_backprop.html       2주
w03_tensor_framework.html   3주
w04_gradient_descent.html   4주
w05_optimizer_regularization.html   5주
w06_convolution.html   6주
w07_lenet5.html   7주
w08_midterm_boss.html   8주 중간 보스
answers.html   8주 교수용 정답·배점
w09_cnn_family_transfer.html   9주
w10_autoencoder_gan.html   10주
w11_rnn_lstm_gru.html   11주
w12_pytorch_text_seq2seq.html   12주
w13_transformer.html   13주
w14_gpt_chatgpt.html   14주
w15_final_boss.html    15주 기말
answers_final.html     기말 정답·배점(교수용)
lecture_kit.html            강의 슬라이드 지침서 만들기 (강의 시간 선택)
notebooks/                  주차별 실습 노트북 (실행 결과 포함)
data/                       공통 데이터
assets/avatar/              캐릭터 표정 그림
assets/img/                 공유 미리보기 등
src/                        빌드 코드 (build.py · page_*.py · code_w*.py · engine_w*.js · brain.js · style.css · items.py)
IMG_PROMPTS.md              그림 요청 지시문
```

重新生成：`cd src && python3 make_nb.py 01 && python3 build.py`

## 📄 许可 · 署名

文字与代码遵循 [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/deed.zh-hans)。角色插画（博士、助手 Haru、果蝇研究员、算盘宝、实习生西娅·茉雅、X1·X2·X3）未经版权人许可不得再利用。

来源标注示例：「Haru Bot 2 · 大脑篇 — 15周深度学习入门书」，Ahn Sangsun（M-Robo 有限公司），https://adminmrobo.github.io/deep_learning_class_lab/index.zh.html ，CC BY-NC 4.0

---

<a id="ja"></a>

# ハル2 · 脳編 — 15週 ディープラーニング基本書

ショウジョウバエ研究員と主算ボットが暴走しました。助手ハルをまねた仮想人間 **ハル2** の脳を作るというのです。ハルはパニックに陥り、博士は「これは研究テーマだ」と目を輝かせています。インターンのシア・モアはハル先輩がもう一人増えると喜び、シルエットのX1・X2・X3は顔のある新しいNPCに感動しました。

この本はその脳を **ニューロン一つからGPTまで** 15週かけて組み立て、ディープラーニングを一から学ぶインタラクティブなウェブ教材です。インストールは不要で、ブラウザでボタンを押すと図と数字が一緒に変わります。

- **閲覧** https://adminmrobo.github.io/deep_learning_class_lab/index.ja.html
- **前編** [ハル1 · AIエージェント公式属性ガイド](https://adminmrobo.github.io/agentic_ai_crash_guide/)
- **著者** Ahn Sangsun（(株)M-Robo 代表） · [紹介](https://adminmrobo.github.io/who_am_i/who_am_i.html) · [www.ahnboat.xyz](https://www.ahnboat.xyz)
- **ライセンス** 文章とコードは CC BY-NC 4.0（キャラクターの絵を除く）

## 言語

このシリーズは韓国語の原本と外国語版6つで見ることができます。

- 選び方: 画面最上部のメニューの 🌐 言語選択ボックス、または右下の 🌐 バナーから選びます。選んだ言語はブラウザに記憶されます。
- 自動切り替え: 韓国語ページに初めて入ると、ブラウザの言語が対応言語の場合にその言語版へ移ります。翻訳版のアドレスで入った場合はそのまま開きます。
- アドレスの末尾に `?lang=en` のように付けると、その言語ですぐ開きます。
- 言語版のファイルは `名前.言語コード.html` の形です。

<!-- i18n:langtable -->
| 言語 | ファイル名 | すぐ見る |
|---|---|---|
| 한국어 | `index.html` | [すぐ見る](https://adminmrobo.github.io/deep_learning_class_lab/index.html) |
| English | `index.en.html` | [すぐ見る](https://adminmrobo.github.io/deep_learning_class_lab/index.en.html) |
| 中文 | `index.zh.html` | [すぐ見る](https://adminmrobo.github.io/deep_learning_class_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [すぐ見る](https://adminmrobo.github.io/deep_learning_class_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [すぐ見る](https://adminmrobo.github.io/deep_learning_class_lab/index.uz.html) |
| Русский | `index.ru.html` | [すぐ見る](https://adminmrobo.github.io/deep_learning_class_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [すぐ見る](https://adminmrobo.github.io/deep_learning_class_lab/index.vi.html) |
<!-- /i18n:langtable -->

## 🚀 すぐに始める

1. [最初の画面](https://adminmrobo.github.io/deep_learning_class_lab/index.ja.html)でプロローグを読みます。
2. [1週 · なぜディープラーニングか](https://adminmrobo.github.io/deep_learning_class_lab/w01_why_deep_learning.ja.html)に進みます。忙しければ、いちばん上の **近道** だけをたどってもかまいません。
3. 各週の終わりのクイズに正解すると、ハル2に脳の部品が取り付けられ、ハルのパニックゲージが下がります。

## この本の約束 — 式 ↔ コード

どのステップにも **式 ↔ コードの対応表** があります。数式の記号一つがコードの何行目に対応するかを結びつけて示し、そのコードはノートで実際に実行した結果とともに置いてあります。ページの数字はすべて実行結果です。

## 🗺 15週の目次

前半（1〜7週）は **感覚 — どうやって見分けるか**、後半（9〜14週）は **認知 — 見分けたものを覚え、思い出し、話すか** です。前の週の限界が次の週の問いになります。

| 週 | タイトル | 脳の部品 | 状態 |
|---|---|---|---|
| 1 | [なぜディープラーニングか — 規則では当てられない](w01_why_deep_learning.ja.html) | 最初のニューロンの種 | 公開 |
| 2 | [直線一本では足りない — 多層パーセプトロンと誤差逆伝播法](w02_mlp_backprop.ja.html) | 隠れ層の回路板 | 公開 |
| 3 | [道具を手にする — テンソルとフレームワーク](w03_tensor_framework.ja.html) | テンソルの作業台 | 公開 |
| 4 | [下る道を選ぶ — 勾配降下法・学習率・初期化](w04_gradient_descent.ja.html) | 学習速度のダイヤル | 公開 |
| 5 | [丸暗記せず、より当てる — オプティマイザと正則化](w05_optimizer_regularization.ja.html) | 枝刈りのハサミ | 公開 |
| 6 | [走査するフィルタ — 畳み込みとプーリング](w06_convolution.ja.html) | 複眼レンズ | 公開 |
| 7 | [最初のCNN — LeNet-5](w07_lenet5.ja.html) | 数字を読む目のチップ | 公開 |
| **8** | [**中間ボス — 初出勤の試験**](w08_midterm_boss.ja.html)（シア版 vs モア版のハル） · [正解・配点](answers.ja.html) | — | 公開 |
| 9 | [経験を借りる — CNNの系譜と転移学習](w09_cnn_family_transfer.ja.html) | 経験のアルバム | 公開 |
| 10 | [要約して覚え、思い出す — オートエンコーダとGAN](w10_autoencoder_gan.ja.html) | 夢のプロジェクター | 公開 |
| 11 | [時間の中で覚え、忘れる — RNN・LSTM・GRU](w11_rnn_lstm_gru.ja.html) | 時間メモ帳と消しゴム | 公開 |
| 12 | 聞いて理解してから話す — PyTorch・テキスト・エンコーダ-デコーダ](w12_pytorch_text_seq2seq.ja.html) | 通訳ヘッドセット | 公開 |
| 13 | 必要なところに注意を向ける — Transformerの構造と組み立て](w13_transformer.ja.html) | 注意のスポットライト | 公開 |
| 14 | 次の言葉を予想しながら会話する — GPTからChatGPTまで](w14_gpt_chatgpt.ja.html) | 会話エンジン | 公開 |
| **15** | [**最終ボス — ひとりでハル勤務**](w15_final_boss.ja.html)（シア版 vs モア版のハル、ハルの同意） · [正解・配点](answers_final.ja.html) | — | 公開 |

## 👥 研究室のみなさん

| 名前 | このシリーズでの役割 |
|---|---|
| 博士 | 仮想のハルを作ることに誰より関心。概念を解き、判定は数字で |
| 助手（ハル） | 自分をまねた仮想人間にパニック。それでも実験を自分で回し、難しい記号を代わりに尋ねる |
| ショウジョウバエ研究員 | 暴走① 「ニューロン一つから！」基準線と初めて見るデータで確かめ、毎週次週の問いを出す |
| 主算ボット | 暴走② 「いちばん大きく、一度に！」試験週の評価団長 |
| シア · モア | インターン。それぞれシア版・モア版のハルを組み立て、中間・期末で競う |
| X1 · X2 · X3 | シルエットのエキストラ。魚市場の選別工場（X1）、金融・セキュリティ（X2）、サービス・メディア（X3）の出勤ミションの依頼人 |

## 🧑‍🏫 講義をされる方へ

ウェブページは一人で読む教材なので、授業時間は決めていません。[講義スライド指針書](https://adminmrobo.github.io/deep_learning_class_lab/lecture_kit.ja.html)で週・講義時間（50〜180分）・実習の割合・聴衆・作りたい形式を選ぶと、その時間に合わせたスライド制作指針書（マークダウン）を作ります。スライド数、区間ごとの時間割、スライドごとに入れる内容と発表者ノート、実習の進行表が入っており、時間が短くても式 ↔ コードのスライドは省きません。

## 💻 コードの実行（Colab）

`notebooks/` フォルダのノート（例: `w01_perceptron.ipynb`）を [Colab](https://colab.research.google.com/) に上げ、上から順に実行してください。データはGitHubから直接読みます。ページの「実行結果」の箱と同じ数字が出るはずです。

## 📊 データ

| ファイル | 内容 |
|---|---|
| `data/fish_market_full.csv` | 魚7種159匹 — 種、重さ（g）、長さ三つ（cm）、高さ（cm）、幅（cm）。出典: [ml_project_lab](https://github.com/adminmrobo/ml_project_lab) |
| `data/airline_passengers.csv` | 1949〜1960年の月別国際線旅客数（千人）。11週で使用 |

## 📁 フォルダ

```
index.html                  처음 화면 (프롤로그 · 식구 · 두뇌 조립 현황 · 15주 지도)
w01_why_deep_learning.html  1주
w02_mlp_backprop.html       2주
w03_tensor_framework.html   3주
w04_gradient_descent.html   4주
w05_optimizer_regularization.html   5주
w06_convolution.html   6주
w07_lenet5.html   7주
w08_midterm_boss.html   8주 중간 보스
answers.html   8주 교수용 정답·배점
w09_cnn_family_transfer.html   9주
w10_autoencoder_gan.html   10주
w11_rnn_lstm_gru.html   11주
w12_pytorch_text_seq2seq.html   12주
w13_transformer.html   13주
w14_gpt_chatgpt.html   14주
w15_final_boss.html    15주 기말
answers_final.html     기말 정답·배점(교수용)
lecture_kit.html            강의 슬라이드 지침서 만들기 (강의 시간 선택)
notebooks/                  주차별 실습 노트북 (실행 결과 포함)
data/                       공통 데이터
assets/avatar/              캐릭터 표정 그림
assets/img/                 공유 미리보기 등
src/                        빌드 코드 (build.py · page_*.py · code_w*.py · engine_w*.js · brain.js · style.css · items.py)
IMG_PROMPTS.md              그림 요청 지시문
```

作り直し: `cd src && python3 make_nb.py 01 && python3 build.py`

## 📄 ライセンス · 出典表記

文章とコードは [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/deed.zh-hans) です。キャラクターの絵（博士、助手ハル、ショウジョウバエ研究員、主算ボット、インターンのシア・モア、X1・X2・X3）は著作権者の許可なく再利用できません。

出典の表記例：「ハルボット 2 · 脳編 — 15週 ディープラーニング基本書」、Ahn Sangsun（(株)M-Robo）、https://adminmrobo.github.io/deep_learning_class_lab/index.ja.html 、CC BY-NC 4.0

---

<a id="uz"></a>

# Haru-2 · miya qismi — 15 haftalik chuqur o‘rganish asosiy darsligi

Meva pashshasi tadqiqotchisi va Xisobchi bot jinnilik qilishdi. Yordamchi Haruni andoza qilgan virtual odam **Haru-2** miyasini yasamoqchi bo‘lishdi. Haru vahimaga tushdi, Doktor “bu tadqiqot mavzusi” deb ko‘zlari yonib ketdi. Stajyorlar Sia va Moa Haru opasi yana bitta bo‘lishidan xursand bo‘lishdi, siluet X1, X2, X3 esa yuzli yangi NPC’lardan hayratga tushdi.

Bu kitob o‘sha miyani **bitta neyrondan GPT gacha** 15 hafta davomida yig‘ib, chuqur o‘rganishni noldan o‘rgatadigan interaktiv veb darslikdir. Hech narsa o‘rnatmasdan, brauzerda tugmani bossangiz rasm va raqamlar birga o‘zgaradi.

- **Ko‘rish** https://adminmrobo.github.io/deep_learning_class_lab/index.uz.html
- **Oldingi qism** [Haru-1 · AI agentining rasmiy xususiyatlar qo‘llanmasi](https://adminmrobo.github.io/agentic_ai_crash_guide/)
- **Muallif** Ahn Sangsun ((M-Robo MCHJ rahbari) · [Tanishuv](https://adminmrobo.github.io/who_am_i/who_am_i.html) · [www.ahnboat.xyz](https://www.ahnboat.xyz)
- **Litsenziya** Matn va kod CC BY-NC 4.0 (personaj rasmlari bundan mustasno)

## Til

Bu seriya koreys tilidagi asl nusxasi va 6 ta chet tili tarjimasi bilan o‘qiladi.

- Tanlash: sahifaning eng yuqori menyusidagi 🌐 til tanlash qutisi yoki pastki o‘ng burchakdagi 🌐 bannerdan tanlang. Tanlangan til brauzerda eslab qolinadi.
- Avtomatik o‘tish: koreyscha sahifaga birinchi marta kirganda, brauzer tili qo‘llab-quvvatlanadigan bo‘lsa, o‘sha tildagi nusxaga o‘tkaziladi. Tarjima manzili orqali kirilsa, shu sahifa ochiladi.
- Manzil oxiriga `?lang=en` kabi qo‘shsangiz, o‘sha tilda to‘g‘ridan-to‘g‘ri ochiladi.
- Tilli fayllar `nom.tilkodi.html` ko‘rinishida.

<!-- i18n:langtable -->
| Til | Fayl nomi | To‘g‘ridan-to‘g‘ri ochish |
|---|---|---|
| 한국어 | `index.html` | [Ochish](https://adminmrobo.github.io/deep_learning_class_lab/index.html) |
| English | `index.en.html` | [Ochish](https://adminmrobo.github.io/deep_learning_class_lab/index.en.html) |
| 中文 | `index.zh.html` | [Ochish](https://adminmrobo.github.io/deep_learning_class_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Ochish](https://adminmrobo.github.io/deep_learning_class_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Ochish](https://adminmrobo.github.io/deep_learning_class_lab/index.uz.html) |
| Русский | `index.ru.html` | [Ochish](https://adminmrobo.github.io/deep_learning_class_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Ochish](https://adminmrobo.github.io/deep_learning_class_lab/index.vi.html) |
<!-- /i18n:langtable -->

## 🚀 Darhol boshlash

1. [Bosh sahifada](https://adminmrobo.github.io/deep_learning_class_lab/index.uz.html) kirish qismini o‘qing.
2. [1-hafta · Nega chuqur o‘rganish](https://adminmrobo.github.io/deep_learning_class_lab/w01_why_deep_learning.uz.html) ga kiring. Vaqtingiz kam bo‘lsa, eng yuqoridagi **qisqa yo‘l**ni kuzatishingiz mumkin.
3. Har hafta oxiridagi testga to‘g‘ri javob bersangiz, Haru-2 ga miya qismi o‘rnatiladi va Haruning vahima o‘lchagichi pasayadi.

## Bu kitobning shartnomasi — formula ↔ kod

Har bir bosqichda **formula ↔ kod moslik jadvali** bor. Formuladagi har bir belgi kodning qaysi qatoriga mos kelishini ko‘rsatadi va o‘sha kod noutbukda haqiqatan ishga tushirilgan natija bilan birga beriladi. Sahifadagi raqamlarning hammasi ishga tushirish natijasidir.

## 🗺 15 haftalik mundarija

Birinchi yarmi (1–7-hafta) **sezgi — qanday tanish**, ikkinchi yarmi (9–14-hafta) **idrok — tanilgan narsani eslab qolish, eslash va gapirish** haqida. Oldingi haftaning cheklovi keyingi haftaning savoliga aylanadi.

| Hafta | Sarlavha | Miya qismi | Holat |
|---|---|---|---|
| 1 | [Nega chuqur o‘rganish — qoidalar bilan topib bo‘lmaydi](w01_why_deep_learning.uz.html) | Birinchi neyron urug‘i | Ochiq |
| 2 | [Bitta to‘g‘ri chiziq yetmaydi — ko‘p qatlamli perseptron va teskari tarqalish](w02_mlp_backprop.uz.html) | Yashirin qatlam platasi | Ochiq |
| 3 | [Vositani qo‘lga olish — tenzor va freymvork](w03_tensor_framework.uz.html) | Tenzor ish stoli | Ochiq |
| 4 | [Pastga tushish yo‘lini tanlash — gradiyent tushish, o‘rganish tezligi, initsializatsiya](w04_gradient_descent.uz.html) | O‘rganish tezligi tugmasi | Ochiq |
| 5 | [Kamroq yodlab ko‘proq topish — optimizator va muntazamlashtirish](w05_optimizer_regularization.uz.html) | Shoxlarni kesuvchi qaychi | Ochiq |
| 6 | [Ko‘zdan kechiruvchi filtr — konvolyutsiya va pooling](w06_convolution.uz.html) | Ko‘p ko‘zli linza | Ochiq |
| 7 | [Birinchi CNN — LeNet-5](w07_lenet5.uz.html) | Raqam o‘qiydigan ko‘z chip | Ochiq |
| **8** | [**O‘rta boss — birinchi ish kuni imtihoni**](w08_midterm_boss.uz.html) (Sia varianti vs Moa varianti Haru) · [Javoblar va ball](answers.uz.html) | — | Ochiq |
| 9 | [Tajribani qarz olish — CNN avlodlari va transfer o‘rganish](w09_cnn_family_transfer.uz.html) | Tajriba albomi | Ochiq |
| 10 | [Qisqartirib eslab qolish va eslash — avtoenkoder va GAN](w10_autoencoder_gan.uz.html) | Tush proyektori | Ochiq |
| 11 | [Vaqt ichida eslab qolish va unutish — RNN·LSTM·GRU](w11_rnn_lstm_gru.uz.html) | Vaqt daftari va oʻchirgich | Ochiq |
| 12 | [Eshitib tushunib keyin gapirish — PyTorch, matn, kodlovchi-dekoder](w12_pytorch_text_seq2seq.uz.html) | Tarjima quloqchini | Ochiq |
| 13 | [Kerakli joyga e’tibor qaratish — transformer tuzilishi va yig‘ish](w13_transformer.uz.html) | E’tibor projektori | Ochiq |
| 14 | [Keyingi so‘zni oldindan kutib suhbat — GPTdan ChatGPTgacha](w14_gpt_chatgpt.uz.html) | Suhbat dvigateli | Ochiq |
| **15** | [**Yakuniy boss — Haru bir o‘zi ish kuni**](w15_final_boss.uz.html) (Sia varianti vs Moa varianti Haru, Haruning roziligi) · [Javoblar va ball](answers_final.uz.html) | — | Ochiq |

## 👥 Laboratoriya oila a’zolari

| Ism | Bu seriyada |
|---|---|
| Doktor | Virtual Haru yasashga hammadan ko‘p qiziqadi. Tushunchalarni tushuntiradi, hukmni raqam bilan beradi |
| Yordamchi (Haru) | O‘zini andoza qilgan virtual odamdan vahimaga tushadi. Shunga qaramay tajribalarni o‘zi ishga tushiradi va murakkab belgilarni so‘rab turadi |
| Meva pashshasi tadqiqotchisi | Jinnilik ① “Avval bitta neyron!” Asos va yangi ma’lumot bilan tekshiradi, har hafta keyingi hafta savolini beradi |
| Xisobchi bot | Jinnilik ② “Eng katta, bir zarbada!” Test haftalarining baholash boshlig‘i |
| Sia · Moa | Stajyorlar. Har biri o‘z Sia va Moa Harusini yig‘ib o‘rta va yakuniy imtihonda bellashadi |
| X1 · X2 · X3 | Siluet statistlar. Baliq saralash zavodi (X1), moliya va xavfsizlik (X2), xizmat va media (X3) mijozlari ish kuni topshiriqlarini beradi |

## 🧑‍🏫 Ma’ruzachiga

Veb sahifa mustaqil o‘qiladigan darslik bo‘lgani uchun dars vaqtini belgilamadik. [Ma’ruza slaydi ko‘rsatmasi](https://adminmrobo.github.io/deep_learning_class_lab/lecture_kit.uz.html) sahifasida hafta, ma’ruza vaqti (50–180 daqiqa), amaliyot ulushi, tinglovchilar va yaratiladigan shaklni tanlasangiz, shu vaqtga moslangan slayd tuzish ko‘rsatmasi (markdown) yaratiladi. Slaydlar soni, bosqichlar bo‘yicha vaqt jadvali, har bir slaydga kiradigan mazmun va ma’ruzachi izohlari, amaliyot jadvali bo‘ladi. Vaqt qisqa bo‘lsa ham formula ↔ kod slaydlari olib tashlanmaydi.

## 💻 Kodni ishga tushirish (Colab)

`notebooks/` papkasidagi noutbukni (masalan, `w01_perceptron.ipynb`) [Colab](https://colab.research.google.com/) ga yuklab, tepadan boshlab ishga tushiring. Ma’lumot GitHubdan to‘g‘ridan-to‘g‘ri o‘qiladi. Sahifadagi “Ishga tushirish natijasi” qutisidagi bilan bir xil raqamlar chiqishi kerak.

## 📊 Ma’lumotlar

| Fayllar | Mazmun |
|---|---|
| `data/fish_market_full.csv` | 7 turdagi 159 ta baliq — tur, og‘irlik (g), uzunlik uchta (sm), balandlik (sm), kenglik (sm). Manba: [ml_project_lab](https://github.com/adminmrobo/ml_project_lab) |
| `data/airline_passengers.csv` | 1949–1960 yillardagi oylik xalqaro reys yo‘lovchilari soni (ming kishi). 11-haftada ishlatiladi |

## 📁 Papkalar

```
index.html                  처음 화면 (프롤로그 · 식구 · 두뇌 조립 현황 · 15주 지도)
w01_why_deep_learning.html  1주
w02_mlp_backprop.html       2주
w03_tensor_framework.html   3주
w04_gradient_descent.html   4주
w05_optimizer_regularization.html   5주
w06_convolution.html   6주
w07_lenet5.html   7주
w08_midterm_boss.html   8주 중간 보스
answers.html   8주 교수용 정답·배점
w09_cnn_family_transfer.html   9주
w10_autoencoder_gan.html   10주
w11_rnn_lstm_gru.html   11주
w12_pytorch_text_seq2seq.html   12주
w13_transformer.html   13주
w14_gpt_chatgpt.html   14주
w15_final_boss.html    15주 기말
answers_final.html     기말 정답·배점(교수용)
lecture_kit.html            강의 슬라이드 지침서 만들기 (강의 시간 선택)
notebooks/                  주차별 실습 노트북 (실행 결과 포함)
data/                       공통 데이터
assets/avatar/              캐릭터 표정 그림
assets/img/                 공유 미리보기 등
src/                        빌드 코드 (build.py · page_*.py · code_w*.py · engine_w*.js · brain.js · style.css · items.py)
IMG_PROMPTS.md              그림 요청 지시문
```

Qayta yaratish: `cd src && python3 make_nb.py 01 && python3 build.py`

## 📄 Litsenziya · manba ko‘rsatish

Matn va kod [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/deed.zh-hans) asosida. Personaj rasmlari (Doktor, Yordamchi Haru, Meva pashshasi tadqiqotchisi, Xisobchi bot, stajyorlar Sia va Moa, X1·X2·X3) mualliflik huquqi egasining ruxsatisiz qayta ishlatilishi mumkin emas.

Manba koʻrsatish namunasi: «HaruBot 2 · Miya qismi — 15 haftalik chuqur oʻrganish asosiy qoʻllanma», Ahn Sangsun ((Ltd.) M-Robo), https://adminmrobo.github.io/deep_learning_class_lab/index.uz.html , CC BY-NC 4.0

---

<a id="ru"></a>

# Хару-2 · мозг — базовый учебник по глубокому обучению, 15 недель

Исследователь-дрозофила и АбаБот сошли с ума. Они хотят создать мозг виртуального человека **Хару-2** по образцу ассистента Хару. Хару в панике, Доктор говорит «это тема для исследования» и блестит глазами. Стажёрки Сия и Моа в восторге, что у них появился старший коллега Хару, а силуэты X1, X2 и X3 растроганы новыми NPC с лицами.

Эта книга — интерактивный веб-учебник: за 15 недель шаг за шагом собираем этот мозг, от **одного нейрона до GPT**, и учим глубокое обучение с нуля. Ничего устанавливать не нужно: нажимаете кнопки в браузере, и рисунки и числа меняются вместе.

- **Открыть** https://adminmrobo.github.io/deep_learning_class_lab/index.ru.html
- **Предыдущая часть** [Хару-1 · официальный гид по свойствам ИИ-агентов](https://adminmrobo.github.io/agentic_ai_crash_guide/)
- **Автор** Ан Сансон (генеральный директор M-Robo) · [О себе](https://adminmrobo.github.io/who_am_i/who_am_i.html) · [www.ahnboat.xyz](https://www.ahnboat.xyz)
- **Лицензия** тексты и код CC BY-NC 4.0 (кроме изображений персонажей)

## Языки

Эту серию можно читать на корейском оригинале и на шести иностранных переводах.

- Как выбрать: в верхнем меню выберите поле 🌐 Язык или баннер 🌐 в правом нижнем углу. Выбранный язык запоминается в браузере.
- Автоматический переход: при первом заходе на корейскую страницу, если язык браузера поддерживается, вас перенаправит на перевод. Если вы открыли адрес перевода, он откроется как есть.
- Чтобы сразу открыть нужный язык, добавьте в конец адреса что-то вроде `?lang=en`.
- Файлы переводов называются `имя.код_языка.html`.

<!-- i18n:langtable -->
| Языки | Имя файла | Открыть |
|---|---|---|
| 한국어 | `index.html` | [Открыть](https://adminmrobo.github.io/deep_learning_class_lab/index.html) |
| English | `index.en.html` | [Открыть](https://adminmrobo.github.io/deep_learning_class_lab/index.en.html) |
| 中文 | `index.zh.html` | [Открыть](https://adminmrobo.github.io/deep_learning_class_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Открыть](https://adminmrobo.github.io/deep_learning_class_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Открыть](https://adminmrobo.github.io/deep_learning_class_lab/index.uz.html) |
| Русский | `index.ru.html` | [Открыть](https://adminmrobo.github.io/deep_learning_class_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Открыть](https://adminmrobo.github.io/deep_learning_class_lab/index.vi.html) |
<!-- /i18n:langtable -->

## 🚀 Быстрый старт

1. Начните с [главной страницы](https://adminmrobo.github.io/deep_learning_class_lab/index.ru.html) и прочитайте пролог.
2. Затем перейдите к [Неделя 1 · Зачем глубокое обучение](https://adminmrobo.github.io/deep_learning_class_lab/w01_why_deep_learning.ru.html). Если времени мало, достаточно пройти **короткий путь** в самом верху.
3. Каждая неделя заканчивается викториной. Правильный ответ ставит на Хару-2 деталь мозга, и паника Хару снижается.

## Правило этой книги — формула ↔ код

На каждом шаге есть **таблица соответствия формула ↔ код**. Она показывает, какой символ формулы соответствует какой строке кода, а код дан вместе с результатом, полученным в ноутбуке. Все числа на страницах — результаты запусков.

## 🗺 Оглавление на 15 недель

Первая половина (недели 1–7) — **ощущение: как мы что-то распознаём**; вторая (недели 9–14) — **познание: запоминаем, вспоминаем и говорим ли то, что распознали**. Ограничение предыдущей недели становится вопросом следующей.

| Неделя | Название | Деталь мозга | Статус |
|---|---|---|---|
| 1 | [Зачем глубокое обучение — правила не угадают](w01_why_deep_learning.ru.html) | Зерно первого нейрона | Открыто |
| 2 | [Одной прямой мало — многослойный перцептрон и обратное распространение](w02_mlp_backprop.ru.html) | Плата скрытого слоя | Открыто |
| 3 | [Берём инструмент в руки — тензоры и фреймворки](w03_tensor_framework.ru.html) | Тензорный верстак | Открыто |
| 4 | [Выбираем путь вниз — градиентный спуск, скорость обучения, инициализация](w04_gradient_descent.ru.html) | Регулятор скорости обучения | Открыто |
| 5 | [Запоминать меньше, угадывать лучше — оптимизаторы и регуляризация](w05_optimizer_regularization.ru.html) | Ножницы для обрезки ветвей | Открыто |
| 6 | [Фильтр, который скользит по изображению — свёртка и пулинг](w06_convolution.ru.html) | Фасеточная линза | Открыто |
| 7 | [Первая CNN — LeNet-5](w07_lenet5.ru.html) | Глаз для чтения цифр | Открыто |
| **8** | [**Промежуточный босс — экзамен первого рабочего дня**](w08_midterm_boss.ru.html) (Сия против Моа-Хару) · [Ответы и баллы](answers.ru.html) | — | Открыто |
| 9 | [Берём чужой опыт — семейство CNN и transfer learning](w09_cnn_family_transfer.ru.html) | Альбом опыта | Открыто |
| 10 | [Запоминать через сжатие и вспоминать — автоэнкодеры и GAN](w10_autoencoder_gan.ru.html) | Проектор снов | Открыто |
| 11 | [Помнить и забывать во времени — RNN, LSTM, GRU](w11_rnn_lstm_gru.ru.html) | Записная бумажка с ластиком | Открыто |
| 12 | [Выслушать, понять, потом говорить — PyTorch, текст, encoder-decoder](w12_pytorch_text_seq2seq.ru.html) | Переводческая гарнитура | Открыто |
| 13 | [Уделять внимание там, где нужно — структура трансформера и сборка](w13_transformer.ru.html) | Прожектор внимания | Открыто |
| 14 | [Говорить, предугадывая следующее слово — от GPT до ChatGPT](w14_gpt_chatgpt.ru.html) | Движок диалога | Открыто |
| **15** | [**Финальный босс — один день работы в одиночку**](w15_final_boss.ru.html) (Хару-Сия против Хару-Моа, согласие Хару) · [Ответы и баллы](answers_final.ru.html) | — | Открыто |

## 👥 Сотрудники лаборатории

| Имя | Роль в этой серии |
|---|---|
| Доктор | Больше всех увлечён созданием виртуального Хару. Объясняет понятия, а вердикты выносит по цифрам |
| Ассистент (Хару) | Запаниковала, увидев свою виртуальную копию. Тем не менее сама запускает опыты и помогает разобраться в сложных символах |
| Исследователь-дрозофила | Безумие ① «Сначала один нейрон!» Проверяет на базовой линии и на новых данных, каждую неделю задаёт вопрос на следующую |
| АбаБот | Безумие ② «Сразу самое большое, и всё вместе!» Судья по тестовым неделям |
| Сия · Моа | Стажёрки. Каждая собирает своего Хару — Сию и Моа — и они соревнуются на промежуточном и финальном экзаменах |
| X1 · X2 · X3 | Силуэты-статисты. X1 — сортировочная фабрика морепродуктов, X2 — финансы и безопасность, X3 — сервисы и медиа: заказчики задач на выход на работу |

## 🧑‍🏫 Для преподавателей

Веб-страницы — учебник для самостоятельного чтения, поэтому время занятий не задано. В [руководстве по слайдам](https://adminmrobo.github.io/deep_learning_class_lab/lecture_kit.ru.html) выберите номер недели, длительность занятия (50–180 минут), долю практики, аудиторию и формат — и получите руководство по созданию слайдов (Markdown) под это время. Там есть число слайдов, тайминг по блокам, содержание каждого слайда и заметки докладчика, план практики. Даже при коротком занятии слайды «формула ↔ код» не выпадут.

## 💻 Запуск кода (Colab)

Загрузите ноутбук из папки `notebooks/` (например, `w01_perceptron.ipynb`) в [Colab](https://colab.research.google.com/) и запускайте сверху вниз. Данные читаются прямо с GitHub. Должны получиться те же числа, что в окне «Результат запуска» на странице.

## 📊 Данные

| Файлы | Содержание |
|---|---|
| `data/fish_market_full.csv` | 159 рыб 7 видов — вид, вес (г) и три размера (см): длина, высота, ширина. Источник: [ml_project_lab](https://github.com/adminmrobo/ml_project_lab) |
| `data/airline_passengers.csv` | Помесячное число пассажиров международных рейсов, 1949–1960 (тыс. человек). Используется на 11-й неделе |

## 📁 Папки

```
index.html                  처음 화면 (프롤로그 · 식구 · 두뇌 조립 현황 · 15주 지도)
w01_why_deep_learning.html  1주
w02_mlp_backprop.html       2주
w03_tensor_framework.html   3주
w04_gradient_descent.html   4주
w05_optimizer_regularization.html   5주
w06_convolution.html   6주
w07_lenet5.html   7주
w08_midterm_boss.html   8주 중간 보스
answers.html   8주 교수용 정답·배점
w09_cnn_family_transfer.html   9주
w10_autoencoder_gan.html   10주
w11_rnn_lstm_gru.html   11주
w12_pytorch_text_seq2seq.html   12주
w13_transformer.html   13주
w14_gpt_chatgpt.html   14주
w15_final_boss.html    15주 기말
answers_final.html     기말 정답·배점(교수용)
lecture_kit.html            강의 슬라이드 지침서 만들기 (강의 시간 선택)
notebooks/                  주차별 실습 노트북 (실행 결과 포함)
data/                       공통 데이터
assets/avatar/              캐릭터 표정 그림
assets/img/                 공유 미리보기 등
src/                        빌드 코드 (build.py · page_*.py · code_w*.py · engine_w*.js · brain.js · style.css · items.py)
IMG_PROMPTS.md              그림 요청 지시문
```

Пересборка: `cd src && python3 make_nb.py 01 && python3 build.py`

## 📄 Лицензия · указание источника

Тексты и код — [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/deed.zh-hans). Изображения персонажей (Доктор, ассистент Хару, Исследователь-дрозофила, АбаБот, стажёрки Сия и Моа, X1, X2, X3) нельзя использовать повторно без разрешения правообладателя.

Пример указания источника: «ХАРУ-бот 2 · Часть Мозг — 15-недельное базовое руководство по глубокому обучению», Ahn Sangsun ((ООО) M-Robo), https://adminmrobo.github.io/deep_learning_class_lab/index.ru.html , CC BY-NC 4.0

---

<a id="vi"></a>

# Haru-bot 2 · Bản bộ não — Sách giáo khoa học sâu 15 tuần

Nhà nghiên cứu Ruồi giấm và AbaBot đã phát điên. Họ định tạo **Haru-bot 2**, một nhân vật ảo mô phỏng trợ lý Haru, và xây bộ não cho nó. Haru hoảng loạn, còn Tiến sĩ thì mắt sáng lên: 'Đây là đề tài nghiên cứu!'. Thực tập sinh Sia và Moa vui mừng vì sẽ có thêm một đàn chị Haru, còn các bóng đen X1·X2·X3 thì xúc động trước NPC mới có khuôn mặt.

Cuốn sách này là giáo trình web tương tác để lắp ráp bộ não đó **từ một nơ-ron đến GPT** trong 15 tuần, học học sâu từ đầu. Không cần cài đặt gì, chỉ cần bấm nút trên trình duyệt là hình vẽ và con số cùng thay đổi.

- **Xem** https://adminmrobo.github.io/deep_learning_class_lab/index.vi.html
- **Phần trước** [Haru-bot 1 · Hướng dẫn thuộc tính chính thức của tác nhân AI](https://adminmrobo.github.io/agentic_ai_crash_guide/)
- **Tác giả** Ahn Sangsun (Giám đốc (Cty) M-Robo) · [Giới thiệu](https://adminmrobo.github.io/who_am_i/who_am_i.html) · [www.ahnboat.xyz](https://www.ahnboat.xyz)
- **Giấy phép** Văn bản và mã theo CC BY-NC 4.0 (trừ tranh nhân vật)

## Ngôn ngữ

Bộ sách này có thể xem bằng bản gốc tiếng Hàn và 6 bản ngoại ngữ.

- Cách chọn: chọn trong hộp 🌐 Ngôn ngữ ở menu trên cùng hoặc băng 🌐 góc dưới bên phải. Ngôn ngữ đã chọn được trình duyệt ghi nhớ.
- Tự chuyển: lần đầu vào trang tiếng Hàn, nếu ngôn ngữ trình duyệt được hỗ trợ thì chuyển sang bản ngôn ngữ đó. Nếu vào bằng địa chỉ bản dịch thì mở đúng bản đó.
- Thêm `?lang=en` vào cuối địa chỉ để mở ngay bằng ngôn ngữ đó.
- Tệp bản ngôn ngữ có dạng `tên.mã_ngôn_ngữ.html`.

<!-- i18n:langtable -->
| Ngôn ngữ | Tên tệp | Xem ngay |
|---|---|---|
| 한국어 | `index.html` | [Xem ngay](https://adminmrobo.github.io/deep_learning_class_lab/index.html) |
| English | `index.en.html` | [Xem ngay](https://adminmrobo.github.io/deep_learning_class_lab/index.en.html) |
| 中文 | `index.zh.html` | [Xem ngay](https://adminmrobo.github.io/deep_learning_class_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Xem ngay](https://adminmrobo.github.io/deep_learning_class_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Xem ngay](https://adminmrobo.github.io/deep_learning_class_lab/index.uz.html) |
| Русский | `index.ru.html` | [Xem ngay](https://adminmrobo.github.io/deep_learning_class_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Xem ngay](https://adminmrobo.github.io/deep_learning_class_lab/index.vi.html) |
<!-- /i18n:langtable -->

## 🚀 Bắt đầu ngay

1. Đọc phần mở đầu ở [trang đầu](https://adminmrobo.github.io/deep_learning_class_lab/index.vi.html).
2. Vào [Tuần 1 · Vì sao là học sâu](https://adminmrobo.github.io/deep_learning_class_lab/w01_why_deep_learning.vi.html). Nếu bận thì chỉ cần đi theo **đường tắt** ở đầu trang.
3. Mỗi tuần, trả lời đúng quiz cuối bài sẽ lắp một linh kiện não vào Haru-bot 2, và thanh hoảng loạn của Haru giảm xuống.

## Cam kết của cuốn sách — công thức ↔ mã

Mỗi bước đều có **bảng đối chiếu công thức ↔ mã**. Nó chỉ ra từng ký hiệu trong công thức tương ứng với dòng mã thứ mấy, và kèm theo mã đó cùng kết quả đã chạy thực tế trên notebook. Mọi con số trên trang đều là kết quả chạy.

## 🗺 Mục lục 15 tuần

Nửa đầu (tuần 1~7) là **cảm giác — nhận ra bằng cách nào**, nửa sau (tuần 9~14) là **nhận thức — ghi nhớ, nhớ lại và nói bằng cái đã nhận ra**. Giới hạn của tuần trước trở thành câu hỏi của tuần sau.

| Tuần | Tiêu đề | Linh kiện não | Trạng thái |
|---|---|---|---|
| 1 | [Vì sao là học sâu — quy tắc không đoán nổi](w01_why_deep_learning.vi.html) | Hạt giống neuron đầu tiên | Mở |
| 2 | [Một đường thẳng là chưa đủ — perceptron nhiều lớp và lan truyền ngược](w02_mlp_backprop.vi.html) | Bảng mạch lớp ẩn | Mở |
| 3 | [Cầm công cụ trong tay — tensor và framework](w03_tensor_framework.vi.html) | Bàn tensor | Mở |
| 4 | [Chọn đường đi xuống — hạ gradient·tốc độ học·khởi tạo](w04_gradient_descent.vi.html) | Núm tốc độ học | Mở |
| 5 | [Nhớ ít hơn mà đoán đúng hơn — bộ tối ưu và điều chuẩn](w05_optimizer_regularization.vi.html) | Kéo tỉa nhánh | Mở |
| 6 | [Bộ lọc quét qua — tích chập và gộp](w06_convolution.vi.html) | Thấu kính mắt kép | Mở |
| 7 | [CNN đầu tiên — LeNet-5](w07_lenet5.vi.html) | Con chip mắt đọc số | Mở |
| **8** | [**Boss giữa kỳ — kỳ thi ngày đầu đi làm**](w08_midterm_boss.vi.html) (Sia-bản vs Moa-bản Haru) · [Đáp án·thang điểm](answers.vi.html) | — | Mở |
| 9 | [Mượn kinh nghiệm — dòng họ CNN và học chuyển giao](w09_cnn_family_transfer.vi.html) | Album kinh nghiệm | Mở |
| 10 | [Tóm tắt để ghi nhớ và nhớ lại — autoencoder và GAN](w10_autoencoder_gan.vi.html) | Máy chiếu giấc mơ | Mở |
| 11 | [Nhớ và quên theo thời gian — RNN·LSTM·GRU](w11_rnn_lstm_gru.vi.html) | Sổ ghi nhớ thời gian và tẩy | Mở |
| 12 | [Nghe, hiểu rồi nói — PyTorch·văn bản·encoder-decoder](w12_pytorch_text_seq2seq.vi.html) | Tai nghe phiên dịch | Mở |
| 13 | [Chú ý đúng chỗ cần — cấu trúc và lắp ráp Transformer](w13_transformer.vi.html) | Đèn sân khấu chú ý | Mở |
| 14 | [Trò chuyện đoán trước lời tiếp theo — từ GPT đến ChatGPT](w14_gpt_chatgpt.vi.html) | Động cơ hội thoại | Mở |
| **15** | [**Boss cuối — làm việc một ngày một mình**](w15_final_boss.vi.html) (Sia-bản vs Moa-bản Haru, sự đồng ý của Haru) · [Đáp án·thang điểm](answers_final.vi.html) | — | Mở |

## 👥 Các thành viên phòng nghiên cứu

| Tên | Trong bộ này |
|---|---|
| Tiến sĩ | Quan tâm nhất đến việc tạo ra Haru ảo. Giải thích khái niệm, phán quyết bằng số |
| Trợ lý (Haru) | Hoảng loạn vì bị mô phỏng thành người ảo. Nhưng vẫn tự chạy thí nghiệm và hỏi thay những ký hiệu khó |
| Nhà nghiên cứu Ruồi giấm | Phát điên ① "Từ một nơ-ron!" Kiểm chứng bằng đường cơ sở và dữ liệu chưa thấy, mỗi tuần đặt câu hỏi cho tuần sau |
| AbaBot | Phát điên ② "To nhất, một lần!" Trưởng ban chấm điểm các tuần thi |
| Sia · Moa | Thực tập sinh. Mỗi người lắp Haru bản Sia và bản Moa, thi đấu giữa kỳ và cuối kỳ |
| X1 · X2 · X3 | Bóng đen phụ. Người ủy thác nhiệm vụ đi làm: nhà máy phân loại hải sản (X1), tài chính·bảo mật (X2), dịch vụ·truyền thông (X3) |

## 🧑‍🏫 Gửi giảng viên

Trang web là giáo trình để đọc một mình nên không định sẵn giờ học. Ở [hướng dẫn bộ slide bài giảng](https://adminmrobo.github.io/deep_learning_class_lab/lecture_kit.vi.html), bạn chọn tuần, thời lượng (50~180 phút), tỉ lệ thực hành, đối tượng và định dạng muốn làm, rồi nhận được hướng dẫn làm slide (markdown) đúng với thời gian đó. Gồm số slide, lịch thời gian theo từng phần, nội dung từng slide và ghi chú người thuyết trình, cùng bảng tiến trình thực hành. Dù thời gian ngắn cũng không bỏ slide công thức ↔ mã.

## 💻 Chạy mã (Colab)

Tải notebook trong thư mục `notebooks/` (ví dụ `w01_perceptron.ipynb`) lên [Colab](https://colab.research.google.com/) và chạy từ trên xuống. Dữ liệu được đọc trực tiếp từ GitHub. Kết quả phải ra các số giống hộp 'Kết quả chạy' của trang.

## 📊 Dữ liệu

| Tệp | Nội dung |
|---|---|
| `data/fish_market_full.csv` | 159 con cá 7 loài — loài, khối lượng (g), ba kích thước dài (cm), cao (cm), rộng (cm). Nguồn: [ml_project_lab](https://github.com/adminmrobo/ml_project_lab) |
| `data/airline_passengers.csv` | Số hành khách quốc tế theo tháng 1949~1960 (nghìn người). Dùng ở tuần 11 |

## 📁 Thư mục

```
index.html                  처음 화면 (프롤로그 · 식구 · 두뇌 조립 현황 · 15주 지도)
w01_why_deep_learning.html  1주
w02_mlp_backprop.html       2주
w03_tensor_framework.html   3주
w04_gradient_descent.html   4주
w05_optimizer_regularization.html   5주
w06_convolution.html   6주
w07_lenet5.html   7주
w08_midterm_boss.html   8주 중간 보스
answers.html   8주 교수용 정답·배점
w09_cnn_family_transfer.html   9주
w10_autoencoder_gan.html   10주
w11_rnn_lstm_gru.html   11주
w12_pytorch_text_seq2seq.html   12주
w13_transformer.html   13주
w14_gpt_chatgpt.html   14주
w15_final_boss.html    15주 기말
answers_final.html     기말 정답·배점(교수용)
lecture_kit.html            강의 슬라이드 지침서 만들기 (강의 시간 선택)
notebooks/                  주차별 실습 노트북 (실행 결과 포함)
data/                       공통 데이터
assets/avatar/              캐릭터 표정 그림
assets/img/                 공유 미리보기 등
src/                        빌드 코드 (build.py · page_*.py · code_w*.py · engine_w*.js · brain.js · style.css · items.py)
IMG_PROMPTS.md              그림 요청 지시문
```

Tạo lại: `cd src && python3 make_nb.py 01 && python3 build.py`

## 📄 Giấy phép · ghi nguồn

Văn bản và mã theo [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/deed.zh-hans). Tranh nhân vật (Tiến sĩ, trợ lý Haru, Nhà nghiên cứu Ruồi giấm, AbaBot, thực tập sinh Sia·Moa, X1·X2·X3) không được tái sử dụng khi chưa có sự cho phép của tác giả.

Ví dụ ghi nguồn: 「Haru bot 2 · Phần bộ não — Giáo trình học sâu tuần 15」, Ahn Sangsun (M-Robo), https://adminmrobo.github.io/deep_learning_class_lab/index.vi.html , CC BY-NC 4.0

---

<a id="ja"></a>

**[한국어](#ko) · [English](#en) · [中文](#zh) · [日本語](#ja) · [Oʻzbekcha](#uz) · [Русский](#ru) · [Tiếng Việt](#vi)**

---

<a id="ko"></a>

# ハル2 · 脳編 — 15週 ディープラーニング基本書

ショウジョウバエ研究員と主算ボットが暴走しました。助手ハルをまねた仮想人間 **ハル2** の脳を作るというのです。ハルはパニックに陥り、博士は「これは研究テーマだ」と目を輝かせています。インターンのシア・モアはハル先輩がもう一人増えると喜び、シルエットのX1・X2・X3は顔のある新しいNPCに感動しました。

この本はその脳を **ニューロン一つからGPTまで** 15週かけて組み立て、ディープラーニングを一から学ぶインタラクティブなウェブ教材です。インストールは不要で、ブラウザでボタンを押すと図と数字が一緒に変わります。

- **閲覧** https://adminmrobo.github.io/deep_learning_class_lab/index.ja.html
- **前編** [ハル1 · AIエージェント公式属性ガイド](https://adminmrobo.github.io/agentic_ai_crash_guide/)
- **著者** Ahn Sangsun（(株)M-Robo 代表） · [紹介](https://adminmrobo.github.io/who_am_i/who_am_i.html) · [www.ahnboat.xyz](https://www.ahnboat.xyz)
- **ライセンス** 文章とコードは CC BY-NC 4.0（キャラクターの絵を除く）

## 言語

このシリーズは韓国語の原本と外国語版6つで見ることができます。

- 選び方: 画面最上部のメニューの 🌐 言語選択ボックス、または右下の 🌐 バナーから選びます。選んだ言語はブラウザに記憶されます。
- 自動切り替え: 韓国語ページに初めて入ると、ブラウザの言語が対応言語の場合にその言語版へ移ります。翻訳版のアドレスで入った場合はそのまま開きます。
- アドレスの末尾に `?lang=en` のように付けると、その言語ですぐ開きます。
- 言語版のファイルは `名前.言語コード.html` の形です。

<!-- i18n:langtable -->
| 言語 | ファイル名 | すぐ見る |
|---|---|---|
| 한국어 | `index.html` | [すぐ見る](https://adminmrobo.github.io/deep_learning_class_lab/index.html) |
| English | `index.en.html` | [すぐ見る](https://adminmrobo.github.io/deep_learning_class_lab/index.en.html) |
| 中文 | `index.zh.html` | [すぐ見る](https://adminmrobo.github.io/deep_learning_class_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [すぐ見る](https://adminmrobo.github.io/deep_learning_class_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [すぐ見る](https://adminmrobo.github.io/deep_learning_class_lab/index.uz.html) |
| Русский | `index.ru.html` | [すぐ見る](https://adminmrobo.github.io/deep_learning_class_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [すぐ見る](https://adminmrobo.github.io/deep_learning_class_lab/index.vi.html) |
<!-- /i18n:langtable -->

## 🚀 すぐに始める

1. [最初の画面](https://adminmrobo.github.io/deep_learning_class_lab/index.ja.html)でプロローグを読みます。
2. [1週 · なぜディープラーニングか](https://adminmrobo.github.io/deep_learning_class_lab/w01_why_deep_learning.ja.html)に進みます。忙しければ、いちばん上の **近道** だけをたどってもかまいません。
3. 各週の終わりのクイズに正解すると、ハル2に脳の部品が取り付けられ、ハルのパニックゲージが下がります。

## この本の約束 — 式 ↔ コード

どのステップにも **式 ↔ コードの対応表** があります。数式の記号一つがコードの何行目に対応するかを結びつけて示し、そのコードはノートで実際に実行した結果とともに置いてあります。ページの数字はすべて実行結果です。

## 🗺 15週の目次

前半（1〜7週）は **感覚 — どうやって見分けるか**、後半（9〜14週）は **認知 — 見分けたものを覚え、思い出し、話すか** です。前の週の限界が次の週の問いになります。

| 週 | タイトル | 脳の部品 | 状態 |
|---|---|---|---|
| 1 | [なぜディープラーニングか — 規則では当てられない](w01_why_deep_learning.ja.html) | 最初のニューロンの種 | 公開 |
| 2 | [直線一本では足りない — 多層パーセプトロンと誤差逆伝播法](w02_mlp_backprop.ja.html) | 隠れ層の回路板 | 公開 |
| 3 | [道具を手にする — テンソルとフレームワーク](w03_tensor_framework.ja.html) | テンソルの作業台 | 公開 |
| 4 | [下る道を選ぶ — 勾配降下法・学習率・初期化](w04_gradient_descent.ja.html) | 学習速度のダイヤル | 公開 |
| 5 | [丸暗記せず、より当てる — オプティマイザと正則化](w05_optimizer_regularization.ja.html) | 枝刈りのハサミ | 公開 |
| 6 | [走査するフィルタ — 畳み込みとプーリング](w06_convolution.ja.html) | 複眼レンズ | 公開 |
| 7 | [最初のCNN — LeNet-5](w07_lenet5.ja.html) | 数字を読む目のチップ | 公開 |
| **8** | [**中間ボス — 初出勤の試験**](w08_midterm_boss.ja.html)（シア版 vs モア版のハル） · [正解・配点](answers.ja.html) | — | 公開 |
| 9 | [経験を借りる — CNNの系譜と転移学習](w09_cnn_family_transfer.ja.html) | 経験のアルバム | 公開 |
| 10 | [要約して覚え、思い出す — オートエンコーダとGAN](w10_autoencoder_gan.ja.html) | 夢のプロジェクター | 公開 |
| 11 | [時間の中で覚え、忘れる — RNN・LSTM・GRU](w11_rnn_lstm_gru.ja.html) | 時間メモ帳と消しゴム | 公開 |
| 12 | 聞いて理解してから話す — PyTorch・テキスト・エンコーダ-デコーダ](w12_pytorch_text_seq2seq.ja.html) | 通訳ヘッドセット | 公開 |
| 13 | 必要なところに注意を向ける — Transformerの構造と組み立て](w13_transformer.ja.html) | 注意のスポットライト | 公開 |
| 14 | 次の言葉を予想しながら会話する — GPTからChatGPTまで](w14_gpt_chatgpt.ja.html) | 会話エンジン | 公開 |
| **15** | [**最終ボス — ひとりでハル勤務**](w15_final_boss.ja.html)（シア版 vs モア版のハル、ハルの同意） · [正解・配点](answers_final.ja.html) | — | 公開 |

## 👥 研究室のみなさん

| 名前 | このシリーズでの役割 |
|---|---|
| 博士 | 仮想のハルを作ることに誰より関心。概念を解き、判定は数字で |
| 助手（ハル） | 自分をまねた仮想人間にパニック。それでも実験を自分で回し、難しい記号を代わりに尋ねる |
| ショウジョウバエ研究員 | 暴走① 「ニューロン一つから！」基準線と初めて見るデータで確かめ、毎週次週の問いを出す |
| 主算ボット | 暴走② 「いちばん大きく、一度に！」試験週の評価団長 |
| シア · モア | インターン。それぞれシア版・モア版のハルを組み立て、中間・期末で競う |
| X1 · X2 · X3 | シルエットのエキストラ。魚市場の選別工場（X1）、金融・セキュリティ（X2）、サービス・メディア（X3）の出勤ミションの依頼人 |

## 🧑‍🏫 講義をされる方へ

ウェブページは一人で読む教材なので、授業時間は決めていません。[講義スライド指針書](https://adminmrobo.github.io/deep_learning_class_lab/lecture_kit.ja.html)で週・講義時間（50〜180分）・実習の割合・聴衆・作りたい形式を選ぶと、その時間に合わせたスライド制作指針書（マークダウン）を作ります。スライド数、区間ごとの時間割、スライドごとに入れる内容と発表者ノート、実習の進行表が入っており、時間が短くても式 ↔ コードのスライドは省きません。

## 💻 コードの実行（Colab）

`notebooks/` フォルダのノート（例: `w01_perceptron.ipynb`）を [Colab](https://colab.research.google.com/) に上げ、上から順に実行してください。データはGitHubから直接読みます。ページの「実行結果」の箱と同じ数字が出るはずです。

## 📊 データ

| ファイル | 内容 |
|---|---|
| `data/fish_market_full.csv` | 魚7種159匹 — 種、重さ（g）、長さ三つ（cm）、高さ（cm）、幅（cm）。出典: [ml_project_lab](https://github.com/adminmrobo/ml_project_lab) |
| `data/airline_passengers.csv` | 1949〜1960年の月別国際線旅客数（千人）。11週で使用 |

## 📁 フォルダ

```
index.html                  처음 화면 (프롤로그 · 식구 · 두뇌 조립 현황 · 15주 지도)
w01_why_deep_learning.html  1주
w02_mlp_backprop.html       2주
w03_tensor_framework.html   3주
w04_gradient_descent.html   4주
w05_optimizer_regularization.html   5주
w06_convolution.html   6주
w07_lenet5.html   7주
w08_midterm_boss.html   8주 중간 보스
answers.html   8주 교수용 정답·배점
w09_cnn_family_transfer.html   9주
w10_autoencoder_gan.html   10주
w11_rnn_lstm_gru.html   11주
w12_pytorch_text_seq2seq.html   12주
w13_transformer.html   13주
w14_gpt_chatgpt.html   14주
w15_final_boss.html    15주 기말
answers_final.html     기말 정답·배점(교수용)
lecture_kit.html            강의 슬라이드 지침서 만들기 (강의 시간 선택)
notebooks/                  주차별 실습 노트북 (실행 결과 포함)
data/                       공통 데이터
assets/avatar/              캐릭터 표정 그림
assets/img/                 공유 미리보기 등
src/                        빌드 코드 (build.py · page_*.py · code_w*.py · engine_w*.js · brain.js · style.css · items.py)
IMG_PROMPTS.md              그림 요청 지시문
```

作り直し: `cd src && python3 make_nb.py 01 && python3 build.py`

## 📄 ライセンス · 出典表記

文章とコードは [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/deed.ja) です。キャラクターの絵（博士、助手ハル、ショウジョウバエ研究員、主算ボット、インターンのシア・モア、X1・X2・X3）は著作権者の許可なく再利用できません。

出典の表記例：「ハルボット 2 · 脳編 — 15週 ディープラーニング基本書」、Ahn Sangsun（(株)M-Robo）、https://adminmrobo.github.io/deep_learning_class_lab/index.ja.html 、CC BY-NC 4.0

---

<a id="en"></a>

# Haru 2 · Brain Edition — Week 15 deep learning primer

Fruit Fly Researcher and AbaBot went wild. They say they will build the brain of **Haru 2**, a virtual human modeled on the assistant Haru. Haru panicked, and the Doctor sparkled, saying "this is a research topic." Intern Sia and Moa were excited that a senior Haru would be added, and the silhouettes X1, X2, and X3 were moved by the new NPC with a face.

This book is an interactive web textbook where you assemble that brain over 15 weeks, from **a single neuron to GPT**, and learn deep learning from scratch. Nothing to install: press buttons in the browser and the diagrams and numbers change together.

- **Visit** https://adminmrobo.github.io/deep_learning_class_lab/index.en.html
- **Previous volume** [Haru 1 · AI Agent Official Attribute Guide](https://adminmrobo.github.io/agentic_ai_crash_guide/)
- **Author** Ahn Sangsun (CEO, M-Robo Inc.) · [About](https://adminmrobo.github.io/who_am_i/who_am_i.html) · [www.ahnboat.xyz](https://www.ahnboat.xyz)
- **License** Text and code CC BY-NC 4.0 (character illustrations excluded)

## Language

This series is available in the Korean original and six foreign-language editions.

- How to choose: pick from the 🌐 language selector box in the top menu bar or the 🌐 banner at the bottom right. The chosen language is remembered by the browser.
- Automatic switching: when you first enter a Korean page, if your browser language is a supported one, you are moved to that language's edition. Opening a translated address opens it as is.
- Appending `?lang=en` to the address opens it directly in that language.
- Language edition files take the form `name.languagecode.html`.

<!-- i18n:langtable -->
| Language | File name | Go directly |
|---|---|---|
| 한국어 | `index.html` | [Go directly](https://adminmrobo.github.io/deep_learning_class_lab/index.html) |
| English | `index.en.html` | [Go directly](https://adminmrobo.github.io/deep_learning_class_lab/index.en.html) |
| 中文 | `index.zh.html` | [Go directly](https://adminmrobo.github.io/deep_learning_class_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Go directly](https://adminmrobo.github.io/deep_learning_class_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Go directly](https://adminmrobo.github.io/deep_learning_class_lab/index.uz.html) |
| Русский | `index.ru.html` | [Go directly](https://adminmrobo.github.io/deep_learning_class_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Go directly](https://adminmrobo.github.io/deep_learning_class_lab/index.vi.html) |
<!-- /i18n:langtable -->

## 🚀 Get started

1. Read the prologue on the [home screen](https://adminmrobo.github.io/deep_learning_class_lab/index.en.html).
2. Go into [Week 1 · Why deep learning](https://adminmrobo.github.io/deep_learning_class_lab/w01_why_deep_learning.en.html). If you're busy, just follow the **quick path** at the top.
3. Each week, solving the quiz at the end attaches a brain part to Haru 2 and lowers Haru's panic gauge.

## This book's promise — equation ↔ code

Every step has an **equation ↔ code correspondence table**. It pairs each symbol in the formula with the line number in the code, and the code is shown alongside the results actually run on the laptop. Every number on the page is an execution result.

## 🗺 15-week table of contents

The first half (Weeks 1–7) is **sensation — how we recognize**, and the second half (Weeks 9–14) is **cognition — whether we remember, recall, and speak with what we recognized**. A limit of the previous week becomes the question of the next.

| Week | Title | Brain part | Status |
|---|---|---|---|
| 1 | [Why deep learning — rules can't get it right](w01_why_deep_learning.en.html) | First neuron seed | Open |
| 2 | [One line isn't enough — multilayer perceptron and backpropagation](w02_mlp_backprop.en.html) | Hidden-layer circuit board | Open |
| 3 | [Get the tools in hand — tensors and frameworks](w03_tensor_framework.en.html) | Tensor workbench | Open |
| 4 | [Choose the way down — gradient descent, learning rate, initialization](w04_gradient_descent.en.html) | Learning-rate dial | Open |
| 5 | [Memorize less, hit more — optimizers and regularization](w05_optimizer_regularization.en.html) | Pruning shears | Open |
| 6 | [Scanning filters — convolution and pooling](w06_convolution.en.html) | Compound eye lens | Open |
| 7 | [First CNN — LeNet-5](w07_lenet5.en.html) | digit-reading eye chip | Open |
| **8** | [**Midterm boss — first day of work exam**](w08_midterm_boss.en.html) (Sia's version vs Moa's version Haru) · [Answers and scoring](answers.en.html) | — | Open |
| 9 | [Borrowing experience — CNN lineage and transfer learning](w09_cnn_family_transfer.en.html) | Experience album | Open |
| 10 | [Remember and recall by summarizing — autoencoders and GANs](w10_autoencoder_gan.en.html) | Dream projector | Open |
| 11 | [Remember and forget over time — RNN, LSTM, GRU](w11_rnn_lstm_gru.en.html) | Time notepad and eraser | Open |
| 12 | [Listen, understand, then speak — PyTorch, text, encoder-decoder](w12_pytorch_text_seq2seq.en.html) | Interpreter headset | Open |
| 13 | [Pay attention where needed — transformer structure and assembly](w13_transformer.en.html) | Attention spotlight | Open |
| 14 | [Converse by anticipating the next word — from GPT to ChatGPT](w14_gpt_chatgpt.en.html) | Conversation engine | Open |
| **15** | [**Final boss — working a day alone**](w15_final_boss.en.html) (Sia's version vs Moa's version Haru, Haru's consent) · [Answers and scoring](answers_final.en.html) | — | Open |

## 👥 Lab members

| Name | In this series |
|---|---|
| Doctor | Most interested in making a virtual Haru. Explains concepts and judges with numbers |
| Assistant (Haru) | Panics at being modeled as a virtual human. Still runs experiments herself and asks about hard symbols on everyone's behalf |
| Fruit Fly Researcher | Wild ① "Start from a single neuron!" Checks with baselines and unseen data, asks next week's question each week |
| AbaBot | Wild ② "Biggest, all at once!" Chief of the evaluation panel in exam weeks |
| Sia · Moa | Interns. Each assembles a Haru of Sia's version or Moa's version and they compete in the midterm and final |
| X1 · X2 · X3 | Silhouette extras. Clients for the first-day-of-work missions at a fish auction selection plant (X1), finance and security (X2), and service and media (X3) |

## 🧑‍🏫 To instructors

The web pages are textbooks for solo reading, so no class time is set. Choose the week, lesson length (50–180 minutes), practice ratio, audience, and output format on the [lecture slide guide](https://adminmrobo.github.io/deep_learning_class_lab/lecture_kit.en.html), and it will produce a slide-making guide (Markdown) fitted to that time. It includes the number of slides, a timetable by section, content and presenter notes for each slide, and a practice progression chart; even when time is short, equation ↔ code slides are not dropped.

## 💻 Running code (Colab)

Upload the notebooks in the `notebooks/` folder (e.g., `w01_perceptron.ipynb`) to [Colab](https://colab.research.google.com/) and run them from the top. Data is read directly from GitHub. The same numbers as the 'execution result' box on the page should appear.

## 📊 Data

| Files | Content |
|---|---|
| `data/fish_market_full.csv` | 159 fish of 7 species — species, weight (g), three lengths (cm), height (cm), width (cm). Source: [ml_project_lab](https://github.com/adminmrobo/ml_project_lab) |
| `data/airline_passengers.csv` | Monthly international airline passenger counts from 1949–1960 (thousands). Used in Week 11 |

## 📁 Folders

```
index.html                  처음 화면 (프롤로그 · 식구 · 두뇌 조립 현황 · 15주 지도)
w01_why_deep_learning.html  1주
w02_mlp_backprop.html       2주
w03_tensor_framework.html   3주
w04_gradient_descent.html   4주
w05_optimizer_regularization.html   5주
w06_convolution.html   6주
w07_lenet5.html   7주
w08_midterm_boss.html   8주 중간 보스
answers.html   8주 교수용 정답·배점
w09_cnn_family_transfer.html   9주
w10_autoencoder_gan.html   10주
w11_rnn_lstm_gru.html   11주
w12_pytorch_text_seq2seq.html   12주
w13_transformer.html   13주
w14_gpt_chatgpt.html   14주
w15_final_boss.html    15주 기말
answers_final.html     기말 정답·배점(교수용)
lecture_kit.html            강의 슬라이드 지침서 만들기 (강의 시간 선택)
notebooks/                  주차별 실습 노트북 (실행 결과 포함)
data/                       공통 데이터
assets/avatar/              캐릭터 표정 그림
assets/img/                 공유 미리보기 등
src/                        빌드 코드 (build.py · page_*.py · code_w*.py · engine_w*.js · brain.js · style.css · items.py)
IMG_PROMPTS.md              그림 요청 지시문
```

To rebuild: `cd src && python3 make_nb.py 01 && python3 build.py`

## 📄 License · attribution

Text and code are [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/deed.ja). The character illustrations (Doctor, Assistant Haru, Fruit Fly Researcher, AbaBot, Interns Sia and Moa, X1·X2·X3) may not be reused without permission from the copyright holder.

Attribution example: 「Haru Bot 2 · Brain Edition — 15-Week Deep Learning Basics」, Ahn Sangsun ((Ltd.) M-Robo), https://adminmrobo.github.io/deep_learning_class_lab/index.en.html , CC BY-NC 4.0

---

<a id="zh"></a>

# 哈鲁Bot 2 · 大脑篇 — 15周深度学习基础教材

果蝇研究员和算盘宝发狂了。他们说要为模仿助手 Haru 的 **Haru2** 造一个大脑。Haru 陷入恐慌，博士则两眼放光地说“这是研究课题”。实习生西娅、茉雅为多了一位 Haru 前辈而兴奋，剪影 X1、X2、X3 则为有脸的新 NPC 感动。

本书带你用 15 周时间，从**一个神经元到 GPT**，一步步组装这个大脑，从零学习深度学习的交互式网页教材。无需安装，在浏览器里点按钮，图形和数字会一起变化。

- **访问** https://adminmrobo.github.io/deep_learning_class_lab/index.zh.html
- **前篇** [Haru1 · AI 代理官方属性指南](https://adminmrobo.github.io/agentic_ai_crash_guide/)
- **作者** Ahn Sangsun（(株)M-Robo CEO） · [简介](https://adminmrobo.github.io/who_am_i/who_am_i.html) · [www.ahnboat.xyz](https://www.ahnboat.xyz)
- **许可** 文字与代码 CC BY-NC 4.0（不含角色插画）

## 语言

本系列提供韩文原版和6个外文译本。

- 选择方法：在页面最上方菜单的 🌐 语言选择框，或右下角 🌐 横幅中选择。所选语言会记存在浏览器中。
- 自动切换：首次访问韩文页面时，如果浏览器语言是支持的语言，会自动切换到该语言版本。通过译本地址访问则直接打开。
- 在网址末尾加上 `?lang=en` 之类即可直接以该语言打开。
- 语言版文件名格式为 `名称.语言代码.html`。

<!-- i18n:langtable -->
| 语言 | 文件名 | 直接打开 |
|---|---|---|
| 한국어 | `index.html` | [直接打开](https://adminmrobo.github.io/deep_learning_class_lab/index.html) |
| English | `index.en.html` | [直接打开](https://adminmrobo.github.io/deep_learning_class_lab/index.en.html) |
| 中文 | `index.zh.html` | [直接打开](https://adminmrobo.github.io/deep_learning_class_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [直接打开](https://adminmrobo.github.io/deep_learning_class_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [直接打开](https://adminmrobo.github.io/deep_learning_class_lab/index.uz.html) |
| Русский | `index.ru.html` | [直接打开](https://adminmrobo.github.io/deep_learning_class_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [直接打开](https://adminmrobo.github.io/deep_learning_class_lab/index.vi.html) |
<!-- /i18n:langtable -->

## 🚀 立即开始

1. 从 [首页](https://adminmrobo.github.io/deep_learning_class_lab/index.zh.html) 阅读序言。
2. 进入 [第1周 · 为什么是深度学习](https://adminmrobo.github.io/deep_learning_class_lab/w01_why_deep_learning.zh.html)。时间紧的话，只跟着最上方的 **快速路线** 走也可以。
3. 每周末尾答对测验，Haru2 就会装上一个大脑零件，Haru 的恐慌槽也会下降。

## 本书的约定 — 公式 ↔ 代码

每个步骤都有 **公式 ↔ 代码对照表**：把公式中的每个符号对应到代码的第几行，并附上在笔记本中实际运行的结果。页面上的数字全部都是运行结果。

## 🗺 15周目录

前半（第1~7周）是 **感觉——如何辨认**，后半（第9~14周）是 **认知——如何记住、回忆并表达所辨认的内容**。前一周的局限成为下一周的问题。

| 周 | 标题 | 大脑零件 | 状态 |
|---|---|---|---|
| 1 | [为什么是深度学习 — 规则算不出来](w01_why_deep_learning.zh.html) | 第一个神经元种子 | 公开 |
| 2 | [一条直线不够 — 多层感知机与反向传播](w02_mlp_backprop.zh.html) | 隐藏层电路板 | 公开 |
| 3 | [把工具握在手中 — 张量与框架](w03_tensor_framework.zh.html) | 张量工作台 | 公开 |
| 4 | [选择下降的路 — 梯度下降、学习率与初始化](w04_gradient_descent.zh.html) | 学习速度旋钮 | 公开 |
| 5 | [少背多对 — 优化器与正则化](w05_optimizer_regularization.zh.html) | 剪枝剪刀 | 公开 |
| 6 | [扫视的滤镜 — 卷积与池化](w06_convolution.zh.html) | 复眼镜头 | 公开 |
| 7 | [第一个 CNN — LeNet-5](w07_lenet5.zh.html) | 数字识别眼芯片 | 公开 |
| **8** | [**期中 Boss — 第一次上班考试**](w08_midterm_boss.zh.html)（西娅版 vs 茉雅版 Haru） · [答案·评分](answers.zh.html) | — | 公开 |
| 9 | [借用经验 — CNN 家族与迁移学习](w09_cnn_family_transfer.zh.html) | 经验相册 | 公开 |
| 10 | [概括后记住并回忆 — 自编码器与 GAN](w10_autoencoder_gan.zh.html) | 梦境投影仪 | 公开 |
| 11 | [在时间中记住与遗忘 — RNN·LSTM·GRU](w11_rnn_lstm_gru.zh.html) | 时间备忘录与橡皮擦 | 公开 |
| 12 | [听懂之后再说 — PyTorch、文本与编码器-解码器](w12_pytorch_text_seq2seq.zh.html) | 同声传译耳机 | 公开 |
| 13 | [在需要之处集中注意 — Transformer 结构与组装](w13_transformer.zh.html) | 注意力聚光灯 | 公开 |
| 14 | [边预测下一句边对话 — 从 GPT 到 ChatGPT](w14_gpt_chatgpt.zh.html) | 对话引擎 | 公开 |
| **15** | [**最终 Boss — 独自完成一天的工作**](w15_final_boss.zh.html)（西娅版 vs 茉雅版 Haru，Haru 的同意） · [答案·评分](answers_final.zh.html) | — | 公开 |

## 👥 实验室成员

| 名字 | 在本系列中 |
|---|---|
| 博士 | 对打造虚拟 Haru 最感兴趣。讲解概念，判定用数字 |
| 助手（哈鲁） | 因为自己被模仿成虚拟人而恐慌。但仍亲自运行实验，代为询问难懂的符号 |
| 果蝇研究员 | 发狂 ①“先从一个神经元开始！”用基准线和未见过的数据确认，每周提出下一周的问题 |
| 算盘宝 | 发狂 ②“要最大，一次到位！”测验周的评审团长 |
| 西娅 · 茉雅 | 实习生。各自组装西娅版、茉雅版 Haru，在期中期末对决 |
| X1 · X2 · X3 | 剪影群众演员。鱼市分拣工厂（X1）、金融安全（X2）、服务媒体（X3）的上班任务委托人 |

## 🧑‍🏫 致授课教师

网页是供独自阅读的教材，因此没有设定上课时间。在 [讲义幻灯片指南](https://adminmrobo.github.io/deep_learning_class_lab/lecture_kit.zh.html) 中选择周次、授课时长（50~180 分钟）、实践比例、听众和输出格式，即可生成按该时长定制的幻灯片制作指南（Markdown）。包含幻灯片数量、各部分时间表、每张幻灯片的内容与讲者备注、实践进度表；即使时间很短，公式 ↔ 代码幻灯片也不会省略。

## 💻 运行代码（Colab）

把 `notebooks/` 文件夹中的笔记本（例如 `w01_perceptron.ipynb`）上传到 [Colab](https://colab.research.google.com/)，从上到下运行即可。数据直接从 GitHub 读取。应得到与页面“运行结果”框中相同的数字。

## 📊 数据

| 文件 | 内容 |
|---|---|
| `data/fish_market_full.csv` | 7 种鱼 159 条 — 种类、重量(g)、三种长度(cm)、高度(cm)、宽度(cm)。出处：[ml_project_lab](https://github.com/adminmrobo/ml_project_lab) |
| `data/airline_passengers.csv` | 1949~1960 年每月国际航线乘客数（千人）。第11周使用 |

## 📁 文件夹

```
index.html                  처음 화면 (프롤로그 · 식구 · 두뇌 조립 현황 · 15주 지도)
w01_why_deep_learning.html  1주
w02_mlp_backprop.html       2주
w03_tensor_framework.html   3주
w04_gradient_descent.html   4주
w05_optimizer_regularization.html   5주
w06_convolution.html   6주
w07_lenet5.html   7주
w08_midterm_boss.html   8주 중간 보스
answers.html   8주 교수용 정답·배점
w09_cnn_family_transfer.html   9주
w10_autoencoder_gan.html   10주
w11_rnn_lstm_gru.html   11주
w12_pytorch_text_seq2seq.html   12주
w13_transformer.html   13주
w14_gpt_chatgpt.html   14주
w15_final_boss.html    15주 기말
answers_final.html     기말 정답·배점(교수용)
lecture_kit.html            강의 슬라이드 지침서 만들기 (강의 시간 선택)
notebooks/                  주차별 실습 노트북 (실행 결과 포함)
data/                       공통 데이터
assets/avatar/              캐릭터 표정 그림
assets/img/                 공유 미리보기 등
src/                        빌드 코드 (build.py · page_*.py · code_w*.py · engine_w*.js · brain.js · style.css · items.py)
IMG_PROMPTS.md              그림 요청 지시문
```

重新生成：`cd src && python3 make_nb.py 01 && python3 build.py`

## 📄 许可 · 署名

文字与代码遵循 [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/deed.ja)。角色插画（博士、助手 Haru、果蝇研究员、算盘宝、实习生西娅·茉雅、X1·X2·X3）未经版权人许可不得再利用。

来源标注示例：「Haru Bot 2 · 大脑篇 — 15周深度学习入门书」，Ahn Sangsun（M-Robo 有限公司），https://adminmrobo.github.io/deep_learning_class_lab/index.zh.html ，CC BY-NC 4.0

---

<a id="ja"></a>

# ハル2 · 脳編 — 15週 ディープラーニング基本書

ショウジョウバエ研究員と主算ボットが暴走しました。助手ハルをまねた仮想人間 **ハル2** の脳を作るというのです。ハルはパニックに陥り、博士は「これは研究テーマだ」と目を輝かせています。インターンのシア・モアはハル先輩がもう一人増えると喜び、シルエットのX1・X2・X3は顔のある新しいNPCに感動しました。

この本はその脳を **ニューロン一つからGPTまで** 15週かけて組み立て、ディープラーニングを一から学ぶインタラクティブなウェブ教材です。インストールは不要で、ブラウザでボタンを押すと図と数字が一緒に変わります。

- **閲覧** https://adminmrobo.github.io/deep_learning_class_lab/index.ja.html
- **前編** [ハル1 · AIエージェント公式属性ガイド](https://adminmrobo.github.io/agentic_ai_crash_guide/)
- **著者** Ahn Sangsun（(株)M-Robo 代表） · [紹介](https://adminmrobo.github.io/who_am_i/who_am_i.html) · [www.ahnboat.xyz](https://www.ahnboat.xyz)
- **ライセンス** 文章とコードは CC BY-NC 4.0（キャラクターの絵を除く）

## 言語

このシリーズは韓国語の原本と外国語版6つで見ることができます。

- 選び方: 画面最上部のメニューの 🌐 言語選択ボックス、または右下の 🌐 バナーから選びます。選んだ言語はブラウザに記憶されます。
- 自動切り替え: 韓国語ページに初めて入ると、ブラウザの言語が対応言語の場合にその言語版へ移ります。翻訳版のアドレスで入った場合はそのまま開きます。
- アドレスの末尾に `?lang=en` のように付けると、その言語ですぐ開きます。
- 言語版のファイルは `名前.言語コード.html` の形です。

<!-- i18n:langtable -->
| 言語 | ファイル名 | すぐ見る |
|---|---|---|
| 한국어 | `index.html` | [すぐ見る](https://adminmrobo.github.io/deep_learning_class_lab/index.html) |
| English | `index.en.html` | [すぐ見る](https://adminmrobo.github.io/deep_learning_class_lab/index.en.html) |
| 中文 | `index.zh.html` | [すぐ見る](https://adminmrobo.github.io/deep_learning_class_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [すぐ見る](https://adminmrobo.github.io/deep_learning_class_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [すぐ見る](https://adminmrobo.github.io/deep_learning_class_lab/index.uz.html) |
| Русский | `index.ru.html` | [すぐ見る](https://adminmrobo.github.io/deep_learning_class_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [すぐ見る](https://adminmrobo.github.io/deep_learning_class_lab/index.vi.html) |
<!-- /i18n:langtable -->

## 🚀 すぐに始める

1. [最初の画面](https://adminmrobo.github.io/deep_learning_class_lab/index.ja.html)でプロローグを読みます。
2. [1週 · なぜディープラーニングか](https://adminmrobo.github.io/deep_learning_class_lab/w01_why_deep_learning.ja.html)に進みます。忙しければ、いちばん上の **近道** だけをたどってもかまいません。
3. 各週の終わりのクイズに正解すると、ハル2に脳の部品が取り付けられ、ハルのパニックゲージが下がります。

## この本の約束 — 式 ↔ コード

どのステップにも **式 ↔ コードの対応表** があります。数式の記号一つがコードの何行目に対応するかを結びつけて示し、そのコードはノートで実際に実行した結果とともに置いてあります。ページの数字はすべて実行結果です。

## 🗺 15週の目次

前半（1〜7週）は **感覚 — どうやって見分けるか**、後半（9〜14週）は **認知 — 見分けたものを覚え、思い出し、話すか** です。前の週の限界が次の週の問いになります。

| 週 | タイトル | 脳の部品 | 状態 |
|---|---|---|---|
| 1 | [なぜディープラーニングか — 規則では当てられない](w01_why_deep_learning.ja.html) | 最初のニューロンの種 | 公開 |
| 2 | [直線一本では足りない — 多層パーセプトロンと誤差逆伝播法](w02_mlp_backprop.ja.html) | 隠れ層の回路板 | 公開 |
| 3 | [道具を手にする — テンソルとフレームワーク](w03_tensor_framework.ja.html) | テンソルの作業台 | 公開 |
| 4 | [下る道を選ぶ — 勾配降下法・学習率・初期化](w04_gradient_descent.ja.html) | 学習速度のダイヤル | 公開 |
| 5 | [丸暗記せず、より当てる — オプティマイザと正則化](w05_optimizer_regularization.ja.html) | 枝刈りのハサミ | 公開 |
| 6 | [走査するフィルタ — 畳み込みとプーリング](w06_convolution.ja.html) | 複眼レンズ | 公開 |
| 7 | [最初のCNN — LeNet-5](w07_lenet5.ja.html) | 数字を読む目のチップ | 公開 |
| **8** | [**中間ボス — 初出勤の試験**](w08_midterm_boss.ja.html)（シア版 vs モア版のハル） · [正解・配点](answers.ja.html) | — | 公開 |
| 9 | [経験を借りる — CNNの系譜と転移学習](w09_cnn_family_transfer.ja.html) | 経験のアルバム | 公開 |
| 10 | [要約して覚え、思い出す — オートエンコーダとGAN](w10_autoencoder_gan.ja.html) | 夢のプロジェクター | 公開 |
| 11 | [時間の中で覚え、忘れる — RNN・LSTM・GRU](w11_rnn_lstm_gru.ja.html) | 時間メモ帳と消しゴム | 公開 |
| 12 | 聞いて理解してから話す — PyTorch・テキスト・エンコーダ-デコーダ](w12_pytorch_text_seq2seq.ja.html) | 通訳ヘッドセット | 公開 |
| 13 | 必要なところに注意を向ける — Transformerの構造と組み立て](w13_transformer.ja.html) | 注意のスポットライト | 公開 |
| 14 | 次の言葉を予想しながら会話する — GPTからChatGPTまで](w14_gpt_chatgpt.ja.html) | 会話エンジン | 公開 |
| **15** | [**最終ボス — ひとりでハル勤務**](w15_final_boss.ja.html)（シア版 vs モア版のハル、ハルの同意） · [正解・配点](answers_final.ja.html) | — | 公開 |

## 👥 研究室のみなさん

| 名前 | このシリーズでの役割 |
|---|---|
| 博士 | 仮想のハルを作ることに誰より関心。概念を解き、判定は数字で |
| 助手（ハル） | 自分をまねた仮想人間にパニック。それでも実験を自分で回し、難しい記号を代わりに尋ねる |
| ショウジョウバエ研究員 | 暴走① 「ニューロン一つから！」基準線と初めて見るデータで確かめ、毎週次週の問いを出す |
| 主算ボット | 暴走② 「いちばん大きく、一度に！」試験週の評価団長 |
| シア · モア | インターン。それぞれシア版・モア版のハルを組み立て、中間・期末で競う |
| X1 · X2 · X3 | シルエットのエキストラ。魚市場の選別工場（X1）、金融・セキュリティ（X2）、サービス・メディア（X3）の出勤ミションの依頼人 |

## 🧑‍🏫 講義をされる方へ

ウェブページは一人で読む教材なので、授業時間は決めていません。[講義スライド指針書](https://adminmrobo.github.io/deep_learning_class_lab/lecture_kit.ja.html)で週・講義時間（50〜180分）・実習の割合・聴衆・作りたい形式を選ぶと、その時間に合わせたスライド制作指針書（マークダウン）を作ります。スライド数、区間ごとの時間割、スライドごとに入れる内容と発表者ノート、実習の進行表が入っており、時間が短くても式 ↔ コードのスライドは省きません。

## 💻 コードの実行（Colab）

`notebooks/` フォルダのノート（例: `w01_perceptron.ipynb`）を [Colab](https://colab.research.google.com/) に上げ、上から順に実行してください。データはGitHubから直接読みます。ページの「実行結果」の箱と同じ数字が出るはずです。

## 📊 データ

| ファイル | 内容 |
|---|---|
| `data/fish_market_full.csv` | 魚7種159匹 — 種、重さ（g）、長さ三つ（cm）、高さ（cm）、幅（cm）。出典: [ml_project_lab](https://github.com/adminmrobo/ml_project_lab) |
| `data/airline_passengers.csv` | 1949〜1960年の月別国際線旅客数（千人）。11週で使用 |

## 📁 フォルダ

```
index.html                  처음 화면 (프롤로그 · 식구 · 두뇌 조립 현황 · 15주 지도)
w01_why_deep_learning.html  1주
w02_mlp_backprop.html       2주
w03_tensor_framework.html   3주
w04_gradient_descent.html   4주
w05_optimizer_regularization.html   5주
w06_convolution.html   6주
w07_lenet5.html   7주
w08_midterm_boss.html   8주 중간 보스
answers.html   8주 교수용 정답·배점
w09_cnn_family_transfer.html   9주
w10_autoencoder_gan.html   10주
w11_rnn_lstm_gru.html   11주
w12_pytorch_text_seq2seq.html   12주
w13_transformer.html   13주
w14_gpt_chatgpt.html   14주
w15_final_boss.html    15주 기말
answers_final.html     기말 정답·배점(교수용)
lecture_kit.html            강의 슬라이드 지침서 만들기 (강의 시간 선택)
notebooks/                  주차별 실습 노트북 (실행 결과 포함)
data/                       공통 데이터
assets/avatar/              캐릭터 표정 그림
assets/img/                 공유 미리보기 등
src/                        빌드 코드 (build.py · page_*.py · code_w*.py · engine_w*.js · brain.js · style.css · items.py)
IMG_PROMPTS.md              그림 요청 지시문
```

作り直し: `cd src && python3 make_nb.py 01 && python3 build.py`

## 📄 ライセンス · 出典表記

文章とコードは [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/deed.ja) です。キャラクターの絵（博士、助手ハル、ショウジョウバエ研究員、主算ボット、インターンのシア・モア、X1・X2・X3）は著作権者の許可なく再利用できません。

出典の表記例：「ハルボット 2 · 脳編 — 15週 ディープラーニング基本書」、Ahn Sangsun（(株)M-Robo）、https://adminmrobo.github.io/deep_learning_class_lab/index.ja.html 、CC BY-NC 4.0

---

<a id="uz"></a>

# Haru-2 · miya qismi — 15 haftalik chuqur o‘rganish asosiy darsligi

Meva pashshasi tadqiqotchisi va Xisobchi bot jinnilik qilishdi. Yordamchi Haruni andoza qilgan virtual odam **Haru-2** miyasini yasamoqchi bo‘lishdi. Haru vahimaga tushdi, Doktor “bu tadqiqot mavzusi” deb ko‘zlari yonib ketdi. Stajyorlar Sia va Moa Haru opasi yana bitta bo‘lishidan xursand bo‘lishdi, siluet X1, X2, X3 esa yuzli yangi NPC’lardan hayratga tushdi.

Bu kitob o‘sha miyani **bitta neyrondan GPT gacha** 15 hafta davomida yig‘ib, chuqur o‘rganishni noldan o‘rgatadigan interaktiv veb darslikdir. Hech narsa o‘rnatmasdan, brauzerda tugmani bossangiz rasm va raqamlar birga o‘zgaradi.

- **Ko‘rish** https://adminmrobo.github.io/deep_learning_class_lab/index.uz.html
- **Oldingi qism** [Haru-1 · AI agentining rasmiy xususiyatlar qo‘llanmasi](https://adminmrobo.github.io/agentic_ai_crash_guide/)
- **Muallif** Ahn Sangsun ((M-Robo MCHJ rahbari) · [Tanishuv](https://adminmrobo.github.io/who_am_i/who_am_i.html) · [www.ahnboat.xyz](https://www.ahnboat.xyz)
- **Litsenziya** Matn va kod CC BY-NC 4.0 (personaj rasmlari bundan mustasno)

## Til

Bu seriya koreys tilidagi asl nusxasi va 6 ta chet tili tarjimasi bilan o‘qiladi.

- Tanlash: sahifaning eng yuqori menyusidagi 🌐 til tanlash qutisi yoki pastki o‘ng burchakdagi 🌐 bannerdan tanlang. Tanlangan til brauzerda eslab qolinadi.
- Avtomatik o‘tish: koreyscha sahifaga birinchi marta kirganda, brauzer tili qo‘llab-quvvatlanadigan bo‘lsa, o‘sha tildagi nusxaga o‘tkaziladi. Tarjima manzili orqali kirilsa, shu sahifa ochiladi.
- Manzil oxiriga `?lang=en` kabi qo‘shsangiz, o‘sha tilda to‘g‘ridan-to‘g‘ri ochiladi.
- Tilli fayllar `nom.tilkodi.html` ko‘rinishida.

<!-- i18n:langtable -->
| Til | Fayl nomi | To‘g‘ridan-to‘g‘ri ochish |
|---|---|---|
| 한국어 | `index.html` | [Ochish](https://adminmrobo.github.io/deep_learning_class_lab/index.html) |
| English | `index.en.html` | [Ochish](https://adminmrobo.github.io/deep_learning_class_lab/index.en.html) |
| 中文 | `index.zh.html` | [Ochish](https://adminmrobo.github.io/deep_learning_class_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Ochish](https://adminmrobo.github.io/deep_learning_class_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Ochish](https://adminmrobo.github.io/deep_learning_class_lab/index.uz.html) |
| Русский | `index.ru.html` | [Ochish](https://adminmrobo.github.io/deep_learning_class_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Ochish](https://adminmrobo.github.io/deep_learning_class_lab/index.vi.html) |
<!-- /i18n:langtable -->

## 🚀 Darhol boshlash

1. [Bosh sahifada](https://adminmrobo.github.io/deep_learning_class_lab/index.uz.html) kirish qismini o‘qing.
2. [1-hafta · Nega chuqur o‘rganish](https://adminmrobo.github.io/deep_learning_class_lab/w01_why_deep_learning.uz.html) ga kiring. Vaqtingiz kam bo‘lsa, eng yuqoridagi **qisqa yo‘l**ni kuzatishingiz mumkin.
3. Har hafta oxiridagi testga to‘g‘ri javob bersangiz, Haru-2 ga miya qismi o‘rnatiladi va Haruning vahima o‘lchagichi pasayadi.

## Bu kitobning shartnomasi — formula ↔ kod

Har bir bosqichda **formula ↔ kod moslik jadvali** bor. Formuladagi har bir belgi kodning qaysi qatoriga mos kelishini ko‘rsatadi va o‘sha kod noutbukda haqiqatan ishga tushirilgan natija bilan birga beriladi. Sahifadagi raqamlarning hammasi ishga tushirish natijasidir.

## 🗺 15 haftalik mundarija

Birinchi yarmi (1–7-hafta) **sezgi — qanday tanish**, ikkinchi yarmi (9–14-hafta) **idrok — tanilgan narsani eslab qolish, eslash va gapirish** haqida. Oldingi haftaning cheklovi keyingi haftaning savoliga aylanadi.

| Hafta | Sarlavha | Miya qismi | Holat |
|---|---|---|---|
| 1 | [Nega chuqur o‘rganish — qoidalar bilan topib bo‘lmaydi](w01_why_deep_learning.uz.html) | Birinchi neyron urug‘i | Ochiq |
| 2 | [Bitta to‘g‘ri chiziq yetmaydi — ko‘p qatlamli perseptron va teskari tarqalish](w02_mlp_backprop.uz.html) | Yashirin qatlam platasi | Ochiq |
| 3 | [Vositani qo‘lga olish — tenzor va freymvork](w03_tensor_framework.uz.html) | Tenzor ish stoli | Ochiq |
| 4 | [Pastga tushish yo‘lini tanlash — gradiyent tushish, o‘rganish tezligi, initsializatsiya](w04_gradient_descent.uz.html) | O‘rganish tezligi tugmasi | Ochiq |
| 5 | [Kamroq yodlab ko‘proq topish — optimizator va muntazamlashtirish](w05_optimizer_regularization.uz.html) | Shoxlarni kesuvchi qaychi | Ochiq |
| 6 | [Ko‘zdan kechiruvchi filtr — konvolyutsiya va pooling](w06_convolution.uz.html) | Ko‘p ko‘zli linza | Ochiq |
| 7 | [Birinchi CNN — LeNet-5](w07_lenet5.uz.html) | Raqam o‘qiydigan ko‘z chip | Ochiq |
| **8** | [**O‘rta boss — birinchi ish kuni imtihoni**](w08_midterm_boss.uz.html) (Sia varianti vs Moa varianti Haru) · [Javoblar va ball](answers.uz.html) | — | Ochiq |
| 9 | [Tajribani qarz olish — CNN avlodlari va transfer o‘rganish](w09_cnn_family_transfer.uz.html) | Tajriba albomi | Ochiq |
| 10 | [Qisqartirib eslab qolish va eslash — avtoenkoder va GAN](w10_autoencoder_gan.uz.html) | Tush proyektori | Ochiq |
| 11 | [Vaqt ichida eslab qolish va unutish — RNN·LSTM·GRU](w11_rnn_lstm_gru.uz.html) | Vaqt daftari va oʻchirgich | Ochiq |
| 12 | [Eshitib tushunib keyin gapirish — PyTorch, matn, kodlovchi-dekoder](w12_pytorch_text_seq2seq.uz.html) | Tarjima quloqchini | Ochiq |
| 13 | [Kerakli joyga e’tibor qaratish — transformer tuzilishi va yig‘ish](w13_transformer.uz.html) | E’tibor projektori | Ochiq |
| 14 | [Keyingi so‘zni oldindan kutib suhbat — GPTdan ChatGPTgacha](w14_gpt_chatgpt.uz.html) | Suhbat dvigateli | Ochiq |
| **15** | [**Yakuniy boss — Haru bir o‘zi ish kuni**](w15_final_boss.uz.html) (Sia varianti vs Moa varianti Haru, Haruning roziligi) · [Javoblar va ball](answers_final.uz.html) | — | Ochiq |

## 👥 Laboratoriya oila a’zolari

| Ism | Bu seriyada |
|---|---|
| Doktor | Virtual Haru yasashga hammadan ko‘p qiziqadi. Tushunchalarni tushuntiradi, hukmni raqam bilan beradi |
| Yordamchi (Haru) | O‘zini andoza qilgan virtual odamdan vahimaga tushadi. Shunga qaramay tajribalarni o‘zi ishga tushiradi va murakkab belgilarni so‘rab turadi |
| Meva pashshasi tadqiqotchisi | Jinnilik ① “Avval bitta neyron!” Asos va yangi ma’lumot bilan tekshiradi, har hafta keyingi hafta savolini beradi |
| Xisobchi bot | Jinnilik ② “Eng katta, bir zarbada!” Test haftalarining baholash boshlig‘i |
| Sia · Moa | Stajyorlar. Har biri o‘z Sia va Moa Harusini yig‘ib o‘rta va yakuniy imtihonda bellashadi |
| X1 · X2 · X3 | Siluet statistlar. Baliq saralash zavodi (X1), moliya va xavfsizlik (X2), xizmat va media (X3) mijozlari ish kuni topshiriqlarini beradi |

## 🧑‍🏫 Ma’ruzachiga

Veb sahifa mustaqil o‘qiladigan darslik bo‘lgani uchun dars vaqtini belgilamadik. [Ma’ruza slaydi ko‘rsatmasi](https://adminmrobo.github.io/deep_learning_class_lab/lecture_kit.uz.html) sahifasida hafta, ma’ruza vaqti (50–180 daqiqa), amaliyot ulushi, tinglovchilar va yaratiladigan shaklni tanlasangiz, shu vaqtga moslangan slayd tuzish ko‘rsatmasi (markdown) yaratiladi. Slaydlar soni, bosqichlar bo‘yicha vaqt jadvali, har bir slaydga kiradigan mazmun va ma’ruzachi izohlari, amaliyot jadvali bo‘ladi. Vaqt qisqa bo‘lsa ham formula ↔ kod slaydlari olib tashlanmaydi.

## 💻 Kodni ishga tushirish (Colab)

`notebooks/` papkasidagi noutbukni (masalan, `w01_perceptron.ipynb`) [Colab](https://colab.research.google.com/) ga yuklab, tepadan boshlab ishga tushiring. Ma’lumot GitHubdan to‘g‘ridan-to‘g‘ri o‘qiladi. Sahifadagi “Ishga tushirish natijasi” qutisidagi bilan bir xil raqamlar chiqishi kerak.

## 📊 Ma’lumotlar

| Fayllar | Mazmun |
|---|---|
| `data/fish_market_full.csv` | 7 turdagi 159 ta baliq — tur, og‘irlik (g), uzunlik uchta (sm), balandlik (sm), kenglik (sm). Manba: [ml_project_lab](https://github.com/adminmrobo/ml_project_lab) |
| `data/airline_passengers.csv` | 1949–1960 yillardagi oylik xalqaro reys yo‘lovchilari soni (ming kishi). 11-haftada ishlatiladi |

## 📁 Papkalar

```
index.html                  처음 화면 (프롤로그 · 식구 · 두뇌 조립 현황 · 15주 지도)
w01_why_deep_learning.html  1주
w02_mlp_backprop.html       2주
w03_tensor_framework.html   3주
w04_gradient_descent.html   4주
w05_optimizer_regularization.html   5주
w06_convolution.html   6주
w07_lenet5.html   7주
w08_midterm_boss.html   8주 중간 보스
answers.html   8주 교수용 정답·배점
w09_cnn_family_transfer.html   9주
w10_autoencoder_gan.html   10주
w11_rnn_lstm_gru.html   11주
w12_pytorch_text_seq2seq.html   12주
w13_transformer.html   13주
w14_gpt_chatgpt.html   14주
w15_final_boss.html    15주 기말
answers_final.html     기말 정답·배점(교수용)
lecture_kit.html            강의 슬라이드 지침서 만들기 (강의 시간 선택)
notebooks/                  주차별 실습 노트북 (실행 결과 포함)
data/                       공통 데이터
assets/avatar/              캐릭터 표정 그림
assets/img/                 공유 미리보기 등
src/                        빌드 코드 (build.py · page_*.py · code_w*.py · engine_w*.js · brain.js · style.css · items.py)
IMG_PROMPTS.md              그림 요청 지시문
```

Qayta yaratish: `cd src && python3 make_nb.py 01 && python3 build.py`

## 📄 Litsenziya · manba ko‘rsatish

Matn va kod [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/deed.ja) asosida. Personaj rasmlari (Doktor, Yordamchi Haru, Meva pashshasi tadqiqotchisi, Xisobchi bot, stajyorlar Sia va Moa, X1·X2·X3) mualliflik huquqi egasining ruxsatisiz qayta ishlatilishi mumkin emas.

Manba koʻrsatish namunasi: «HaruBot 2 · Miya qismi — 15 haftalik chuqur oʻrganish asosiy qoʻllanma», Ahn Sangsun ((Ltd.) M-Robo), https://adminmrobo.github.io/deep_learning_class_lab/index.uz.html , CC BY-NC 4.0

---

<a id="ru"></a>

# Хару-2 · мозг — базовый учебник по глубокому обучению, 15 недель

Исследователь-дрозофила и АбаБот сошли с ума. Они хотят создать мозг виртуального человека **Хару-2** по образцу ассистента Хару. Хару в панике, Доктор говорит «это тема для исследования» и блестит глазами. Стажёрки Сия и Моа в восторге, что у них появился старший коллега Хару, а силуэты X1, X2 и X3 растроганы новыми NPC с лицами.

Эта книга — интерактивный веб-учебник: за 15 недель шаг за шагом собираем этот мозг, от **одного нейрона до GPT**, и учим глубокое обучение с нуля. Ничего устанавливать не нужно: нажимаете кнопки в браузере, и рисунки и числа меняются вместе.

- **Открыть** https://adminmrobo.github.io/deep_learning_class_lab/index.ru.html
- **Предыдущая часть** [Хару-1 · официальный гид по свойствам ИИ-агентов](https://adminmrobo.github.io/agentic_ai_crash_guide/)
- **Автор** Ан Сансон (генеральный директор M-Robo) · [О себе](https://adminmrobo.github.io/who_am_i/who_am_i.html) · [www.ahnboat.xyz](https://www.ahnboat.xyz)
- **Лицензия** тексты и код CC BY-NC 4.0 (кроме изображений персонажей)

## Языки

Эту серию можно читать на корейском оригинале и на шести иностранных переводах.

- Как выбрать: в верхнем меню выберите поле 🌐 Язык или баннер 🌐 в правом нижнем углу. Выбранный язык запоминается в браузере.
- Автоматический переход: при первом заходе на корейскую страницу, если язык браузера поддерживается, вас перенаправит на перевод. Если вы открыли адрес перевода, он откроется как есть.
- Чтобы сразу открыть нужный язык, добавьте в конец адреса что-то вроде `?lang=en`.
- Файлы переводов называются `имя.код_языка.html`.

<!-- i18n:langtable -->
| Языки | Имя файла | Открыть |
|---|---|---|
| 한국어 | `index.html` | [Открыть](https://adminmrobo.github.io/deep_learning_class_lab/index.html) |
| English | `index.en.html` | [Открыть](https://adminmrobo.github.io/deep_learning_class_lab/index.en.html) |
| 中文 | `index.zh.html` | [Открыть](https://adminmrobo.github.io/deep_learning_class_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Открыть](https://adminmrobo.github.io/deep_learning_class_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Открыть](https://adminmrobo.github.io/deep_learning_class_lab/index.uz.html) |
| Русский | `index.ru.html` | [Открыть](https://adminmrobo.github.io/deep_learning_class_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Открыть](https://adminmrobo.github.io/deep_learning_class_lab/index.vi.html) |
<!-- /i18n:langtable -->

## 🚀 Быстрый старт

1. Начните с [главной страницы](https://adminmrobo.github.io/deep_learning_class_lab/index.ru.html) и прочитайте пролог.
2. Затем перейдите к [Неделя 1 · Зачем глубокое обучение](https://adminmrobo.github.io/deep_learning_class_lab/w01_why_deep_learning.ru.html). Если времени мало, достаточно пройти **короткий путь** в самом верху.
3. Каждая неделя заканчивается викториной. Правильный ответ ставит на Хару-2 деталь мозга, и паника Хару снижается.

## Правило этой книги — формула ↔ код

На каждом шаге есть **таблица соответствия формула ↔ код**. Она показывает, какой символ формулы соответствует какой строке кода, а код дан вместе с результатом, полученным в ноутбуке. Все числа на страницах — результаты запусков.

## 🗺 Оглавление на 15 недель

Первая половина (недели 1–7) — **ощущение: как мы что-то распознаём**; вторая (недели 9–14) — **познание: запоминаем, вспоминаем и говорим ли то, что распознали**. Ограничение предыдущей недели становится вопросом следующей.

| Неделя | Название | Деталь мозга | Статус |
|---|---|---|---|
| 1 | [Зачем глубокое обучение — правила не угадают](w01_why_deep_learning.ru.html) | Зерно первого нейрона | Открыто |
| 2 | [Одной прямой мало — многослойный перцептрон и обратное распространение](w02_mlp_backprop.ru.html) | Плата скрытого слоя | Открыто |
| 3 | [Берём инструмент в руки — тензоры и фреймворки](w03_tensor_framework.ru.html) | Тензорный верстак | Открыто |
| 4 | [Выбираем путь вниз — градиентный спуск, скорость обучения, инициализация](w04_gradient_descent.ru.html) | Регулятор скорости обучения | Открыто |
| 5 | [Запоминать меньше, угадывать лучше — оптимизаторы и регуляризация](w05_optimizer_regularization.ru.html) | Ножницы для обрезки ветвей | Открыто |
| 6 | [Фильтр, который скользит по изображению — свёртка и пулинг](w06_convolution.ru.html) | Фасеточная линза | Открыто |
| 7 | [Первая CNN — LeNet-5](w07_lenet5.ru.html) | Глаз для чтения цифр | Открыто |
| **8** | [**Промежуточный босс — экзамен первого рабочего дня**](w08_midterm_boss.ru.html) (Сия против Моа-Хару) · [Ответы и баллы](answers.ru.html) | — | Открыто |
| 9 | [Берём чужой опыт — семейство CNN и transfer learning](w09_cnn_family_transfer.ru.html) | Альбом опыта | Открыто |
| 10 | [Запоминать через сжатие и вспоминать — автоэнкодеры и GAN](w10_autoencoder_gan.ru.html) | Проектор снов | Открыто |
| 11 | [Помнить и забывать во времени — RNN, LSTM, GRU](w11_rnn_lstm_gru.ru.html) | Записная бумажка с ластиком | Открыто |
| 12 | [Выслушать, понять, потом говорить — PyTorch, текст, encoder-decoder](w12_pytorch_text_seq2seq.ru.html) | Переводческая гарнитура | Открыто |
| 13 | [Уделять внимание там, где нужно — структура трансформера и сборка](w13_transformer.ru.html) | Прожектор внимания | Открыто |
| 14 | [Говорить, предугадывая следующее слово — от GPT до ChatGPT](w14_gpt_chatgpt.ru.html) | Движок диалога | Открыто |
| **15** | [**Финальный босс — один день работы в одиночку**](w15_final_boss.ru.html) (Хару-Сия против Хару-Моа, согласие Хару) · [Ответы и баллы](answers_final.ru.html) | — | Открыто |

## 👥 Сотрудники лаборатории

| Имя | Роль в этой серии |
|---|---|
| Доктор | Больше всех увлечён созданием виртуального Хару. Объясняет понятия, а вердикты выносит по цифрам |
| Ассистент (Хару) | Запаниковала, увидев свою виртуальную копию. Тем не менее сама запускает опыты и помогает разобраться в сложных символах |
| Исследователь-дрозофила | Безумие ① «Сначала один нейрон!» Проверяет на базовой линии и на новых данных, каждую неделю задаёт вопрос на следующую |
| АбаБот | Безумие ② «Сразу самое большое, и всё вместе!» Судья по тестовым неделям |
| Сия · Моа | Стажёрки. Каждая собирает своего Хару — Сию и Моа — и они соревнуются на промежуточном и финальном экзаменах |
| X1 · X2 · X3 | Силуэты-статисты. X1 — сортировочная фабрика морепродуктов, X2 — финансы и безопасность, X3 — сервисы и медиа: заказчики задач на выход на работу |

## 🧑‍🏫 Для преподавателей

Веб-страницы — учебник для самостоятельного чтения, поэтому время занятий не задано. В [руководстве по слайдам](https://adminmrobo.github.io/deep_learning_class_lab/lecture_kit.ru.html) выберите номер недели, длительность занятия (50–180 минут), долю практики, аудиторию и формат — и получите руководство по созданию слайдов (Markdown) под это время. Там есть число слайдов, тайминг по блокам, содержание каждого слайда и заметки докладчика, план практики. Даже при коротком занятии слайды «формула ↔ код» не выпадут.

## 💻 Запуск кода (Colab)

Загрузите ноутбук из папки `notebooks/` (например, `w01_perceptron.ipynb`) в [Colab](https://colab.research.google.com/) и запускайте сверху вниз. Данные читаются прямо с GitHub. Должны получиться те же числа, что в окне «Результат запуска» на странице.

## 📊 Данные

| Файлы | Содержание |
|---|---|
| `data/fish_market_full.csv` | 159 рыб 7 видов — вид, вес (г) и три размера (см): длина, высота, ширина. Источник: [ml_project_lab](https://github.com/adminmrobo/ml_project_lab) |
| `data/airline_passengers.csv` | Помесячное число пассажиров международных рейсов, 1949–1960 (тыс. человек). Используется на 11-й неделе |

## 📁 Папки

```
index.html                  처음 화면 (프롤로그 · 식구 · 두뇌 조립 현황 · 15주 지도)
w01_why_deep_learning.html  1주
w02_mlp_backprop.html       2주
w03_tensor_framework.html   3주
w04_gradient_descent.html   4주
w05_optimizer_regularization.html   5주
w06_convolution.html   6주
w07_lenet5.html   7주
w08_midterm_boss.html   8주 중간 보스
answers.html   8주 교수용 정답·배점
w09_cnn_family_transfer.html   9주
w10_autoencoder_gan.html   10주
w11_rnn_lstm_gru.html   11주
w12_pytorch_text_seq2seq.html   12주
w13_transformer.html   13주
w14_gpt_chatgpt.html   14주
w15_final_boss.html    15주 기말
answers_final.html     기말 정답·배점(교수용)
lecture_kit.html            강의 슬라이드 지침서 만들기 (강의 시간 선택)
notebooks/                  주차별 실습 노트북 (실행 결과 포함)
data/                       공통 데이터
assets/avatar/              캐릭터 표정 그림
assets/img/                 공유 미리보기 등
src/                        빌드 코드 (build.py · page_*.py · code_w*.py · engine_w*.js · brain.js · style.css · items.py)
IMG_PROMPTS.md              그림 요청 지시문
```

Пересборка: `cd src && python3 make_nb.py 01 && python3 build.py`

## 📄 Лицензия · указание источника

Тексты и код — [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/deed.ja). Изображения персонажей (Доктор, ассистент Хару, Исследователь-дрозофила, АбаБот, стажёрки Сия и Моа, X1, X2, X3) нельзя использовать повторно без разрешения правообладателя.

Пример указания источника: «ХАРУ-бот 2 · Часть Мозг — 15-недельное базовое руководство по глубокому обучению», Ahn Sangsun ((ООО) M-Robo), https://adminmrobo.github.io/deep_learning_class_lab/index.ru.html , CC BY-NC 4.0

---

<a id="vi"></a>

# Haru-bot 2 · Bản bộ não — Sách giáo khoa học sâu 15 tuần

Nhà nghiên cứu Ruồi giấm và AbaBot đã phát điên. Họ định tạo **Haru-bot 2**, một nhân vật ảo mô phỏng trợ lý Haru, và xây bộ não cho nó. Haru hoảng loạn, còn Tiến sĩ thì mắt sáng lên: 'Đây là đề tài nghiên cứu!'. Thực tập sinh Sia và Moa vui mừng vì sẽ có thêm một đàn chị Haru, còn các bóng đen X1·X2·X3 thì xúc động trước NPC mới có khuôn mặt.

Cuốn sách này là giáo trình web tương tác để lắp ráp bộ não đó **từ một nơ-ron đến GPT** trong 15 tuần, học học sâu từ đầu. Không cần cài đặt gì, chỉ cần bấm nút trên trình duyệt là hình vẽ và con số cùng thay đổi.

- **Xem** https://adminmrobo.github.io/deep_learning_class_lab/index.vi.html
- **Phần trước** [Haru-bot 1 · Hướng dẫn thuộc tính chính thức của tác nhân AI](https://adminmrobo.github.io/agentic_ai_crash_guide/)
- **Tác giả** Ahn Sangsun (Giám đốc (Cty) M-Robo) · [Giới thiệu](https://adminmrobo.github.io/who_am_i/who_am_i.html) · [www.ahnboat.xyz](https://www.ahnboat.xyz)
- **Giấy phép** Văn bản và mã theo CC BY-NC 4.0 (trừ tranh nhân vật)

## Ngôn ngữ

Bộ sách này có thể xem bằng bản gốc tiếng Hàn và 6 bản ngoại ngữ.

- Cách chọn: chọn trong hộp 🌐 Ngôn ngữ ở menu trên cùng hoặc băng 🌐 góc dưới bên phải. Ngôn ngữ đã chọn được trình duyệt ghi nhớ.
- Tự chuyển: lần đầu vào trang tiếng Hàn, nếu ngôn ngữ trình duyệt được hỗ trợ thì chuyển sang bản ngôn ngữ đó. Nếu vào bằng địa chỉ bản dịch thì mở đúng bản đó.
- Thêm `?lang=en` vào cuối địa chỉ để mở ngay bằng ngôn ngữ đó.
- Tệp bản ngôn ngữ có dạng `tên.mã_ngôn_ngữ.html`.

<!-- i18n:langtable -->
| Ngôn ngữ | Tên tệp | Xem ngay |
|---|---|---|
| 한국어 | `index.html` | [Xem ngay](https://adminmrobo.github.io/deep_learning_class_lab/index.html) |
| English | `index.en.html` | [Xem ngay](https://adminmrobo.github.io/deep_learning_class_lab/index.en.html) |
| 中文 | `index.zh.html` | [Xem ngay](https://adminmrobo.github.io/deep_learning_class_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Xem ngay](https://adminmrobo.github.io/deep_learning_class_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Xem ngay](https://adminmrobo.github.io/deep_learning_class_lab/index.uz.html) |
| Русский | `index.ru.html` | [Xem ngay](https://adminmrobo.github.io/deep_learning_class_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Xem ngay](https://adminmrobo.github.io/deep_learning_class_lab/index.vi.html) |
<!-- /i18n:langtable -->

## 🚀 Bắt đầu ngay

1. Đọc phần mở đầu ở [trang đầu](https://adminmrobo.github.io/deep_learning_class_lab/index.vi.html).
2. Vào [Tuần 1 · Vì sao là học sâu](https://adminmrobo.github.io/deep_learning_class_lab/w01_why_deep_learning.vi.html). Nếu bận thì chỉ cần đi theo **đường tắt** ở đầu trang.
3. Mỗi tuần, trả lời đúng quiz cuối bài sẽ lắp một linh kiện não vào Haru-bot 2, và thanh hoảng loạn của Haru giảm xuống.

## Cam kết của cuốn sách — công thức ↔ mã

Mỗi bước đều có **bảng đối chiếu công thức ↔ mã**. Nó chỉ ra từng ký hiệu trong công thức tương ứng với dòng mã thứ mấy, và kèm theo mã đó cùng kết quả đã chạy thực tế trên notebook. Mọi con số trên trang đều là kết quả chạy.

## 🗺 Mục lục 15 tuần

Nửa đầu (tuần 1~7) là **cảm giác — nhận ra bằng cách nào**, nửa sau (tuần 9~14) là **nhận thức — ghi nhớ, nhớ lại và nói bằng cái đã nhận ra**. Giới hạn của tuần trước trở thành câu hỏi của tuần sau.

| Tuần | Tiêu đề | Linh kiện não | Trạng thái |
|---|---|---|---|
| 1 | [Vì sao là học sâu — quy tắc không đoán nổi](w01_why_deep_learning.vi.html) | Hạt giống neuron đầu tiên | Mở |
| 2 | [Một đường thẳng là chưa đủ — perceptron nhiều lớp và lan truyền ngược](w02_mlp_backprop.vi.html) | Bảng mạch lớp ẩn | Mở |
| 3 | [Cầm công cụ trong tay — tensor và framework](w03_tensor_framework.vi.html) | Bàn tensor | Mở |
| 4 | [Chọn đường đi xuống — hạ gradient·tốc độ học·khởi tạo](w04_gradient_descent.vi.html) | Núm tốc độ học | Mở |
| 5 | [Nhớ ít hơn mà đoán đúng hơn — bộ tối ưu và điều chuẩn](w05_optimizer_regularization.vi.html) | Kéo tỉa nhánh | Mở |
| 6 | [Bộ lọc quét qua — tích chập và gộp](w06_convolution.vi.html) | Thấu kính mắt kép | Mở |
| 7 | [CNN đầu tiên — LeNet-5](w07_lenet5.vi.html) | Con chip mắt đọc số | Mở |
| **8** | [**Boss giữa kỳ — kỳ thi ngày đầu đi làm**](w08_midterm_boss.vi.html) (Sia-bản vs Moa-bản Haru) · [Đáp án·thang điểm](answers.vi.html) | — | Mở |
| 9 | [Mượn kinh nghiệm — dòng họ CNN và học chuyển giao](w09_cnn_family_transfer.vi.html) | Album kinh nghiệm | Mở |
| 10 | [Tóm tắt để ghi nhớ và nhớ lại — autoencoder và GAN](w10_autoencoder_gan.vi.html) | Máy chiếu giấc mơ | Mở |
| 11 | [Nhớ và quên theo thời gian — RNN·LSTM·GRU](w11_rnn_lstm_gru.vi.html) | Sổ ghi nhớ thời gian và tẩy | Mở |
| 12 | [Nghe, hiểu rồi nói — PyTorch·văn bản·encoder-decoder](w12_pytorch_text_seq2seq.vi.html) | Tai nghe phiên dịch | Mở |
| 13 | [Chú ý đúng chỗ cần — cấu trúc và lắp ráp Transformer](w13_transformer.vi.html) | Đèn sân khấu chú ý | Mở |
| 14 | [Trò chuyện đoán trước lời tiếp theo — từ GPT đến ChatGPT](w14_gpt_chatgpt.vi.html) | Động cơ hội thoại | Mở |
| **15** | [**Boss cuối — làm việc một ngày một mình**](w15_final_boss.vi.html) (Sia-bản vs Moa-bản Haru, sự đồng ý của Haru) · [Đáp án·thang điểm](answers_final.vi.html) | — | Mở |

## 👥 Các thành viên phòng nghiên cứu

| Tên | Trong bộ này |
|---|---|
| Tiến sĩ | Quan tâm nhất đến việc tạo ra Haru ảo. Giải thích khái niệm, phán quyết bằng số |
| Trợ lý (Haru) | Hoảng loạn vì bị mô phỏng thành người ảo. Nhưng vẫn tự chạy thí nghiệm và hỏi thay những ký hiệu khó |
| Nhà nghiên cứu Ruồi giấm | Phát điên ① "Từ một nơ-ron!" Kiểm chứng bằng đường cơ sở và dữ liệu chưa thấy, mỗi tuần đặt câu hỏi cho tuần sau |
| AbaBot | Phát điên ② "To nhất, một lần!" Trưởng ban chấm điểm các tuần thi |
| Sia · Moa | Thực tập sinh. Mỗi người lắp Haru bản Sia và bản Moa, thi đấu giữa kỳ và cuối kỳ |
| X1 · X2 · X3 | Bóng đen phụ. Người ủy thác nhiệm vụ đi làm: nhà máy phân loại hải sản (X1), tài chính·bảo mật (X2), dịch vụ·truyền thông (X3) |

## 🧑‍🏫 Gửi giảng viên

Trang web là giáo trình để đọc một mình nên không định sẵn giờ học. Ở [hướng dẫn bộ slide bài giảng](https://adminmrobo.github.io/deep_learning_class_lab/lecture_kit.vi.html), bạn chọn tuần, thời lượng (50~180 phút), tỉ lệ thực hành, đối tượng và định dạng muốn làm, rồi nhận được hướng dẫn làm slide (markdown) đúng với thời gian đó. Gồm số slide, lịch thời gian theo từng phần, nội dung từng slide và ghi chú người thuyết trình, cùng bảng tiến trình thực hành. Dù thời gian ngắn cũng không bỏ slide công thức ↔ mã.

## 💻 Chạy mã (Colab)

Tải notebook trong thư mục `notebooks/` (ví dụ `w01_perceptron.ipynb`) lên [Colab](https://colab.research.google.com/) và chạy từ trên xuống. Dữ liệu được đọc trực tiếp từ GitHub. Kết quả phải ra các số giống hộp 'Kết quả chạy' của trang.

## 📊 Dữ liệu

| Tệp | Nội dung |
|---|---|
| `data/fish_market_full.csv` | 159 con cá 7 loài — loài, khối lượng (g), ba kích thước dài (cm), cao (cm), rộng (cm). Nguồn: [ml_project_lab](https://github.com/adminmrobo/ml_project_lab) |
| `data/airline_passengers.csv` | Số hành khách quốc tế theo tháng 1949~1960 (nghìn người). Dùng ở tuần 11 |

## 📁 Thư mục

```
index.html                  처음 화면 (프롤로그 · 식구 · 두뇌 조립 현황 · 15주 지도)
w01_why_deep_learning.html  1주
w02_mlp_backprop.html       2주
w03_tensor_framework.html   3주
w04_gradient_descent.html   4주
w05_optimizer_regularization.html   5주
w06_convolution.html   6주
w07_lenet5.html   7주
w08_midterm_boss.html   8주 중간 보스
answers.html   8주 교수용 정답·배점
w09_cnn_family_transfer.html   9주
w10_autoencoder_gan.html   10주
w11_rnn_lstm_gru.html   11주
w12_pytorch_text_seq2seq.html   12주
w13_transformer.html   13주
w14_gpt_chatgpt.html   14주
w15_final_boss.html    15주 기말
answers_final.html     기말 정답·배점(교수용)
lecture_kit.html            강의 슬라이드 지침서 만들기 (강의 시간 선택)
notebooks/                  주차별 실습 노트북 (실행 결과 포함)
data/                       공통 데이터
assets/avatar/              캐릭터 표정 그림
assets/img/                 공유 미리보기 등
src/                        빌드 코드 (build.py · page_*.py · code_w*.py · engine_w*.js · brain.js · style.css · items.py)
IMG_PROMPTS.md              그림 요청 지시문
```

Tạo lại: `cd src && python3 make_nb.py 01 && python3 build.py`

## 📄 Giấy phép · ghi nguồn

Văn bản và mã theo [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/deed.ja). Tranh nhân vật (Tiến sĩ, trợ lý Haru, Nhà nghiên cứu Ruồi giấm, AbaBot, thực tập sinh Sia·Moa, X1·X2·X3) không được tái sử dụng khi chưa có sự cho phép của tác giả.

Ví dụ ghi nguồn: 「Haru bot 2 · Phần bộ não — Giáo trình học sâu tuần 15」, Ahn Sangsun (M-Robo), https://adminmrobo.github.io/deep_learning_class_lab/index.vi.html , CC BY-NC 4.0

---

<a id="uz"></a>

**[한국어](#ko) · [English](#en) · [中文](#zh) · [日本語](#ja) · [Oʻzbekcha](#uz) · [Русский](#ru) · [Tiếng Việt](#vi)**

---

<a id="ko"></a>

# Haru-2 · miya qismi — 15 haftalik chuqur o‘rganish asosiy darsligi

Meva pashshasi tadqiqotchisi va Xisobchi bot jinnilik qilishdi. Yordamchi Haruni andoza qilgan virtual odam **Haru-2** miyasini yasamoqchi bo‘lishdi. Haru vahimaga tushdi, Doktor “bu tadqiqot mavzusi” deb ko‘zlari yonib ketdi. Stajyorlar Sia va Moa Haru opasi yana bitta bo‘lishidan xursand bo‘lishdi, siluet X1, X2, X3 esa yuzli yangi NPC’lardan hayratga tushdi.

Bu kitob o‘sha miyani **bitta neyrondan GPT gacha** 15 hafta davomida yig‘ib, chuqur o‘rganishni noldan o‘rgatadigan interaktiv veb darslikdir. Hech narsa o‘rnatmasdan, brauzerda tugmani bossangiz rasm va raqamlar birga o‘zgaradi.

- **Ko‘rish** https://adminmrobo.github.io/deep_learning_class_lab/index.uz.html
- **Oldingi qism** [Haru-1 · AI agentining rasmiy xususiyatlar qo‘llanmasi](https://adminmrobo.github.io/agentic_ai_crash_guide/)
- **Muallif** Ahn Sangsun ((M-Robo MCHJ rahbari) · [Tanishuv](https://adminmrobo.github.io/who_am_i/who_am_i.html) · [www.ahnboat.xyz](https://www.ahnboat.xyz)
- **Litsenziya** Matn va kod CC BY-NC 4.0 (personaj rasmlari bundan mustasno)

## Til

Bu seriya koreys tilidagi asl nusxasi va 6 ta chet tili tarjimasi bilan o‘qiladi.

- Tanlash: sahifaning eng yuqori menyusidagi 🌐 til tanlash qutisi yoki pastki o‘ng burchakdagi 🌐 bannerdan tanlang. Tanlangan til brauzerda eslab qolinadi.
- Avtomatik o‘tish: koreyscha sahifaga birinchi marta kirganda, brauzer tili qo‘llab-quvvatlanadigan bo‘lsa, o‘sha tildagi nusxaga o‘tkaziladi. Tarjima manzili orqali kirilsa, shu sahifa ochiladi.
- Manzil oxiriga `?lang=en` kabi qo‘shsangiz, o‘sha tilda to‘g‘ridan-to‘g‘ri ochiladi.
- Tilli fayllar `nom.tilkodi.html` ko‘rinishida.

<!-- i18n:langtable -->
| Til | Fayl nomi | To‘g‘ridan-to‘g‘ri ochish |
|---|---|---|
| 한국어 | `index.html` | [Ochish](https://adminmrobo.github.io/deep_learning_class_lab/index.html) |
| English | `index.en.html` | [Ochish](https://adminmrobo.github.io/deep_learning_class_lab/index.en.html) |
| 中文 | `index.zh.html` | [Ochish](https://adminmrobo.github.io/deep_learning_class_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Ochish](https://adminmrobo.github.io/deep_learning_class_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Ochish](https://adminmrobo.github.io/deep_learning_class_lab/index.uz.html) |
| Русский | `index.ru.html` | [Ochish](https://adminmrobo.github.io/deep_learning_class_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Ochish](https://adminmrobo.github.io/deep_learning_class_lab/index.vi.html) |
<!-- /i18n:langtable -->

## 🚀 Darhol boshlash

1. [Bosh sahifada](https://adminmrobo.github.io/deep_learning_class_lab/index.uz.html) kirish qismini o‘qing.
2. [1-hafta · Nega chuqur o‘rganish](https://adminmrobo.github.io/deep_learning_class_lab/w01_why_deep_learning.uz.html) ga kiring. Vaqtingiz kam bo‘lsa, eng yuqoridagi **qisqa yo‘l**ni kuzatishingiz mumkin.
3. Har hafta oxiridagi testga to‘g‘ri javob bersangiz, Haru-2 ga miya qismi o‘rnatiladi va Haruning vahima o‘lchagichi pasayadi.

## Bu kitobning shartnomasi — formula ↔ kod

Har bir bosqichda **formula ↔ kod moslik jadvali** bor. Formuladagi har bir belgi kodning qaysi qatoriga mos kelishini ko‘rsatadi va o‘sha kod noutbukda haqiqatan ishga tushirilgan natija bilan birga beriladi. Sahifadagi raqamlarning hammasi ishga tushirish natijasidir.

## 🗺 15 haftalik mundarija

Birinchi yarmi (1–7-hafta) **sezgi — qanday tanish**, ikkinchi yarmi (9–14-hafta) **idrok — tanilgan narsani eslab qolish, eslash va gapirish** haqida. Oldingi haftaning cheklovi keyingi haftaning savoliga aylanadi.

| Hafta | Sarlavha | Miya qismi | Holat |
|---|---|---|---|
| 1 | [Nega chuqur o‘rganish — qoidalar bilan topib bo‘lmaydi](w01_why_deep_learning.uz.html) | Birinchi neyron urug‘i | Ochiq |
| 2 | [Bitta to‘g‘ri chiziq yetmaydi — ko‘p qatlamli perseptron va teskari tarqalish](w02_mlp_backprop.uz.html) | Yashirin qatlam platasi | Ochiq |
| 3 | [Vositani qo‘lga olish — tenzor va freymvork](w03_tensor_framework.uz.html) | Tenzor ish stoli | Ochiq |
| 4 | [Pastga tushish yo‘lini tanlash — gradiyent tushish, o‘rganish tezligi, initsializatsiya](w04_gradient_descent.uz.html) | O‘rganish tezligi tugmasi | Ochiq |
| 5 | [Kamroq yodlab ko‘proq topish — optimizator va muntazamlashtirish](w05_optimizer_regularization.uz.html) | Shoxlarni kesuvchi qaychi | Ochiq |
| 6 | [Ko‘zdan kechiruvchi filtr — konvolyutsiya va pooling](w06_convolution.uz.html) | Ko‘p ko‘zli linza | Ochiq |
| 7 | [Birinchi CNN — LeNet-5](w07_lenet5.uz.html) | Raqam o‘qiydigan ko‘z chip | Ochiq |
| **8** | [**O‘rta boss — birinchi ish kuni imtihoni**](w08_midterm_boss.uz.html) (Sia varianti vs Moa varianti Haru) · [Javoblar va ball](answers.uz.html) | — | Ochiq |
| 9 | [Tajribani qarz olish — CNN avlodlari va transfer o‘rganish](w09_cnn_family_transfer.uz.html) | Tajriba albomi | Ochiq |
| 10 | [Qisqartirib eslab qolish va eslash — avtoenkoder va GAN](w10_autoencoder_gan.uz.html) | Tush proyektori | Ochiq |
| 11 | [Vaqt ichida eslab qolish va unutish — RNN·LSTM·GRU](w11_rnn_lstm_gru.uz.html) | Vaqt daftari va oʻchirgich | Ochiq |
| 12 | [Eshitib tushunib keyin gapirish — PyTorch, matn, kodlovchi-dekoder](w12_pytorch_text_seq2seq.uz.html) | Tarjima quloqchini | Ochiq |
| 13 | [Kerakli joyga e’tibor qaratish — transformer tuzilishi va yig‘ish](w13_transformer.uz.html) | E’tibor projektori | Ochiq |
| 14 | [Keyingi so‘zni oldindan kutib suhbat — GPTdan ChatGPTgacha](w14_gpt_chatgpt.uz.html) | Suhbat dvigateli | Ochiq |
| **15** | [**Yakuniy boss — Haru bir o‘zi ish kuni**](w15_final_boss.uz.html) (Sia varianti vs Moa varianti Haru, Haruning roziligi) · [Javoblar va ball](answers_final.uz.html) | — | Ochiq |

## 👥 Laboratoriya oila a’zolari

| Ism | Bu seriyada |
|---|---|
| Doktor | Virtual Haru yasashga hammadan ko‘p qiziqadi. Tushunchalarni tushuntiradi, hukmni raqam bilan beradi |
| Yordamchi (Haru) | O‘zini andoza qilgan virtual odamdan vahimaga tushadi. Shunga qaramay tajribalarni o‘zi ishga tushiradi va murakkab belgilarni so‘rab turadi |
| Meva pashshasi tadqiqotchisi | Jinnilik ① “Avval bitta neyron!” Asos va yangi ma’lumot bilan tekshiradi, har hafta keyingi hafta savolini beradi |
| Xisobchi bot | Jinnilik ② “Eng katta, bir zarbada!” Test haftalarining baholash boshlig‘i |
| Sia · Moa | Stajyorlar. Har biri o‘z Sia va Moa Harusini yig‘ib o‘rta va yakuniy imtihonda bellashadi |
| X1 · X2 · X3 | Siluet statistlar. Baliq saralash zavodi (X1), moliya va xavfsizlik (X2), xizmat va media (X3) mijozlari ish kuni topshiriqlarini beradi |

## 🧑‍🏫 Ma’ruzachiga

Veb sahifa mustaqil o‘qiladigan darslik bo‘lgani uchun dars vaqtini belgilamadik. [Ma’ruza slaydi ko‘rsatmasi](https://adminmrobo.github.io/deep_learning_class_lab/lecture_kit.uz.html) sahifasida hafta, ma’ruza vaqti (50–180 daqiqa), amaliyot ulushi, tinglovchilar va yaratiladigan shaklni tanlasangiz, shu vaqtga moslangan slayd tuzish ko‘rsatmasi (markdown) yaratiladi. Slaydlar soni, bosqichlar bo‘yicha vaqt jadvali, har bir slaydga kiradigan mazmun va ma’ruzachi izohlari, amaliyot jadvali bo‘ladi. Vaqt qisqa bo‘lsa ham formula ↔ kod slaydlari olib tashlanmaydi.

## 💻 Kodni ishga tushirish (Colab)

`notebooks/` papkasidagi noutbukni (masalan, `w01_perceptron.ipynb`) [Colab](https://colab.research.google.com/) ga yuklab, tepadan boshlab ishga tushiring. Ma’lumot GitHubdan to‘g‘ridan-to‘g‘ri o‘qiladi. Sahifadagi “Ishga tushirish natijasi” qutisidagi bilan bir xil raqamlar chiqishi kerak.

## 📊 Ma’lumotlar

| Fayllar | Mazmun |
|---|---|
| `data/fish_market_full.csv` | 7 turdagi 159 ta baliq — tur, og‘irlik (g), uzunlik uchta (sm), balandlik (sm), kenglik (sm). Manba: [ml_project_lab](https://github.com/adminmrobo/ml_project_lab) |
| `data/airline_passengers.csv` | 1949–1960 yillardagi oylik xalqaro reys yo‘lovchilari soni (ming kishi). 11-haftada ishlatiladi |

## 📁 Papkalar

```
index.html                  처음 화면 (프롤로그 · 식구 · 두뇌 조립 현황 · 15주 지도)
w01_why_deep_learning.html  1주
w02_mlp_backprop.html       2주
w03_tensor_framework.html   3주
w04_gradient_descent.html   4주
w05_optimizer_regularization.html   5주
w06_convolution.html   6주
w07_lenet5.html   7주
w08_midterm_boss.html   8주 중간 보스
answers.html   8주 교수용 정답·배점
w09_cnn_family_transfer.html   9주
w10_autoencoder_gan.html   10주
w11_rnn_lstm_gru.html   11주
w12_pytorch_text_seq2seq.html   12주
w13_transformer.html   13주
w14_gpt_chatgpt.html   14주
w15_final_boss.html    15주 기말
answers_final.html     기말 정답·배점(교수용)
lecture_kit.html            강의 슬라이드 지침서 만들기 (강의 시간 선택)
notebooks/                  주차별 실습 노트북 (실행 결과 포함)
data/                       공통 데이터
assets/avatar/              캐릭터 표정 그림
assets/img/                 공유 미리보기 등
src/                        빌드 코드 (build.py · page_*.py · code_w*.py · engine_w*.js · brain.js · style.css · items.py)
IMG_PROMPTS.md              그림 요청 지시문
```

Qayta yaratish: `cd src && python3 make_nb.py 01 && python3 build.py`

## 📄 Litsenziya · manba ko‘rsatish

Matn va kod [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/deed.en) asosida. Personaj rasmlari (Doktor, Yordamchi Haru, Meva pashshasi tadqiqotchisi, Xisobchi bot, stajyorlar Sia va Moa, X1·X2·X3) mualliflik huquqi egasining ruxsatisiz qayta ishlatilishi mumkin emas.

Manba koʻrsatish namunasi: «HaruBot 2 · Miya qismi — 15 haftalik chuqur oʻrganish asosiy qoʻllanma», Ahn Sangsun ((Ltd.) M-Robo), https://adminmrobo.github.io/deep_learning_class_lab/index.uz.html , CC BY-NC 4.0

---

<a id="en"></a>

# Haru 2 · Brain Edition — Week 15 deep learning primer

Fruit Fly Researcher and AbaBot went wild. They say they will build the brain of **Haru 2**, a virtual human modeled on the assistant Haru. Haru panicked, and the Doctor sparkled, saying "this is a research topic." Intern Sia and Moa were excited that a senior Haru would be added, and the silhouettes X1, X2, and X3 were moved by the new NPC with a face.

This book is an interactive web textbook where you assemble that brain over 15 weeks, from **a single neuron to GPT**, and learn deep learning from scratch. Nothing to install: press buttons in the browser and the diagrams and numbers change together.

- **Visit** https://adminmrobo.github.io/deep_learning_class_lab/index.en.html
- **Previous volume** [Haru 1 · AI Agent Official Attribute Guide](https://adminmrobo.github.io/agentic_ai_crash_guide/)
- **Author** Ahn Sangsun (CEO, M-Robo Inc.) · [About](https://adminmrobo.github.io/who_am_i/who_am_i.html) · [www.ahnboat.xyz](https://www.ahnboat.xyz)
- **License** Text and code CC BY-NC 4.0 (character illustrations excluded)

## Language

This series is available in the Korean original and six foreign-language editions.

- How to choose: pick from the 🌐 language selector box in the top menu bar or the 🌐 banner at the bottom right. The chosen language is remembered by the browser.
- Automatic switching: when you first enter a Korean page, if your browser language is a supported one, you are moved to that language's edition. Opening a translated address opens it as is.
- Appending `?lang=en` to the address opens it directly in that language.
- Language edition files take the form `name.languagecode.html`.

<!-- i18n:langtable -->
| Language | File name | Go directly |
|---|---|---|
| 한국어 | `index.html` | [Go directly](https://adminmrobo.github.io/deep_learning_class_lab/index.html) |
| English | `index.en.html` | [Go directly](https://adminmrobo.github.io/deep_learning_class_lab/index.en.html) |
| 中文 | `index.zh.html` | [Go directly](https://adminmrobo.github.io/deep_learning_class_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Go directly](https://adminmrobo.github.io/deep_learning_class_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Go directly](https://adminmrobo.github.io/deep_learning_class_lab/index.uz.html) |
| Русский | `index.ru.html` | [Go directly](https://adminmrobo.github.io/deep_learning_class_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Go directly](https://adminmrobo.github.io/deep_learning_class_lab/index.vi.html) |
<!-- /i18n:langtable -->

## 🚀 Get started

1. Read the prologue on the [home screen](https://adminmrobo.github.io/deep_learning_class_lab/index.en.html).
2. Go into [Week 1 · Why deep learning](https://adminmrobo.github.io/deep_learning_class_lab/w01_why_deep_learning.en.html). If you're busy, just follow the **quick path** at the top.
3. Each week, solving the quiz at the end attaches a brain part to Haru 2 and lowers Haru's panic gauge.

## This book's promise — equation ↔ code

Every step has an **equation ↔ code correspondence table**. It pairs each symbol in the formula with the line number in the code, and the code is shown alongside the results actually run on the laptop. Every number on the page is an execution result.

## 🗺 15-week table of contents

The first half (Weeks 1–7) is **sensation — how we recognize**, and the second half (Weeks 9–14) is **cognition — whether we remember, recall, and speak with what we recognized**. A limit of the previous week becomes the question of the next.

| Week | Title | Brain part | Status |
|---|---|---|---|
| 1 | [Why deep learning — rules can't get it right](w01_why_deep_learning.en.html) | First neuron seed | Open |
| 2 | [One line isn't enough — multilayer perceptron and backpropagation](w02_mlp_backprop.en.html) | Hidden-layer circuit board | Open |
| 3 | [Get the tools in hand — tensors and frameworks](w03_tensor_framework.en.html) | Tensor workbench | Open |
| 4 | [Choose the way down — gradient descent, learning rate, initialization](w04_gradient_descent.en.html) | Learning-rate dial | Open |
| 5 | [Memorize less, hit more — optimizers and regularization](w05_optimizer_regularization.en.html) | Pruning shears | Open |
| 6 | [Scanning filters — convolution and pooling](w06_convolution.en.html) | Compound eye lens | Open |
| 7 | [First CNN — LeNet-5](w07_lenet5.en.html) | digit-reading eye chip | Open |
| **8** | [**Midterm boss — first day of work exam**](w08_midterm_boss.en.html) (Sia's version vs Moa's version Haru) · [Answers and scoring](answers.en.html) | — | Open |
| 9 | [Borrowing experience — CNN lineage and transfer learning](w09_cnn_family_transfer.en.html) | Experience album | Open |
| 10 | [Remember and recall by summarizing — autoencoders and GANs](w10_autoencoder_gan.en.html) | Dream projector | Open |
| 11 | [Remember and forget over time — RNN, LSTM, GRU](w11_rnn_lstm_gru.en.html) | Time notepad and eraser | Open |
| 12 | [Listen, understand, then speak — PyTorch, text, encoder-decoder](w12_pytorch_text_seq2seq.en.html) | Interpreter headset | Open |
| 13 | [Pay attention where needed — transformer structure and assembly](w13_transformer.en.html) | Attention spotlight | Open |
| 14 | [Converse by anticipating the next word — from GPT to ChatGPT](w14_gpt_chatgpt.en.html) | Conversation engine | Open |
| **15** | [**Final boss — working a day alone**](w15_final_boss.en.html) (Sia's version vs Moa's version Haru, Haru's consent) · [Answers and scoring](answers_final.en.html) | — | Open |

## 👥 Lab members

| Name | In this series |
|---|---|
| Doctor | Most interested in making a virtual Haru. Explains concepts and judges with numbers |
| Assistant (Haru) | Panics at being modeled as a virtual human. Still runs experiments herself and asks about hard symbols on everyone's behalf |
| Fruit Fly Researcher | Wild ① "Start from a single neuron!" Checks with baselines and unseen data, asks next week's question each week |
| AbaBot | Wild ② "Biggest, all at once!" Chief of the evaluation panel in exam weeks |
| Sia · Moa | Interns. Each assembles a Haru of Sia's version or Moa's version and they compete in the midterm and final |
| X1 · X2 · X3 | Silhouette extras. Clients for the first-day-of-work missions at a fish auction selection plant (X1), finance and security (X2), and service and media (X3) |

## 🧑‍🏫 To instructors

The web pages are textbooks for solo reading, so no class time is set. Choose the week, lesson length (50–180 minutes), practice ratio, audience, and output format on the [lecture slide guide](https://adminmrobo.github.io/deep_learning_class_lab/lecture_kit.en.html), and it will produce a slide-making guide (Markdown) fitted to that time. It includes the number of slides, a timetable by section, content and presenter notes for each slide, and a practice progression chart; even when time is short, equation ↔ code slides are not dropped.

## 💻 Running code (Colab)

Upload the notebooks in the `notebooks/` folder (e.g., `w01_perceptron.ipynb`) to [Colab](https://colab.research.google.com/) and run them from the top. Data is read directly from GitHub. The same numbers as the 'execution result' box on the page should appear.

## 📊 Data

| Files | Content |
|---|---|
| `data/fish_market_full.csv` | 159 fish of 7 species — species, weight (g), three lengths (cm), height (cm), width (cm). Source: [ml_project_lab](https://github.com/adminmrobo/ml_project_lab) |
| `data/airline_passengers.csv` | Monthly international airline passenger counts from 1949–1960 (thousands). Used in Week 11 |

## 📁 Folders

```
index.html                  처음 화면 (프롤로그 · 식구 · 두뇌 조립 현황 · 15주 지도)
w01_why_deep_learning.html  1주
w02_mlp_backprop.html       2주
w03_tensor_framework.html   3주
w04_gradient_descent.html   4주
w05_optimizer_regularization.html   5주
w06_convolution.html   6주
w07_lenet5.html   7주
w08_midterm_boss.html   8주 중간 보스
answers.html   8주 교수용 정답·배점
w09_cnn_family_transfer.html   9주
w10_autoencoder_gan.html   10주
w11_rnn_lstm_gru.html   11주
w12_pytorch_text_seq2seq.html   12주
w13_transformer.html   13주
w14_gpt_chatgpt.html   14주
w15_final_boss.html    15주 기말
answers_final.html     기말 정답·배점(교수용)
lecture_kit.html            강의 슬라이드 지침서 만들기 (강의 시간 선택)
notebooks/                  주차별 실습 노트북 (실행 결과 포함)
data/                       공통 데이터
assets/avatar/              캐릭터 표정 그림
assets/img/                 공유 미리보기 등
src/                        빌드 코드 (build.py · page_*.py · code_w*.py · engine_w*.js · brain.js · style.css · items.py)
IMG_PROMPTS.md              그림 요청 지시문
```

To rebuild: `cd src && python3 make_nb.py 01 && python3 build.py`

## 📄 License · attribution

Text and code are [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/deed.en). The character illustrations (Doctor, Assistant Haru, Fruit Fly Researcher, AbaBot, Interns Sia and Moa, X1·X2·X3) may not be reused without permission from the copyright holder.

Attribution example: 「Haru Bot 2 · Brain Edition — 15-Week Deep Learning Basics」, Ahn Sangsun ((Ltd.) M-Robo), https://adminmrobo.github.io/deep_learning_class_lab/index.en.html , CC BY-NC 4.0

---

<a id="zh"></a>

# 哈鲁Bot 2 · 大脑篇 — 15周深度学习基础教材

果蝇研究员和算盘宝发狂了。他们说要为模仿助手 Haru 的 **Haru2** 造一个大脑。Haru 陷入恐慌，博士则两眼放光地说“这是研究课题”。实习生西娅、茉雅为多了一位 Haru 前辈而兴奋，剪影 X1、X2、X3 则为有脸的新 NPC 感动。

本书带你用 15 周时间，从**一个神经元到 GPT**，一步步组装这个大脑，从零学习深度学习的交互式网页教材。无需安装，在浏览器里点按钮，图形和数字会一起变化。

- **访问** https://adminmrobo.github.io/deep_learning_class_lab/index.zh.html
- **前篇** [Haru1 · AI 代理官方属性指南](https://adminmrobo.github.io/agentic_ai_crash_guide/)
- **作者** Ahn Sangsun（(株)M-Robo CEO） · [简介](https://adminmrobo.github.io/who_am_i/who_am_i.html) · [www.ahnboat.xyz](https://www.ahnboat.xyz)
- **许可** 文字与代码 CC BY-NC 4.0（不含角色插画）

## 语言

本系列提供韩文原版和6个外文译本。

- 选择方法：在页面最上方菜单的 🌐 语言选择框，或右下角 🌐 横幅中选择。所选语言会记存在浏览器中。
- 自动切换：首次访问韩文页面时，如果浏览器语言是支持的语言，会自动切换到该语言版本。通过译本地址访问则直接打开。
- 在网址末尾加上 `?lang=en` 之类即可直接以该语言打开。
- 语言版文件名格式为 `名称.语言代码.html`。

<!-- i18n:langtable -->
| 语言 | 文件名 | 直接打开 |
|---|---|---|
| 한국어 | `index.html` | [直接打开](https://adminmrobo.github.io/deep_learning_class_lab/index.html) |
| English | `index.en.html` | [直接打开](https://adminmrobo.github.io/deep_learning_class_lab/index.en.html) |
| 中文 | `index.zh.html` | [直接打开](https://adminmrobo.github.io/deep_learning_class_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [直接打开](https://adminmrobo.github.io/deep_learning_class_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [直接打开](https://adminmrobo.github.io/deep_learning_class_lab/index.uz.html) |
| Русский | `index.ru.html` | [直接打开](https://adminmrobo.github.io/deep_learning_class_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [直接打开](https://adminmrobo.github.io/deep_learning_class_lab/index.vi.html) |
<!-- /i18n:langtable -->

## 🚀 立即开始

1. 从 [首页](https://adminmrobo.github.io/deep_learning_class_lab/index.zh.html) 阅读序言。
2. 进入 [第1周 · 为什么是深度学习](https://adminmrobo.github.io/deep_learning_class_lab/w01_why_deep_learning.zh.html)。时间紧的话，只跟着最上方的 **快速路线** 走也可以。
3. 每周末尾答对测验，Haru2 就会装上一个大脑零件，Haru 的恐慌槽也会下降。

## 本书的约定 — 公式 ↔ 代码

每个步骤都有 **公式 ↔ 代码对照表**：把公式中的每个符号对应到代码的第几行，并附上在笔记本中实际运行的结果。页面上的数字全部都是运行结果。

## 🗺 15周目录

前半（第1~7周）是 **感觉——如何辨认**，后半（第9~14周）是 **认知——如何记住、回忆并表达所辨认的内容**。前一周的局限成为下一周的问题。

| 周 | 标题 | 大脑零件 | 状态 |
|---|---|---|---|
| 1 | [为什么是深度学习 — 规则算不出来](w01_why_deep_learning.zh.html) | 第一个神经元种子 | 公开 |
| 2 | [一条直线不够 — 多层感知机与反向传播](w02_mlp_backprop.zh.html) | 隐藏层电路板 | 公开 |
| 3 | [把工具握在手中 — 张量与框架](w03_tensor_framework.zh.html) | 张量工作台 | 公开 |
| 4 | [选择下降的路 — 梯度下降、学习率与初始化](w04_gradient_descent.zh.html) | 学习速度旋钮 | 公开 |
| 5 | [少背多对 — 优化器与正则化](w05_optimizer_regularization.zh.html) | 剪枝剪刀 | 公开 |
| 6 | [扫视的滤镜 — 卷积与池化](w06_convolution.zh.html) | 复眼镜头 | 公开 |
| 7 | [第一个 CNN — LeNet-5](w07_lenet5.zh.html) | 数字识别眼芯片 | 公开 |
| **8** | [**期中 Boss — 第一次上班考试**](w08_midterm_boss.zh.html)（西娅版 vs 茉雅版 Haru） · [答案·评分](answers.zh.html) | — | 公开 |
| 9 | [借用经验 — CNN 家族与迁移学习](w09_cnn_family_transfer.zh.html) | 经验相册 | 公开 |
| 10 | [概括后记住并回忆 — 自编码器与 GAN](w10_autoencoder_gan.zh.html) | 梦境投影仪 | 公开 |
| 11 | [在时间中记住与遗忘 — RNN·LSTM·GRU](w11_rnn_lstm_gru.zh.html) | 时间备忘录与橡皮擦 | 公开 |
| 12 | [听懂之后再说 — PyTorch、文本与编码器-解码器](w12_pytorch_text_seq2seq.zh.html) | 同声传译耳机 | 公开 |
| 13 | [在需要之处集中注意 — Transformer 结构与组装](w13_transformer.zh.html) | 注意力聚光灯 | 公开 |
| 14 | [边预测下一句边对话 — 从 GPT 到 ChatGPT](w14_gpt_chatgpt.zh.html) | 对话引擎 | 公开 |
| **15** | [**最终 Boss — 独自完成一天的工作**](w15_final_boss.zh.html)（西娅版 vs 茉雅版 Haru，Haru 的同意） · [答案·评分](answers_final.zh.html) | — | 公开 |

## 👥 实验室成员

| 名字 | 在本系列中 |
|---|---|
| 博士 | 对打造虚拟 Haru 最感兴趣。讲解概念，判定用数字 |
| 助手（哈鲁） | 因为自己被模仿成虚拟人而恐慌。但仍亲自运行实验，代为询问难懂的符号 |
| 果蝇研究员 | 发狂 ①“先从一个神经元开始！”用基准线和未见过的数据确认，每周提出下一周的问题 |
| 算盘宝 | 发狂 ②“要最大，一次到位！”测验周的评审团长 |
| 西娅 · 茉雅 | 实习生。各自组装西娅版、茉雅版 Haru，在期中期末对决 |
| X1 · X2 · X3 | 剪影群众演员。鱼市分拣工厂（X1）、金融安全（X2）、服务媒体（X3）的上班任务委托人 |

## 🧑‍🏫 致授课教师

网页是供独自阅读的教材，因此没有设定上课时间。在 [讲义幻灯片指南](https://adminmrobo.github.io/deep_learning_class_lab/lecture_kit.zh.html) 中选择周次、授课时长（50~180 分钟）、实践比例、听众和输出格式，即可生成按该时长定制的幻灯片制作指南（Markdown）。包含幻灯片数量、各部分时间表、每张幻灯片的内容与讲者备注、实践进度表；即使时间很短，公式 ↔ 代码幻灯片也不会省略。

## 💻 运行代码（Colab）

把 `notebooks/` 文件夹中的笔记本（例如 `w01_perceptron.ipynb`）上传到 [Colab](https://colab.research.google.com/)，从上到下运行即可。数据直接从 GitHub 读取。应得到与页面“运行结果”框中相同的数字。

## 📊 数据

| 文件 | 内容 |
|---|---|
| `data/fish_market_full.csv` | 7 种鱼 159 条 — 种类、重量(g)、三种长度(cm)、高度(cm)、宽度(cm)。出处：[ml_project_lab](https://github.com/adminmrobo/ml_project_lab) |
| `data/airline_passengers.csv` | 1949~1960 年每月国际航线乘客数（千人）。第11周使用 |

## 📁 文件夹

```
index.html                  처음 화면 (프롤로그 · 식구 · 두뇌 조립 현황 · 15주 지도)
w01_why_deep_learning.html  1주
w02_mlp_backprop.html       2주
w03_tensor_framework.html   3주
w04_gradient_descent.html   4주
w05_optimizer_regularization.html   5주
w06_convolution.html   6주
w07_lenet5.html   7주
w08_midterm_boss.html   8주 중간 보스
answers.html   8주 교수용 정답·배점
w09_cnn_family_transfer.html   9주
w10_autoencoder_gan.html   10주
w11_rnn_lstm_gru.html   11주
w12_pytorch_text_seq2seq.html   12주
w13_transformer.html   13주
w14_gpt_chatgpt.html   14주
w15_final_boss.html    15주 기말
answers_final.html     기말 정답·배점(교수용)
lecture_kit.html            강의 슬라이드 지침서 만들기 (강의 시간 선택)
notebooks/                  주차별 실습 노트북 (실행 결과 포함)
data/                       공통 데이터
assets/avatar/              캐릭터 표정 그림
assets/img/                 공유 미리보기 등
src/                        빌드 코드 (build.py · page_*.py · code_w*.py · engine_w*.js · brain.js · style.css · items.py)
IMG_PROMPTS.md              그림 요청 지시문
```

重新生成：`cd src && python3 make_nb.py 01 && python3 build.py`

## 📄 许可 · 署名

文字与代码遵循 [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/deed.en)。角色插画（博士、助手 Haru、果蝇研究员、算盘宝、实习生西娅·茉雅、X1·X2·X3）未经版权人许可不得再利用。

来源标注示例：「Haru Bot 2 · 大脑篇 — 15周深度学习入门书」，Ahn Sangsun（M-Robo 有限公司），https://adminmrobo.github.io/deep_learning_class_lab/index.zh.html ，CC BY-NC 4.0

---

<a id="ja"></a>

# ハル2 · 脳編 — 15週 ディープラーニング基本書

ショウジョウバエ研究員と主算ボットが暴走しました。助手ハルをまねた仮想人間 **ハル2** の脳を作るというのです。ハルはパニックに陥り、博士は「これは研究テーマだ」と目を輝かせています。インターンのシア・モアはハル先輩がもう一人増えると喜び、シルエットのX1・X2・X3は顔のある新しいNPCに感動しました。

この本はその脳を **ニューロン一つからGPTまで** 15週かけて組み立て、ディープラーニングを一から学ぶインタラクティブなウェブ教材です。インストールは不要で、ブラウザでボタンを押すと図と数字が一緒に変わります。

- **閲覧** https://adminmrobo.github.io/deep_learning_class_lab/index.ja.html
- **前編** [ハル1 · AIエージェント公式属性ガイド](https://adminmrobo.github.io/agentic_ai_crash_guide/)
- **著者** Ahn Sangsun（(株)M-Robo 代表） · [紹介](https://adminmrobo.github.io/who_am_i/who_am_i.html) · [www.ahnboat.xyz](https://www.ahnboat.xyz)
- **ライセンス** 文章とコードは CC BY-NC 4.0（キャラクターの絵を除く）

## 言語

このシリーズは韓国語の原本と外国語版6つで見ることができます。

- 選び方: 画面最上部のメニューの 🌐 言語選択ボックス、または右下の 🌐 バナーから選びます。選んだ言語はブラウザに記憶されます。
- 自動切り替え: 韓国語ページに初めて入ると、ブラウザの言語が対応言語の場合にその言語版へ移ります。翻訳版のアドレスで入った場合はそのまま開きます。
- アドレスの末尾に `?lang=en` のように付けると、その言語ですぐ開きます。
- 言語版のファイルは `名前.言語コード.html` の形です。

<!-- i18n:langtable -->
| 言語 | ファイル名 | すぐ見る |
|---|---|---|
| 한국어 | `index.html` | [すぐ見る](https://adminmrobo.github.io/deep_learning_class_lab/index.html) |
| English | `index.en.html` | [すぐ見る](https://adminmrobo.github.io/deep_learning_class_lab/index.en.html) |
| 中文 | `index.zh.html` | [すぐ見る](https://adminmrobo.github.io/deep_learning_class_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [すぐ見る](https://adminmrobo.github.io/deep_learning_class_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [すぐ見る](https://adminmrobo.github.io/deep_learning_class_lab/index.uz.html) |
| Русский | `index.ru.html` | [すぐ見る](https://adminmrobo.github.io/deep_learning_class_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [すぐ見る](https://adminmrobo.github.io/deep_learning_class_lab/index.vi.html) |
<!-- /i18n:langtable -->

## 🚀 すぐに始める

1. [最初の画面](https://adminmrobo.github.io/deep_learning_class_lab/index.ja.html)でプロローグを読みます。
2. [1週 · なぜディープラーニングか](https://adminmrobo.github.io/deep_learning_class_lab/w01_why_deep_learning.ja.html)に進みます。忙しければ、いちばん上の **近道** だけをたどってもかまいません。
3. 各週の終わりのクイズに正解すると、ハル2に脳の部品が取り付けられ、ハルのパニックゲージが下がります。

## この本の約束 — 式 ↔ コード

どのステップにも **式 ↔ コードの対応表** があります。数式の記号一つがコードの何行目に対応するかを結びつけて示し、そのコードはノートで実際に実行した結果とともに置いてあります。ページの数字はすべて実行結果です。

## 🗺 15週の目次

前半（1〜7週）は **感覚 — どうやって見分けるか**、後半（9〜14週）は **認知 — 見分けたものを覚え、思い出し、話すか** です。前の週の限界が次の週の問いになります。

| 週 | タイトル | 脳の部品 | 状態 |
|---|---|---|---|
| 1 | [なぜディープラーニングか — 規則では当てられない](w01_why_deep_learning.ja.html) | 最初のニューロンの種 | 公開 |
| 2 | [直線一本では足りない — 多層パーセプトロンと誤差逆伝播法](w02_mlp_backprop.ja.html) | 隠れ層の回路板 | 公開 |
| 3 | [道具を手にする — テンソルとフレームワーク](w03_tensor_framework.ja.html) | テンソルの作業台 | 公開 |
| 4 | [下る道を選ぶ — 勾配降下法・学習率・初期化](w04_gradient_descent.ja.html) | 学習速度のダイヤル | 公開 |
| 5 | [丸暗記せず、より当てる — オプティマイザと正則化](w05_optimizer_regularization.ja.html) | 枝刈りのハサミ | 公開 |
| 6 | [走査するフィルタ — 畳み込みとプーリング](w06_convolution.ja.html) | 複眼レンズ | 公開 |
| 7 | [最初のCNN — LeNet-5](w07_lenet5.ja.html) | 数字を読む目のチップ | 公開 |
| **8** | [**中間ボス — 初出勤の試験**](w08_midterm_boss.ja.html)（シア版 vs モア版のハル） · [正解・配点](answers.ja.html) | — | 公開 |
| 9 | [経験を借りる — CNNの系譜と転移学習](w09_cnn_family_transfer.ja.html) | 経験のアルバム | 公開 |
| 10 | [要約して覚え、思い出す — オートエンコーダとGAN](w10_autoencoder_gan.ja.html) | 夢のプロジェクター | 公開 |
| 11 | [時間の中で覚え、忘れる — RNN・LSTM・GRU](w11_rnn_lstm_gru.ja.html) | 時間メモ帳と消しゴム | 公開 |
| 12 | 聞いて理解してから話す — PyTorch・テキスト・エンコーダ-デコーダ](w12_pytorch_text_seq2seq.ja.html) | 通訳ヘッドセット | 公開 |
| 13 | 必要なところに注意を向ける — Transformerの構造と組み立て](w13_transformer.ja.html) | 注意のスポットライト | 公開 |
| 14 | 次の言葉を予想しながら会話する — GPTからChatGPTまで](w14_gpt_chatgpt.ja.html) | 会話エンジン | 公開 |
| **15** | [**最終ボス — ひとりでハル勤務**](w15_final_boss.ja.html)（シア版 vs モア版のハル、ハルの同意） · [正解・配点](answers_final.ja.html) | — | 公開 |

## 👥 研究室のみなさん

| 名前 | このシリーズでの役割 |
|---|---|
| 博士 | 仮想のハルを作ることに誰より関心。概念を解き、判定は数字で |
| 助手（ハル） | 自分をまねた仮想人間にパニック。それでも実験を自分で回し、難しい記号を代わりに尋ねる |
| ショウジョウバエ研究員 | 暴走① 「ニューロン一つから！」基準線と初めて見るデータで確かめ、毎週次週の問いを出す |
| 主算ボット | 暴走② 「いちばん大きく、一度に！」試験週の評価団長 |
| シア · モア | インターン。それぞれシア版・モア版のハルを組み立て、中間・期末で競う |
| X1 · X2 · X3 | シルエットのエキストラ。魚市場の選別工場（X1）、金融・セキュリティ（X2）、サービス・メディア（X3）の出勤ミションの依頼人 |

## 🧑‍🏫 講義をされる方へ

ウェブページは一人で読む教材なので、授業時間は決めていません。[講義スライド指針書](https://adminmrobo.github.io/deep_learning_class_lab/lecture_kit.ja.html)で週・講義時間（50〜180分）・実習の割合・聴衆・作りたい形式を選ぶと、その時間に合わせたスライド制作指針書（マークダウン）を作ります。スライド数、区間ごとの時間割、スライドごとに入れる内容と発表者ノート、実習の進行表が入っており、時間が短くても式 ↔ コードのスライドは省きません。

## 💻 コードの実行（Colab）

`notebooks/` フォルダのノート（例: `w01_perceptron.ipynb`）を [Colab](https://colab.research.google.com/) に上げ、上から順に実行してください。データはGitHubから直接読みます。ページの「実行結果」の箱と同じ数字が出るはずです。

## 📊 データ

| ファイル | 内容 |
|---|---|
| `data/fish_market_full.csv` | 魚7種159匹 — 種、重さ（g）、長さ三つ（cm）、高さ（cm）、幅（cm）。出典: [ml_project_lab](https://github.com/adminmrobo/ml_project_lab) |
| `data/airline_passengers.csv` | 1949〜1960年の月別国際線旅客数（千人）。11週で使用 |

## 📁 フォルダ

```
index.html                  처음 화면 (프롤로그 · 식구 · 두뇌 조립 현황 · 15주 지도)
w01_why_deep_learning.html  1주
w02_mlp_backprop.html       2주
w03_tensor_framework.html   3주
w04_gradient_descent.html   4주
w05_optimizer_regularization.html   5주
w06_convolution.html   6주
w07_lenet5.html   7주
w08_midterm_boss.html   8주 중간 보스
answers.html   8주 교수용 정답·배점
w09_cnn_family_transfer.html   9주
w10_autoencoder_gan.html   10주
w11_rnn_lstm_gru.html   11주
w12_pytorch_text_seq2seq.html   12주
w13_transformer.html   13주
w14_gpt_chatgpt.html   14주
w15_final_boss.html    15주 기말
answers_final.html     기말 정답·배점(교수용)
lecture_kit.html            강의 슬라이드 지침서 만들기 (강의 시간 선택)
notebooks/                  주차별 실습 노트북 (실행 결과 포함)
data/                       공통 데이터
assets/avatar/              캐릭터 표정 그림
assets/img/                 공유 미리보기 등
src/                        빌드 코드 (build.py · page_*.py · code_w*.py · engine_w*.js · brain.js · style.css · items.py)
IMG_PROMPTS.md              그림 요청 지시문
```

作り直し: `cd src && python3 make_nb.py 01 && python3 build.py`

## 📄 ライセンス · 出典表記

文章とコードは [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/deed.en) です。キャラクターの絵（博士、助手ハル、ショウジョウバエ研究員、主算ボット、インターンのシア・モア、X1・X2・X3）は著作権者の許可なく再利用できません。

出典の表記例：「ハルボット 2 · 脳編 — 15週 ディープラーニング基本書」、Ahn Sangsun（(株)M-Robo）、https://adminmrobo.github.io/deep_learning_class_lab/index.ja.html 、CC BY-NC 4.0

---

<a id="uz"></a>

# Haru-2 · miya qismi — 15 haftalik chuqur o‘rganish asosiy darsligi

Meva pashshasi tadqiqotchisi va Xisobchi bot jinnilik qilishdi. Yordamchi Haruni andoza qilgan virtual odam **Haru-2** miyasini yasamoqchi bo‘lishdi. Haru vahimaga tushdi, Doktor “bu tadqiqot mavzusi” deb ko‘zlari yonib ketdi. Stajyorlar Sia va Moa Haru opasi yana bitta bo‘lishidan xursand bo‘lishdi, siluet X1, X2, X3 esa yuzli yangi NPC’lardan hayratga tushdi.

Bu kitob o‘sha miyani **bitta neyrondan GPT gacha** 15 hafta davomida yig‘ib, chuqur o‘rganishni noldan o‘rgatadigan interaktiv veb darslikdir. Hech narsa o‘rnatmasdan, brauzerda tugmani bossangiz rasm va raqamlar birga o‘zgaradi.

- **Ko‘rish** https://adminmrobo.github.io/deep_learning_class_lab/index.uz.html
- **Oldingi qism** [Haru-1 · AI agentining rasmiy xususiyatlar qo‘llanmasi](https://adminmrobo.github.io/agentic_ai_crash_guide/)
- **Muallif** Ahn Sangsun ((M-Robo MCHJ rahbari) · [Tanishuv](https://adminmrobo.github.io/who_am_i/who_am_i.html) · [www.ahnboat.xyz](https://www.ahnboat.xyz)
- **Litsenziya** Matn va kod CC BY-NC 4.0 (personaj rasmlari bundan mustasno)

## Til

Bu seriya koreys tilidagi asl nusxasi va 6 ta chet tili tarjimasi bilan o‘qiladi.

- Tanlash: sahifaning eng yuqori menyusidagi 🌐 til tanlash qutisi yoki pastki o‘ng burchakdagi 🌐 bannerdan tanlang. Tanlangan til brauzerda eslab qolinadi.
- Avtomatik o‘tish: koreyscha sahifaga birinchi marta kirganda, brauzer tili qo‘llab-quvvatlanadigan bo‘lsa, o‘sha tildagi nusxaga o‘tkaziladi. Tarjima manzili orqali kirilsa, shu sahifa ochiladi.
- Manzil oxiriga `?lang=en` kabi qo‘shsangiz, o‘sha tilda to‘g‘ridan-to‘g‘ri ochiladi.
- Tilli fayllar `nom.tilkodi.html` ko‘rinishida.

<!-- i18n:langtable -->
| Til | Fayl nomi | To‘g‘ridan-to‘g‘ri ochish |
|---|---|---|
| 한국어 | `index.html` | [Ochish](https://adminmrobo.github.io/deep_learning_class_lab/index.html) |
| English | `index.en.html` | [Ochish](https://adminmrobo.github.io/deep_learning_class_lab/index.en.html) |
| 中文 | `index.zh.html` | [Ochish](https://adminmrobo.github.io/deep_learning_class_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Ochish](https://adminmrobo.github.io/deep_learning_class_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Ochish](https://adminmrobo.github.io/deep_learning_class_lab/index.uz.html) |
| Русский | `index.ru.html` | [Ochish](https://adminmrobo.github.io/deep_learning_class_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Ochish](https://adminmrobo.github.io/deep_learning_class_lab/index.vi.html) |
<!-- /i18n:langtable -->

## 🚀 Darhol boshlash

1. [Bosh sahifada](https://adminmrobo.github.io/deep_learning_class_lab/index.uz.html) kirish qismini o‘qing.
2. [1-hafta · Nega chuqur o‘rganish](https://adminmrobo.github.io/deep_learning_class_lab/w01_why_deep_learning.uz.html) ga kiring. Vaqtingiz kam bo‘lsa, eng yuqoridagi **qisqa yo‘l**ni kuzatishingiz mumkin.
3. Har hafta oxiridagi testga to‘g‘ri javob bersangiz, Haru-2 ga miya qismi o‘rnatiladi va Haruning vahima o‘lchagichi pasayadi.

## Bu kitobning shartnomasi — formula ↔ kod

Har bir bosqichda **formula ↔ kod moslik jadvali** bor. Formuladagi har bir belgi kodning qaysi qatoriga mos kelishini ko‘rsatadi va o‘sha kod noutbukda haqiqatan ishga tushirilgan natija bilan birga beriladi. Sahifadagi raqamlarning hammasi ishga tushirish natijasidir.

## 🗺 15 haftalik mundarija

Birinchi yarmi (1–7-hafta) **sezgi — qanday tanish**, ikkinchi yarmi (9–14-hafta) **idrok — tanilgan narsani eslab qolish, eslash va gapirish** haqida. Oldingi haftaning cheklovi keyingi haftaning savoliga aylanadi.

| Hafta | Sarlavha | Miya qismi | Holat |
|---|---|---|---|
| 1 | [Nega chuqur o‘rganish — qoidalar bilan topib bo‘lmaydi](w01_why_deep_learning.uz.html) | Birinchi neyron urug‘i | Ochiq |
| 2 | [Bitta to‘g‘ri chiziq yetmaydi — ko‘p qatlamli perseptron va teskari tarqalish](w02_mlp_backprop.uz.html) | Yashirin qatlam platasi | Ochiq |
| 3 | [Vositani qo‘lga olish — tenzor va freymvork](w03_tensor_framework.uz.html) | Tenzor ish stoli | Ochiq |
| 4 | [Pastga tushish yo‘lini tanlash — gradiyent tushish, o‘rganish tezligi, initsializatsiya](w04_gradient_descent.uz.html) | O‘rganish tezligi tugmasi | Ochiq |
| 5 | [Kamroq yodlab ko‘proq topish — optimizator va muntazamlashtirish](w05_optimizer_regularization.uz.html) | Shoxlarni kesuvchi qaychi | Ochiq |
| 6 | [Ko‘zdan kechiruvchi filtr — konvolyutsiya va pooling](w06_convolution.uz.html) | Ko‘p ko‘zli linza | Ochiq |
| 7 | [Birinchi CNN — LeNet-5](w07_lenet5.uz.html) | Raqam o‘qiydigan ko‘z chip | Ochiq |
| **8** | [**O‘rta boss — birinchi ish kuni imtihoni**](w08_midterm_boss.uz.html) (Sia varianti vs Moa varianti Haru) · [Javoblar va ball](answers.uz.html) | — | Ochiq |
| 9 | [Tajribani qarz olish — CNN avlodlari va transfer o‘rganish](w09_cnn_family_transfer.uz.html) | Tajriba albomi | Ochiq |
| 10 | [Qisqartirib eslab qolish va eslash — avtoenkoder va GAN](w10_autoencoder_gan.uz.html) | Tush proyektori | Ochiq |
| 11 | [Vaqt ichida eslab qolish va unutish — RNN·LSTM·GRU](w11_rnn_lstm_gru.uz.html) | Vaqt daftari va oʻchirgich | Ochiq |
| 12 | [Eshitib tushunib keyin gapirish — PyTorch, matn, kodlovchi-dekoder](w12_pytorch_text_seq2seq.uz.html) | Tarjima quloqchini | Ochiq |
| 13 | [Kerakli joyga e’tibor qaratish — transformer tuzilishi va yig‘ish](w13_transformer.uz.html) | E’tibor projektori | Ochiq |
| 14 | [Keyingi so‘zni oldindan kutib suhbat — GPTdan ChatGPTgacha](w14_gpt_chatgpt.uz.html) | Suhbat dvigateli | Ochiq |
| **15** | [**Yakuniy boss — Haru bir o‘zi ish kuni**](w15_final_boss.uz.html) (Sia varianti vs Moa varianti Haru, Haruning roziligi) · [Javoblar va ball](answers_final.uz.html) | — | Ochiq |

## 👥 Laboratoriya oila a’zolari

| Ism | Bu seriyada |
|---|---|
| Doktor | Virtual Haru yasashga hammadan ko‘p qiziqadi. Tushunchalarni tushuntiradi, hukmni raqam bilan beradi |
| Yordamchi (Haru) | O‘zini andoza qilgan virtual odamdan vahimaga tushadi. Shunga qaramay tajribalarni o‘zi ishga tushiradi va murakkab belgilarni so‘rab turadi |
| Meva pashshasi tadqiqotchisi | Jinnilik ① “Avval bitta neyron!” Asos va yangi ma’lumot bilan tekshiradi, har hafta keyingi hafta savolini beradi |
| Xisobchi bot | Jinnilik ② “Eng katta, bir zarbada!” Test haftalarining baholash boshlig‘i |
| Sia · Moa | Stajyorlar. Har biri o‘z Sia va Moa Harusini yig‘ib o‘rta va yakuniy imtihonda bellashadi |
| X1 · X2 · X3 | Siluet statistlar. Baliq saralash zavodi (X1), moliya va xavfsizlik (X2), xizmat va media (X3) mijozlari ish kuni topshiriqlarini beradi |

## 🧑‍🏫 Ma’ruzachiga

Veb sahifa mustaqil o‘qiladigan darslik bo‘lgani uchun dars vaqtini belgilamadik. [Ma’ruza slaydi ko‘rsatmasi](https://adminmrobo.github.io/deep_learning_class_lab/lecture_kit.uz.html) sahifasida hafta, ma’ruza vaqti (50–180 daqiqa), amaliyot ulushi, tinglovchilar va yaratiladigan shaklni tanlasangiz, shu vaqtga moslangan slayd tuzish ko‘rsatmasi (markdown) yaratiladi. Slaydlar soni, bosqichlar bo‘yicha vaqt jadvali, har bir slaydga kiradigan mazmun va ma’ruzachi izohlari, amaliyot jadvali bo‘ladi. Vaqt qisqa bo‘lsa ham formula ↔ kod slaydlari olib tashlanmaydi.

## 💻 Kodni ishga tushirish (Colab)

`notebooks/` papkasidagi noutbukni (masalan, `w01_perceptron.ipynb`) [Colab](https://colab.research.google.com/) ga yuklab, tepadan boshlab ishga tushiring. Ma’lumot GitHubdan to‘g‘ridan-to‘g‘ri o‘qiladi. Sahifadagi “Ishga tushirish natijasi” qutisidagi bilan bir xil raqamlar chiqishi kerak.

## 📊 Ma’lumotlar

| Fayllar | Mazmun |
|---|---|
| `data/fish_market_full.csv` | 7 turdagi 159 ta baliq — tur, og‘irlik (g), uzunlik uchta (sm), balandlik (sm), kenglik (sm). Manba: [ml_project_lab](https://github.com/adminmrobo/ml_project_lab) |
| `data/airline_passengers.csv` | 1949–1960 yillardagi oylik xalqaro reys yo‘lovchilari soni (ming kishi). 11-haftada ishlatiladi |

## 📁 Papkalar

```
index.html                  처음 화면 (프롤로그 · 식구 · 두뇌 조립 현황 · 15주 지도)
w01_why_deep_learning.html  1주
w02_mlp_backprop.html       2주
w03_tensor_framework.html   3주
w04_gradient_descent.html   4주
w05_optimizer_regularization.html   5주
w06_convolution.html   6주
w07_lenet5.html   7주
w08_midterm_boss.html   8주 중간 보스
answers.html   8주 교수용 정답·배점
w09_cnn_family_transfer.html   9주
w10_autoencoder_gan.html   10주
w11_rnn_lstm_gru.html   11주
w12_pytorch_text_seq2seq.html   12주
w13_transformer.html   13주
w14_gpt_chatgpt.html   14주
w15_final_boss.html    15주 기말
answers_final.html     기말 정답·배점(교수용)
lecture_kit.html            강의 슬라이드 지침서 만들기 (강의 시간 선택)
notebooks/                  주차별 실습 노트북 (실행 결과 포함)
data/                       공통 데이터
assets/avatar/              캐릭터 표정 그림
assets/img/                 공유 미리보기 등
src/                        빌드 코드 (build.py · page_*.py · code_w*.py · engine_w*.js · brain.js · style.css · items.py)
IMG_PROMPTS.md              그림 요청 지시문
```

Qayta yaratish: `cd src && python3 make_nb.py 01 && python3 build.py`

## 📄 Litsenziya · manba ko‘rsatish

Matn va kod [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/deed.en) asosida. Personaj rasmlari (Doktor, Yordamchi Haru, Meva pashshasi tadqiqotchisi, Xisobchi bot, stajyorlar Sia va Moa, X1·X2·X3) mualliflik huquqi egasining ruxsatisiz qayta ishlatilishi mumkin emas.

Manba koʻrsatish namunasi: «HaruBot 2 · Miya qismi — 15 haftalik chuqur oʻrganish asosiy qoʻllanma», Ahn Sangsun ((Ltd.) M-Robo), https://adminmrobo.github.io/deep_learning_class_lab/index.uz.html , CC BY-NC 4.0

---

<a id="ru"></a>

# Хару-2 · мозг — базовый учебник по глубокому обучению, 15 недель

Исследователь-дрозофила и АбаБот сошли с ума. Они хотят создать мозг виртуального человека **Хару-2** по образцу ассистента Хару. Хару в панике, Доктор говорит «это тема для исследования» и блестит глазами. Стажёрки Сия и Моа в восторге, что у них появился старший коллега Хару, а силуэты X1, X2 и X3 растроганы новыми NPC с лицами.

Эта книга — интерактивный веб-учебник: за 15 недель шаг за шагом собираем этот мозг, от **одного нейрона до GPT**, и учим глубокое обучение с нуля. Ничего устанавливать не нужно: нажимаете кнопки в браузере, и рисунки и числа меняются вместе.

- **Открыть** https://adminmrobo.github.io/deep_learning_class_lab/index.ru.html
- **Предыдущая часть** [Хару-1 · официальный гид по свойствам ИИ-агентов](https://adminmrobo.github.io/agentic_ai_crash_guide/)
- **Автор** Ан Сансон (генеральный директор M-Robo) · [О себе](https://adminmrobo.github.io/who_am_i/who_am_i.html) · [www.ahnboat.xyz](https://www.ahnboat.xyz)
- **Лицензия** тексты и код CC BY-NC 4.0 (кроме изображений персонажей)

## Языки

Эту серию можно читать на корейском оригинале и на шести иностранных переводах.

- Как выбрать: в верхнем меню выберите поле 🌐 Язык или баннер 🌐 в правом нижнем углу. Выбранный язык запоминается в браузере.
- Автоматический переход: при первом заходе на корейскую страницу, если язык браузера поддерживается, вас перенаправит на перевод. Если вы открыли адрес перевода, он откроется как есть.
- Чтобы сразу открыть нужный язык, добавьте в конец адреса что-то вроде `?lang=en`.
- Файлы переводов называются `имя.код_языка.html`.

<!-- i18n:langtable -->
| Языки | Имя файла | Открыть |
|---|---|---|
| 한국어 | `index.html` | [Открыть](https://adminmrobo.github.io/deep_learning_class_lab/index.html) |
| English | `index.en.html` | [Открыть](https://adminmrobo.github.io/deep_learning_class_lab/index.en.html) |
| 中文 | `index.zh.html` | [Открыть](https://adminmrobo.github.io/deep_learning_class_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Открыть](https://adminmrobo.github.io/deep_learning_class_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Открыть](https://adminmrobo.github.io/deep_learning_class_lab/index.uz.html) |
| Русский | `index.ru.html` | [Открыть](https://adminmrobo.github.io/deep_learning_class_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Открыть](https://adminmrobo.github.io/deep_learning_class_lab/index.vi.html) |
<!-- /i18n:langtable -->

## 🚀 Быстрый старт

1. Начните с [главной страницы](https://adminmrobo.github.io/deep_learning_class_lab/index.ru.html) и прочитайте пролог.
2. Затем перейдите к [Неделя 1 · Зачем глубокое обучение](https://adminmrobo.github.io/deep_learning_class_lab/w01_why_deep_learning.ru.html). Если времени мало, достаточно пройти **короткий путь** в самом верху.
3. Каждая неделя заканчивается викториной. Правильный ответ ставит на Хару-2 деталь мозга, и паника Хару снижается.

## Правило этой книги — формула ↔ код

На каждом шаге есть **таблица соответствия формула ↔ код**. Она показывает, какой символ формулы соответствует какой строке кода, а код дан вместе с результатом, полученным в ноутбуке. Все числа на страницах — результаты запусков.

## 🗺 Оглавление на 15 недель

Первая половина (недели 1–7) — **ощущение: как мы что-то распознаём**; вторая (недели 9–14) — **познание: запоминаем, вспоминаем и говорим ли то, что распознали**. Ограничение предыдущей недели становится вопросом следующей.

| Неделя | Название | Деталь мозга | Статус |
|---|---|---|---|
| 1 | [Зачем глубокое обучение — правила не угадают](w01_why_deep_learning.ru.html) | Зерно первого нейрона | Открыто |
| 2 | [Одной прямой мало — многослойный перцептрон и обратное распространение](w02_mlp_backprop.ru.html) | Плата скрытого слоя | Открыто |
| 3 | [Берём инструмент в руки — тензоры и фреймворки](w03_tensor_framework.ru.html) | Тензорный верстак | Открыто |
| 4 | [Выбираем путь вниз — градиентный спуск, скорость обучения, инициализация](w04_gradient_descent.ru.html) | Регулятор скорости обучения | Открыто |
| 5 | [Запоминать меньше, угадывать лучше — оптимизаторы и регуляризация](w05_optimizer_regularization.ru.html) | Ножницы для обрезки ветвей | Открыто |
| 6 | [Фильтр, который скользит по изображению — свёртка и пулинг](w06_convolution.ru.html) | Фасеточная линза | Открыто |
| 7 | [Первая CNN — LeNet-5](w07_lenet5.ru.html) | Глаз для чтения цифр | Открыто |
| **8** | [**Промежуточный босс — экзамен первого рабочего дня**](w08_midterm_boss.ru.html) (Сия против Моа-Хару) · [Ответы и баллы](answers.ru.html) | — | Открыто |
| 9 | [Берём чужой опыт — семейство CNN и transfer learning](w09_cnn_family_transfer.ru.html) | Альбом опыта | Открыто |
| 10 | [Запоминать через сжатие и вспоминать — автоэнкодеры и GAN](w10_autoencoder_gan.ru.html) | Проектор снов | Открыто |
| 11 | [Помнить и забывать во времени — RNN, LSTM, GRU](w11_rnn_lstm_gru.ru.html) | Записная бумажка с ластиком | Открыто |
| 12 | [Выслушать, понять, потом говорить — PyTorch, текст, encoder-decoder](w12_pytorch_text_seq2seq.ru.html) | Переводческая гарнитура | Открыто |
| 13 | [Уделять внимание там, где нужно — структура трансформера и сборка](w13_transformer.ru.html) | Прожектор внимания | Открыто |
| 14 | [Говорить, предугадывая следующее слово — от GPT до ChatGPT](w14_gpt_chatgpt.ru.html) | Движок диалога | Открыто |
| **15** | [**Финальный босс — один день работы в одиночку**](w15_final_boss.ru.html) (Хару-Сия против Хару-Моа, согласие Хару) · [Ответы и баллы](answers_final.ru.html) | — | Открыто |

## 👥 Сотрудники лаборатории

| Имя | Роль в этой серии |
|---|---|
| Доктор | Больше всех увлечён созданием виртуального Хару. Объясняет понятия, а вердикты выносит по цифрам |
| Ассистент (Хару) | Запаниковала, увидев свою виртуальную копию. Тем не менее сама запускает опыты и помогает разобраться в сложных символах |
| Исследователь-дрозофила | Безумие ① «Сначала один нейрон!» Проверяет на базовой линии и на новых данных, каждую неделю задаёт вопрос на следующую |
| АбаБот | Безумие ② «Сразу самое большое, и всё вместе!» Судья по тестовым неделям |
| Сия · Моа | Стажёрки. Каждая собирает своего Хару — Сию и Моа — и они соревнуются на промежуточном и финальном экзаменах |
| X1 · X2 · X3 | Силуэты-статисты. X1 — сортировочная фабрика морепродуктов, X2 — финансы и безопасность, X3 — сервисы и медиа: заказчики задач на выход на работу |

## 🧑‍🏫 Для преподавателей

Веб-страницы — учебник для самостоятельного чтения, поэтому время занятий не задано. В [руководстве по слайдам](https://adminmrobo.github.io/deep_learning_class_lab/lecture_kit.ru.html) выберите номер недели, длительность занятия (50–180 минут), долю практики, аудиторию и формат — и получите руководство по созданию слайдов (Markdown) под это время. Там есть число слайдов, тайминг по блокам, содержание каждого слайда и заметки докладчика, план практики. Даже при коротком занятии слайды «формула ↔ код» не выпадут.

## 💻 Запуск кода (Colab)

Загрузите ноутбук из папки `notebooks/` (например, `w01_perceptron.ipynb`) в [Colab](https://colab.research.google.com/) и запускайте сверху вниз. Данные читаются прямо с GitHub. Должны получиться те же числа, что в окне «Результат запуска» на странице.

## 📊 Данные

| Файлы | Содержание |
|---|---|
| `data/fish_market_full.csv` | 159 рыб 7 видов — вид, вес (г) и три размера (см): длина, высота, ширина. Источник: [ml_project_lab](https://github.com/adminmrobo/ml_project_lab) |
| `data/airline_passengers.csv` | Помесячное число пассажиров международных рейсов, 1949–1960 (тыс. человек). Используется на 11-й неделе |

## 📁 Папки

```
index.html                  처음 화면 (프롤로그 · 식구 · 두뇌 조립 현황 · 15주 지도)
w01_why_deep_learning.html  1주
w02_mlp_backprop.html       2주
w03_tensor_framework.html   3주
w04_gradient_descent.html   4주
w05_optimizer_regularization.html   5주
w06_convolution.html   6주
w07_lenet5.html   7주
w08_midterm_boss.html   8주 중간 보스
answers.html   8주 교수용 정답·배점
w09_cnn_family_transfer.html   9주
w10_autoencoder_gan.html   10주
w11_rnn_lstm_gru.html   11주
w12_pytorch_text_seq2seq.html   12주
w13_transformer.html   13주
w14_gpt_chatgpt.html   14주
w15_final_boss.html    15주 기말
answers_final.html     기말 정답·배점(교수용)
lecture_kit.html            강의 슬라이드 지침서 만들기 (강의 시간 선택)
notebooks/                  주차별 실습 노트북 (실행 결과 포함)
data/                       공통 데이터
assets/avatar/              캐릭터 표정 그림
assets/img/                 공유 미리보기 등
src/                        빌드 코드 (build.py · page_*.py · code_w*.py · engine_w*.js · brain.js · style.css · items.py)
IMG_PROMPTS.md              그림 요청 지시문
```

Пересборка: `cd src && python3 make_nb.py 01 && python3 build.py`

## 📄 Лицензия · указание источника

Тексты и код — [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/deed.en). Изображения персонажей (Доктор, ассистент Хару, Исследователь-дрозофила, АбаБот, стажёрки Сия и Моа, X1, X2, X3) нельзя использовать повторно без разрешения правообладателя.

Пример указания источника: «ХАРУ-бот 2 · Часть Мозг — 15-недельное базовое руководство по глубокому обучению», Ahn Sangsun ((ООО) M-Robo), https://adminmrobo.github.io/deep_learning_class_lab/index.ru.html , CC BY-NC 4.0

---

<a id="vi"></a>

# Haru-bot 2 · Bản bộ não — Sách giáo khoa học sâu 15 tuần

Nhà nghiên cứu Ruồi giấm và AbaBot đã phát điên. Họ định tạo **Haru-bot 2**, một nhân vật ảo mô phỏng trợ lý Haru, và xây bộ não cho nó. Haru hoảng loạn, còn Tiến sĩ thì mắt sáng lên: 'Đây là đề tài nghiên cứu!'. Thực tập sinh Sia và Moa vui mừng vì sẽ có thêm một đàn chị Haru, còn các bóng đen X1·X2·X3 thì xúc động trước NPC mới có khuôn mặt.

Cuốn sách này là giáo trình web tương tác để lắp ráp bộ não đó **từ một nơ-ron đến GPT** trong 15 tuần, học học sâu từ đầu. Không cần cài đặt gì, chỉ cần bấm nút trên trình duyệt là hình vẽ và con số cùng thay đổi.

- **Xem** https://adminmrobo.github.io/deep_learning_class_lab/index.vi.html
- **Phần trước** [Haru-bot 1 · Hướng dẫn thuộc tính chính thức của tác nhân AI](https://adminmrobo.github.io/agentic_ai_crash_guide/)
- **Tác giả** Ahn Sangsun (Giám đốc (Cty) M-Robo) · [Giới thiệu](https://adminmrobo.github.io/who_am_i/who_am_i.html) · [www.ahnboat.xyz](https://www.ahnboat.xyz)
- **Giấy phép** Văn bản và mã theo CC BY-NC 4.0 (trừ tranh nhân vật)

## Ngôn ngữ

Bộ sách này có thể xem bằng bản gốc tiếng Hàn và 6 bản ngoại ngữ.

- Cách chọn: chọn trong hộp 🌐 Ngôn ngữ ở menu trên cùng hoặc băng 🌐 góc dưới bên phải. Ngôn ngữ đã chọn được trình duyệt ghi nhớ.
- Tự chuyển: lần đầu vào trang tiếng Hàn, nếu ngôn ngữ trình duyệt được hỗ trợ thì chuyển sang bản ngôn ngữ đó. Nếu vào bằng địa chỉ bản dịch thì mở đúng bản đó.
- Thêm `?lang=en` vào cuối địa chỉ để mở ngay bằng ngôn ngữ đó.
- Tệp bản ngôn ngữ có dạng `tên.mã_ngôn_ngữ.html`.

<!-- i18n:langtable -->
| Ngôn ngữ | Tên tệp | Xem ngay |
|---|---|---|
| 한국어 | `index.html` | [Xem ngay](https://adminmrobo.github.io/deep_learning_class_lab/index.html) |
| English | `index.en.html` | [Xem ngay](https://adminmrobo.github.io/deep_learning_class_lab/index.en.html) |
| 中文 | `index.zh.html` | [Xem ngay](https://adminmrobo.github.io/deep_learning_class_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Xem ngay](https://adminmrobo.github.io/deep_learning_class_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Xem ngay](https://adminmrobo.github.io/deep_learning_class_lab/index.uz.html) |
| Русский | `index.ru.html` | [Xem ngay](https://adminmrobo.github.io/deep_learning_class_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Xem ngay](https://adminmrobo.github.io/deep_learning_class_lab/index.vi.html) |
<!-- /i18n:langtable -->

## 🚀 Bắt đầu ngay

1. Đọc phần mở đầu ở [trang đầu](https://adminmrobo.github.io/deep_learning_class_lab/index.vi.html).
2. Vào [Tuần 1 · Vì sao là học sâu](https://adminmrobo.github.io/deep_learning_class_lab/w01_why_deep_learning.vi.html). Nếu bận thì chỉ cần đi theo **đường tắt** ở đầu trang.
3. Mỗi tuần, trả lời đúng quiz cuối bài sẽ lắp một linh kiện não vào Haru-bot 2, và thanh hoảng loạn của Haru giảm xuống.

## Cam kết của cuốn sách — công thức ↔ mã

Mỗi bước đều có **bảng đối chiếu công thức ↔ mã**. Nó chỉ ra từng ký hiệu trong công thức tương ứng với dòng mã thứ mấy, và kèm theo mã đó cùng kết quả đã chạy thực tế trên notebook. Mọi con số trên trang đều là kết quả chạy.

## 🗺 Mục lục 15 tuần

Nửa đầu (tuần 1~7) là **cảm giác — nhận ra bằng cách nào**, nửa sau (tuần 9~14) là **nhận thức — ghi nhớ, nhớ lại và nói bằng cái đã nhận ra**. Giới hạn của tuần trước trở thành câu hỏi của tuần sau.

| Tuần | Tiêu đề | Linh kiện não | Trạng thái |
|---|---|---|---|
| 1 | [Vì sao là học sâu — quy tắc không đoán nổi](w01_why_deep_learning.vi.html) | Hạt giống neuron đầu tiên | Mở |
| 2 | [Một đường thẳng là chưa đủ — perceptron nhiều lớp và lan truyền ngược](w02_mlp_backprop.vi.html) | Bảng mạch lớp ẩn | Mở |
| 3 | [Cầm công cụ trong tay — tensor và framework](w03_tensor_framework.vi.html) | Bàn tensor | Mở |
| 4 | [Chọn đường đi xuống — hạ gradient·tốc độ học·khởi tạo](w04_gradient_descent.vi.html) | Núm tốc độ học | Mở |
| 5 | [Nhớ ít hơn mà đoán đúng hơn — bộ tối ưu và điều chuẩn](w05_optimizer_regularization.vi.html) | Kéo tỉa nhánh | Mở |
| 6 | [Bộ lọc quét qua — tích chập và gộp](w06_convolution.vi.html) | Thấu kính mắt kép | Mở |
| 7 | [CNN đầu tiên — LeNet-5](w07_lenet5.vi.html) | Con chip mắt đọc số | Mở |
| **8** | [**Boss giữa kỳ — kỳ thi ngày đầu đi làm**](w08_midterm_boss.vi.html) (Sia-bản vs Moa-bản Haru) · [Đáp án·thang điểm](answers.vi.html) | — | Mở |
| 9 | [Mượn kinh nghiệm — dòng họ CNN và học chuyển giao](w09_cnn_family_transfer.vi.html) | Album kinh nghiệm | Mở |
| 10 | [Tóm tắt để ghi nhớ và nhớ lại — autoencoder và GAN](w10_autoencoder_gan.vi.html) | Máy chiếu giấc mơ | Mở |
| 11 | [Nhớ và quên theo thời gian — RNN·LSTM·GRU](w11_rnn_lstm_gru.vi.html) | Sổ ghi nhớ thời gian và tẩy | Mở |
| 12 | [Nghe, hiểu rồi nói — PyTorch·văn bản·encoder-decoder](w12_pytorch_text_seq2seq.vi.html) | Tai nghe phiên dịch | Mở |
| 13 | [Chú ý đúng chỗ cần — cấu trúc và lắp ráp Transformer](w13_transformer.vi.html) | Đèn sân khấu chú ý | Mở |
| 14 | [Trò chuyện đoán trước lời tiếp theo — từ GPT đến ChatGPT](w14_gpt_chatgpt.vi.html) | Động cơ hội thoại | Mở |
| **15** | [**Boss cuối — làm việc một ngày một mình**](w15_final_boss.vi.html) (Sia-bản vs Moa-bản Haru, sự đồng ý của Haru) · [Đáp án·thang điểm](answers_final.vi.html) | — | Mở |

## 👥 Các thành viên phòng nghiên cứu

| Tên | Trong bộ này |
|---|---|
| Tiến sĩ | Quan tâm nhất đến việc tạo ra Haru ảo. Giải thích khái niệm, phán quyết bằng số |
| Trợ lý (Haru) | Hoảng loạn vì bị mô phỏng thành người ảo. Nhưng vẫn tự chạy thí nghiệm và hỏi thay những ký hiệu khó |
| Nhà nghiên cứu Ruồi giấm | Phát điên ① "Từ một nơ-ron!" Kiểm chứng bằng đường cơ sở và dữ liệu chưa thấy, mỗi tuần đặt câu hỏi cho tuần sau |
| AbaBot | Phát điên ② "To nhất, một lần!" Trưởng ban chấm điểm các tuần thi |
| Sia · Moa | Thực tập sinh. Mỗi người lắp Haru bản Sia và bản Moa, thi đấu giữa kỳ và cuối kỳ |
| X1 · X2 · X3 | Bóng đen phụ. Người ủy thác nhiệm vụ đi làm: nhà máy phân loại hải sản (X1), tài chính·bảo mật (X2), dịch vụ·truyền thông (X3) |

## 🧑‍🏫 Gửi giảng viên

Trang web là giáo trình để đọc một mình nên không định sẵn giờ học. Ở [hướng dẫn bộ slide bài giảng](https://adminmrobo.github.io/deep_learning_class_lab/lecture_kit.vi.html), bạn chọn tuần, thời lượng (50~180 phút), tỉ lệ thực hành, đối tượng và định dạng muốn làm, rồi nhận được hướng dẫn làm slide (markdown) đúng với thời gian đó. Gồm số slide, lịch thời gian theo từng phần, nội dung từng slide và ghi chú người thuyết trình, cùng bảng tiến trình thực hành. Dù thời gian ngắn cũng không bỏ slide công thức ↔ mã.

## 💻 Chạy mã (Colab)

Tải notebook trong thư mục `notebooks/` (ví dụ `w01_perceptron.ipynb`) lên [Colab](https://colab.research.google.com/) và chạy từ trên xuống. Dữ liệu được đọc trực tiếp từ GitHub. Kết quả phải ra các số giống hộp 'Kết quả chạy' của trang.

## 📊 Dữ liệu

| Tệp | Nội dung |
|---|---|
| `data/fish_market_full.csv` | 159 con cá 7 loài — loài, khối lượng (g), ba kích thước dài (cm), cao (cm), rộng (cm). Nguồn: [ml_project_lab](https://github.com/adminmrobo/ml_project_lab) |
| `data/airline_passengers.csv` | Số hành khách quốc tế theo tháng 1949~1960 (nghìn người). Dùng ở tuần 11 |

## 📁 Thư mục

```
index.html                  처음 화면 (프롤로그 · 식구 · 두뇌 조립 현황 · 15주 지도)
w01_why_deep_learning.html  1주
w02_mlp_backprop.html       2주
w03_tensor_framework.html   3주
w04_gradient_descent.html   4주
w05_optimizer_regularization.html   5주
w06_convolution.html   6주
w07_lenet5.html   7주
w08_midterm_boss.html   8주 중간 보스
answers.html   8주 교수용 정답·배점
w09_cnn_family_transfer.html   9주
w10_autoencoder_gan.html   10주
w11_rnn_lstm_gru.html   11주
w12_pytorch_text_seq2seq.html   12주
w13_transformer.html   13주
w14_gpt_chatgpt.html   14주
w15_final_boss.html    15주 기말
answers_final.html     기말 정답·배점(교수용)
lecture_kit.html            강의 슬라이드 지침서 만들기 (강의 시간 선택)
notebooks/                  주차별 실습 노트북 (실행 결과 포함)
data/                       공통 데이터
assets/avatar/              캐릭터 표정 그림
assets/img/                 공유 미리보기 등
src/                        빌드 코드 (build.py · page_*.py · code_w*.py · engine_w*.js · brain.js · style.css · items.py)
IMG_PROMPTS.md              그림 요청 지시문
```

Tạo lại: `cd src && python3 make_nb.py 01 && python3 build.py`

## 📄 Giấy phép · ghi nguồn

Văn bản và mã theo [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/deed.en). Tranh nhân vật (Tiến sĩ, trợ lý Haru, Nhà nghiên cứu Ruồi giấm, AbaBot, thực tập sinh Sia·Moa, X1·X2·X3) không được tái sử dụng khi chưa có sự cho phép của tác giả.

Ví dụ ghi nguồn: 「Haru bot 2 · Phần bộ não — Giáo trình học sâu tuần 15」, Ahn Sangsun (M-Robo), https://adminmrobo.github.io/deep_learning_class_lab/index.vi.html , CC BY-NC 4.0

---

<a id="ru"></a>

**[한국어](#ko) · [English](#en) · [中文](#zh) · [日本語](#ja) · [Oʻzbekcha](#uz) · [Русский](#ru) · [Tiếng Việt](#vi)**

---

<a id="ko"></a>

# Хару-2 · мозг — базовый учебник по глубокому обучению, 15 недель

Исследователь-дрозофила и АбаБот сошли с ума. Они хотят создать мозг виртуального человека **Хару-2** по образцу ассистента Хару. Хару в панике, Доктор говорит «это тема для исследования» и блестит глазами. Стажёрки Сия и Моа в восторге, что у них появился старший коллега Хару, а силуэты X1, X2 и X3 растроганы новыми NPC с лицами.

Эта книга — интерактивный веб-учебник: за 15 недель шаг за шагом собираем этот мозг, от **одного нейрона до GPT**, и учим глубокое обучение с нуля. Ничего устанавливать не нужно: нажимаете кнопки в браузере, и рисунки и числа меняются вместе.

- **Открыть** https://adminmrobo.github.io/deep_learning_class_lab/index.ru.html
- **Предыдущая часть** [Хару-1 · официальный гид по свойствам ИИ-агентов](https://adminmrobo.github.io/agentic_ai_crash_guide/)
- **Автор** Ан Сансон (генеральный директор M-Robo) · [О себе](https://adminmrobo.github.io/who_am_i/who_am_i.html) · [www.ahnboat.xyz](https://www.ahnboat.xyz)
- **Лицензия** тексты и код CC BY-NC 4.0 (кроме изображений персонажей)

## Языки

Эту серию можно читать на корейском оригинале и на шести иностранных переводах.

- Как выбрать: в верхнем меню выберите поле 🌐 Язык или баннер 🌐 в правом нижнем углу. Выбранный язык запоминается в браузере.
- Автоматический переход: при первом заходе на корейскую страницу, если язык браузера поддерживается, вас перенаправит на перевод. Если вы открыли адрес перевода, он откроется как есть.
- Чтобы сразу открыть нужный язык, добавьте в конец адреса что-то вроде `?lang=en`.
- Файлы переводов называются `имя.код_языка.html`.

<!-- i18n:langtable -->
| Языки | Имя файла | Открыть |
|---|---|---|
| 한국어 | `index.html` | [Открыть](https://adminmrobo.github.io/deep_learning_class_lab/index.html) |
| English | `index.en.html` | [Открыть](https://adminmrobo.github.io/deep_learning_class_lab/index.en.html) |
| 中文 | `index.zh.html` | [Открыть](https://adminmrobo.github.io/deep_learning_class_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Открыть](https://adminmrobo.github.io/deep_learning_class_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Открыть](https://adminmrobo.github.io/deep_learning_class_lab/index.uz.html) |
| Русский | `index.ru.html` | [Открыть](https://adminmrobo.github.io/deep_learning_class_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Открыть](https://adminmrobo.github.io/deep_learning_class_lab/index.vi.html) |
<!-- /i18n:langtable -->

## 🚀 Быстрый старт

1. Начните с [главной страницы](https://adminmrobo.github.io/deep_learning_class_lab/index.ru.html) и прочитайте пролог.
2. Затем перейдите к [Неделя 1 · Зачем глубокое обучение](https://adminmrobo.github.io/deep_learning_class_lab/w01_why_deep_learning.ru.html). Если времени мало, достаточно пройти **короткий путь** в самом верху.
3. Каждая неделя заканчивается викториной. Правильный ответ ставит на Хару-2 деталь мозга, и паника Хару снижается.

## Правило этой книги — формула ↔ код

На каждом шаге есть **таблица соответствия формула ↔ код**. Она показывает, какой символ формулы соответствует какой строке кода, а код дан вместе с результатом, полученным в ноутбуке. Все числа на страницах — результаты запусков.

## 🗺 Оглавление на 15 недель

Первая половина (недели 1–7) — **ощущение: как мы что-то распознаём**; вторая (недели 9–14) — **познание: запоминаем, вспоминаем и говорим ли то, что распознали**. Ограничение предыдущей недели становится вопросом следующей.

| Неделя | Название | Деталь мозга | Статус |
|---|---|---|---|
| 1 | [Зачем глубокое обучение — правила не угадают](w01_why_deep_learning.ru.html) | Зерно первого нейрона | Открыто |
| 2 | [Одной прямой мало — многослойный перцептрон и обратное распространение](w02_mlp_backprop.ru.html) | Плата скрытого слоя | Открыто |
| 3 | [Берём инструмент в руки — тензоры и фреймворки](w03_tensor_framework.ru.html) | Тензорный верстак | Открыто |
| 4 | [Выбираем путь вниз — градиентный спуск, скорость обучения, инициализация](w04_gradient_descent.ru.html) | Регулятор скорости обучения | Открыто |
| 5 | [Запоминать меньше, угадывать лучше — оптимизаторы и регуляризация](w05_optimizer_regularization.ru.html) | Ножницы для обрезки ветвей | Открыто |
| 6 | [Фильтр, который скользит по изображению — свёртка и пулинг](w06_convolution.ru.html) | Фасеточная линза | Открыто |
| 7 | [Первая CNN — LeNet-5](w07_lenet5.ru.html) | Глаз для чтения цифр | Открыто |
| **8** | [**Промежуточный босс — экзамен первого рабочего дня**](w08_midterm_boss.ru.html) (Сия против Моа-Хару) · [Ответы и баллы](answers.ru.html) | — | Открыто |
| 9 | [Берём чужой опыт — семейство CNN и transfer learning](w09_cnn_family_transfer.ru.html) | Альбом опыта | Открыто |
| 10 | [Запоминать через сжатие и вспоминать — автоэнкодеры и GAN](w10_autoencoder_gan.ru.html) | Проектор снов | Открыто |
| 11 | [Помнить и забывать во времени — RNN, LSTM, GRU](w11_rnn_lstm_gru.ru.html) | Записная бумажка с ластиком | Открыто |
| 12 | [Выслушать, понять, потом говорить — PyTorch, текст, encoder-decoder](w12_pytorch_text_seq2seq.ru.html) | Переводческая гарнитура | Открыто |
| 13 | [Уделять внимание там, где нужно — структура трансформера и сборка](w13_transformer.ru.html) | Прожектор внимания | Открыто |
| 14 | [Говорить, предугадывая следующее слово — от GPT до ChatGPT](w14_gpt_chatgpt.ru.html) | Движок диалога | Открыто |
| **15** | [**Финальный босс — один день работы в одиночку**](w15_final_boss.ru.html) (Хару-Сия против Хару-Моа, согласие Хару) · [Ответы и баллы](answers_final.ru.html) | — | Открыто |

## 👥 Сотрудники лаборатории

| Имя | Роль в этой серии |
|---|---|
| Доктор | Больше всех увлечён созданием виртуального Хару. Объясняет понятия, а вердикты выносит по цифрам |
| Ассистент (Хару) | Запаниковала, увидев свою виртуальную копию. Тем не менее сама запускает опыты и помогает разобраться в сложных символах |
| Исследователь-дрозофила | Безумие ① «Сначала один нейрон!» Проверяет на базовой линии и на новых данных, каждую неделю задаёт вопрос на следующую |
| АбаБот | Безумие ② «Сразу самое большое, и всё вместе!» Судья по тестовым неделям |
| Сия · Моа | Стажёрки. Каждая собирает своего Хару — Сию и Моа — и они соревнуются на промежуточном и финальном экзаменах |
| X1 · X2 · X3 | Силуэты-статисты. X1 — сортировочная фабрика морепродуктов, X2 — финансы и безопасность, X3 — сервисы и медиа: заказчики задач на выход на работу |

## 🧑‍🏫 Для преподавателей

Веб-страницы — учебник для самостоятельного чтения, поэтому время занятий не задано. В [руководстве по слайдам](https://adminmrobo.github.io/deep_learning_class_lab/lecture_kit.ru.html) выберите номер недели, длительность занятия (50–180 минут), долю практики, аудиторию и формат — и получите руководство по созданию слайдов (Markdown) под это время. Там есть число слайдов, тайминг по блокам, содержание каждого слайда и заметки докладчика, план практики. Даже при коротком занятии слайды «формула ↔ код» не выпадут.

## 💻 Запуск кода (Colab)

Загрузите ноутбук из папки `notebooks/` (например, `w01_perceptron.ipynb`) в [Colab](https://colab.research.google.com/) и запускайте сверху вниз. Данные читаются прямо с GitHub. Должны получиться те же числа, что в окне «Результат запуска» на странице.

## 📊 Данные

| Файлы | Содержание |
|---|---|
| `data/fish_market_full.csv` | 159 рыб 7 видов — вид, вес (г) и три размера (см): длина, высота, ширина. Источник: [ml_project_lab](https://github.com/adminmrobo/ml_project_lab) |
| `data/airline_passengers.csv` | Помесячное число пассажиров международных рейсов, 1949–1960 (тыс. человек). Используется на 11-й неделе |

## 📁 Папки

```
index.html                  처음 화면 (프롤로그 · 식구 · 두뇌 조립 현황 · 15주 지도)
w01_why_deep_learning.html  1주
w02_mlp_backprop.html       2주
w03_tensor_framework.html   3주
w04_gradient_descent.html   4주
w05_optimizer_regularization.html   5주
w06_convolution.html   6주
w07_lenet5.html   7주
w08_midterm_boss.html   8주 중간 보스
answers.html   8주 교수용 정답·배점
w09_cnn_family_transfer.html   9주
w10_autoencoder_gan.html   10주
w11_rnn_lstm_gru.html   11주
w12_pytorch_text_seq2seq.html   12주
w13_transformer.html   13주
w14_gpt_chatgpt.html   14주
w15_final_boss.html    15주 기말
answers_final.html     기말 정답·배점(교수용)
lecture_kit.html            강의 슬라이드 지침서 만들기 (강의 시간 선택)
notebooks/                  주차별 실습 노트북 (실행 결과 포함)
data/                       공통 데이터
assets/avatar/              캐릭터 표정 그림
assets/img/                 공유 미리보기 등
src/                        빌드 코드 (build.py · page_*.py · code_w*.py · engine_w*.js · brain.js · style.css · items.py)
IMG_PROMPTS.md              그림 요청 지시문
```

Пересборка: `cd src && python3 make_nb.py 01 && python3 build.py`

## 📄 Лицензия · указание источника

Тексты и код — [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/deed.ru). Изображения персонажей (Доктор, ассистент Хару, Исследователь-дрозофила, АбаБот, стажёрки Сия и Моа, X1, X2, X3) нельзя использовать повторно без разрешения правообладателя.

Пример указания источника: «ХАРУ-бот 2 · Часть Мозг — 15-недельное базовое руководство по глубокому обучению», Ahn Sangsun ((ООО) M-Robo), https://adminmrobo.github.io/deep_learning_class_lab/index.ru.html , CC BY-NC 4.0

---

<a id="en"></a>

# Haru 2 · Brain Edition — Week 15 deep learning primer

Fruit Fly Researcher and AbaBot went wild. They say they will build the brain of **Haru 2**, a virtual human modeled on the assistant Haru. Haru panicked, and the Doctor sparkled, saying "this is a research topic." Intern Sia and Moa were excited that a senior Haru would be added, and the silhouettes X1, X2, and X3 were moved by the new NPC with a face.

This book is an interactive web textbook where you assemble that brain over 15 weeks, from **a single neuron to GPT**, and learn deep learning from scratch. Nothing to install: press buttons in the browser and the diagrams and numbers change together.

- **Visit** https://adminmrobo.github.io/deep_learning_class_lab/index.en.html
- **Previous volume** [Haru 1 · AI Agent Official Attribute Guide](https://adminmrobo.github.io/agentic_ai_crash_guide/)
- **Author** Ahn Sangsun (CEO, M-Robo Inc.) · [About](https://adminmrobo.github.io/who_am_i/who_am_i.html) · [www.ahnboat.xyz](https://www.ahnboat.xyz)
- **License** Text and code CC BY-NC 4.0 (character illustrations excluded)

## Language

This series is available in the Korean original and six foreign-language editions.

- How to choose: pick from the 🌐 language selector box in the top menu bar or the 🌐 banner at the bottom right. The chosen language is remembered by the browser.
- Automatic switching: when you first enter a Korean page, if your browser language is a supported one, you are moved to that language's edition. Opening a translated address opens it as is.
- Appending `?lang=en` to the address opens it directly in that language.
- Language edition files take the form `name.languagecode.html`.

<!-- i18n:langtable -->
| Language | File name | Go directly |
|---|---|---|
| 한국어 | `index.html` | [Go directly](https://adminmrobo.github.io/deep_learning_class_lab/index.html) |
| English | `index.en.html` | [Go directly](https://adminmrobo.github.io/deep_learning_class_lab/index.en.html) |
| 中文 | `index.zh.html` | [Go directly](https://adminmrobo.github.io/deep_learning_class_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Go directly](https://adminmrobo.github.io/deep_learning_class_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Go directly](https://adminmrobo.github.io/deep_learning_class_lab/index.uz.html) |
| Русский | `index.ru.html` | [Go directly](https://adminmrobo.github.io/deep_learning_class_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Go directly](https://adminmrobo.github.io/deep_learning_class_lab/index.vi.html) |
<!-- /i18n:langtable -->

## 🚀 Get started

1. Read the prologue on the [home screen](https://adminmrobo.github.io/deep_learning_class_lab/index.en.html).
2. Go into [Week 1 · Why deep learning](https://adminmrobo.github.io/deep_learning_class_lab/w01_why_deep_learning.en.html). If you're busy, just follow the **quick path** at the top.
3. Each week, solving the quiz at the end attaches a brain part to Haru 2 and lowers Haru's panic gauge.

## This book's promise — equation ↔ code

Every step has an **equation ↔ code correspondence table**. It pairs each symbol in the formula with the line number in the code, and the code is shown alongside the results actually run on the laptop. Every number on the page is an execution result.

## 🗺 15-week table of contents

The first half (Weeks 1–7) is **sensation — how we recognize**, and the second half (Weeks 9–14) is **cognition — whether we remember, recall, and speak with what we recognized**. A limit of the previous week becomes the question of the next.

| Week | Title | Brain part | Status |
|---|---|---|---|
| 1 | [Why deep learning — rules can't get it right](w01_why_deep_learning.en.html) | First neuron seed | Open |
| 2 | [One line isn't enough — multilayer perceptron and backpropagation](w02_mlp_backprop.en.html) | Hidden-layer circuit board | Open |
| 3 | [Get the tools in hand — tensors and frameworks](w03_tensor_framework.en.html) | Tensor workbench | Open |
| 4 | [Choose the way down — gradient descent, learning rate, initialization](w04_gradient_descent.en.html) | Learning-rate dial | Open |
| 5 | [Memorize less, hit more — optimizers and regularization](w05_optimizer_regularization.en.html) | Pruning shears | Open |
| 6 | [Scanning filters — convolution and pooling](w06_convolution.en.html) | Compound eye lens | Open |
| 7 | [First CNN — LeNet-5](w07_lenet5.en.html) | digit-reading eye chip | Open |
| **8** | [**Midterm boss — first day of work exam**](w08_midterm_boss.en.html) (Sia's version vs Moa's version Haru) · [Answers and scoring](answers.en.html) | — | Open |
| 9 | [Borrowing experience — CNN lineage and transfer learning](w09_cnn_family_transfer.en.html) | Experience album | Open |
| 10 | [Remember and recall by summarizing — autoencoders and GANs](w10_autoencoder_gan.en.html) | Dream projector | Open |
| 11 | [Remember and forget over time — RNN, LSTM, GRU](w11_rnn_lstm_gru.en.html) | Time notepad and eraser | Open |
| 12 | [Listen, understand, then speak — PyTorch, text, encoder-decoder](w12_pytorch_text_seq2seq.en.html) | Interpreter headset | Open |
| 13 | [Pay attention where needed — transformer structure and assembly](w13_transformer.en.html) | Attention spotlight | Open |
| 14 | [Converse by anticipating the next word — from GPT to ChatGPT](w14_gpt_chatgpt.en.html) | Conversation engine | Open |
| **15** | [**Final boss — working a day alone**](w15_final_boss.en.html) (Sia's version vs Moa's version Haru, Haru's consent) · [Answers and scoring](answers_final.en.html) | — | Open |

## 👥 Lab members

| Name | In this series |
|---|---|
| Doctor | Most interested in making a virtual Haru. Explains concepts and judges with numbers |
| Assistant (Haru) | Panics at being modeled as a virtual human. Still runs experiments herself and asks about hard symbols on everyone's behalf |
| Fruit Fly Researcher | Wild ① "Start from a single neuron!" Checks with baselines and unseen data, asks next week's question each week |
| AbaBot | Wild ② "Biggest, all at once!" Chief of the evaluation panel in exam weeks |
| Sia · Moa | Interns. Each assembles a Haru of Sia's version or Moa's version and they compete in the midterm and final |
| X1 · X2 · X3 | Silhouette extras. Clients for the first-day-of-work missions at a fish auction selection plant (X1), finance and security (X2), and service and media (X3) |

## 🧑‍🏫 To instructors

The web pages are textbooks for solo reading, so no class time is set. Choose the week, lesson length (50–180 minutes), practice ratio, audience, and output format on the [lecture slide guide](https://adminmrobo.github.io/deep_learning_class_lab/lecture_kit.en.html), and it will produce a slide-making guide (Markdown) fitted to that time. It includes the number of slides, a timetable by section, content and presenter notes for each slide, and a practice progression chart; even when time is short, equation ↔ code slides are not dropped.

## 💻 Running code (Colab)

Upload the notebooks in the `notebooks/` folder (e.g., `w01_perceptron.ipynb`) to [Colab](https://colab.research.google.com/) and run them from the top. Data is read directly from GitHub. The same numbers as the 'execution result' box on the page should appear.

## 📊 Data

| Files | Content |
|---|---|
| `data/fish_market_full.csv` | 159 fish of 7 species — species, weight (g), three lengths (cm), height (cm), width (cm). Source: [ml_project_lab](https://github.com/adminmrobo/ml_project_lab) |
| `data/airline_passengers.csv` | Monthly international airline passenger counts from 1949–1960 (thousands). Used in Week 11 |

## 📁 Folders

```
index.html                  처음 화면 (프롤로그 · 식구 · 두뇌 조립 현황 · 15주 지도)
w01_why_deep_learning.html  1주
w02_mlp_backprop.html       2주
w03_tensor_framework.html   3주
w04_gradient_descent.html   4주
w05_optimizer_regularization.html   5주
w06_convolution.html   6주
w07_lenet5.html   7주
w08_midterm_boss.html   8주 중간 보스
answers.html   8주 교수용 정답·배점
w09_cnn_family_transfer.html   9주
w10_autoencoder_gan.html   10주
w11_rnn_lstm_gru.html   11주
w12_pytorch_text_seq2seq.html   12주
w13_transformer.html   13주
w14_gpt_chatgpt.html   14주
w15_final_boss.html    15주 기말
answers_final.html     기말 정답·배점(교수용)
lecture_kit.html            강의 슬라이드 지침서 만들기 (강의 시간 선택)
notebooks/                  주차별 실습 노트북 (실행 결과 포함)
data/                       공통 데이터
assets/avatar/              캐릭터 표정 그림
assets/img/                 공유 미리보기 등
src/                        빌드 코드 (build.py · page_*.py · code_w*.py · engine_w*.js · brain.js · style.css · items.py)
IMG_PROMPTS.md              그림 요청 지시문
```

To rebuild: `cd src && python3 make_nb.py 01 && python3 build.py`

## 📄 License · attribution

Text and code are [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/deed.ru). The character illustrations (Doctor, Assistant Haru, Fruit Fly Researcher, AbaBot, Interns Sia and Moa, X1·X2·X3) may not be reused without permission from the copyright holder.

Attribution example: 「Haru Bot 2 · Brain Edition — 15-Week Deep Learning Basics」, Ahn Sangsun ((Ltd.) M-Robo), https://adminmrobo.github.io/deep_learning_class_lab/index.en.html , CC BY-NC 4.0

---

<a id="zh"></a>

# 哈鲁Bot 2 · 大脑篇 — 15周深度学习基础教材

果蝇研究员和算盘宝发狂了。他们说要为模仿助手 Haru 的 **Haru2** 造一个大脑。Haru 陷入恐慌，博士则两眼放光地说“这是研究课题”。实习生西娅、茉雅为多了一位 Haru 前辈而兴奋，剪影 X1、X2、X3 则为有脸的新 NPC 感动。

本书带你用 15 周时间，从**一个神经元到 GPT**，一步步组装这个大脑，从零学习深度学习的交互式网页教材。无需安装，在浏览器里点按钮，图形和数字会一起变化。

- **访问** https://adminmrobo.github.io/deep_learning_class_lab/index.zh.html
- **前篇** [Haru1 · AI 代理官方属性指南](https://adminmrobo.github.io/agentic_ai_crash_guide/)
- **作者** Ahn Sangsun（(株)M-Robo CEO） · [简介](https://adminmrobo.github.io/who_am_i/who_am_i.html) · [www.ahnboat.xyz](https://www.ahnboat.xyz)
- **许可** 文字与代码 CC BY-NC 4.0（不含角色插画）

## 语言

本系列提供韩文原版和6个外文译本。

- 选择方法：在页面最上方菜单的 🌐 语言选择框，或右下角 🌐 横幅中选择。所选语言会记存在浏览器中。
- 自动切换：首次访问韩文页面时，如果浏览器语言是支持的语言，会自动切换到该语言版本。通过译本地址访问则直接打开。
- 在网址末尾加上 `?lang=en` 之类即可直接以该语言打开。
- 语言版文件名格式为 `名称.语言代码.html`。

<!-- i18n:langtable -->
| 语言 | 文件名 | 直接打开 |
|---|---|---|
| 한국어 | `index.html` | [直接打开](https://adminmrobo.github.io/deep_learning_class_lab/index.html) |
| English | `index.en.html` | [直接打开](https://adminmrobo.github.io/deep_learning_class_lab/index.en.html) |
| 中文 | `index.zh.html` | [直接打开](https://adminmrobo.github.io/deep_learning_class_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [直接打开](https://adminmrobo.github.io/deep_learning_class_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [直接打开](https://adminmrobo.github.io/deep_learning_class_lab/index.uz.html) |
| Русский | `index.ru.html` | [直接打开](https://adminmrobo.github.io/deep_learning_class_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [直接打开](https://adminmrobo.github.io/deep_learning_class_lab/index.vi.html) |
<!-- /i18n:langtable -->

## 🚀 立即开始

1. 从 [首页](https://adminmrobo.github.io/deep_learning_class_lab/index.zh.html) 阅读序言。
2. 进入 [第1周 · 为什么是深度学习](https://adminmrobo.github.io/deep_learning_class_lab/w01_why_deep_learning.zh.html)。时间紧的话，只跟着最上方的 **快速路线** 走也可以。
3. 每周末尾答对测验，Haru2 就会装上一个大脑零件，Haru 的恐慌槽也会下降。

## 本书的约定 — 公式 ↔ 代码

每个步骤都有 **公式 ↔ 代码对照表**：把公式中的每个符号对应到代码的第几行，并附上在笔记本中实际运行的结果。页面上的数字全部都是运行结果。

## 🗺 15周目录

前半（第1~7周）是 **感觉——如何辨认**，后半（第9~14周）是 **认知——如何记住、回忆并表达所辨认的内容**。前一周的局限成为下一周的问题。

| 周 | 标题 | 大脑零件 | 状态 |
|---|---|---|---|
| 1 | [为什么是深度学习 — 规则算不出来](w01_why_deep_learning.zh.html) | 第一个神经元种子 | 公开 |
| 2 | [一条直线不够 — 多层感知机与反向传播](w02_mlp_backprop.zh.html) | 隐藏层电路板 | 公开 |
| 3 | [把工具握在手中 — 张量与框架](w03_tensor_framework.zh.html) | 张量工作台 | 公开 |
| 4 | [选择下降的路 — 梯度下降、学习率与初始化](w04_gradient_descent.zh.html) | 学习速度旋钮 | 公开 |
| 5 | [少背多对 — 优化器与正则化](w05_optimizer_regularization.zh.html) | 剪枝剪刀 | 公开 |
| 6 | [扫视的滤镜 — 卷积与池化](w06_convolution.zh.html) | 复眼镜头 | 公开 |
| 7 | [第一个 CNN — LeNet-5](w07_lenet5.zh.html) | 数字识别眼芯片 | 公开 |
| **8** | [**期中 Boss — 第一次上班考试**](w08_midterm_boss.zh.html)（西娅版 vs 茉雅版 Haru） · [答案·评分](answers.zh.html) | — | 公开 |
| 9 | [借用经验 — CNN 家族与迁移学习](w09_cnn_family_transfer.zh.html) | 经验相册 | 公开 |
| 10 | [概括后记住并回忆 — 自编码器与 GAN](w10_autoencoder_gan.zh.html) | 梦境投影仪 | 公开 |
| 11 | [在时间中记住与遗忘 — RNN·LSTM·GRU](w11_rnn_lstm_gru.zh.html) | 时间备忘录与橡皮擦 | 公开 |
| 12 | [听懂之后再说 — PyTorch、文本与编码器-解码器](w12_pytorch_text_seq2seq.zh.html) | 同声传译耳机 | 公开 |
| 13 | [在需要之处集中注意 — Transformer 结构与组装](w13_transformer.zh.html) | 注意力聚光灯 | 公开 |
| 14 | [边预测下一句边对话 — 从 GPT 到 ChatGPT](w14_gpt_chatgpt.zh.html) | 对话引擎 | 公开 |
| **15** | [**最终 Boss — 独自完成一天的工作**](w15_final_boss.zh.html)（西娅版 vs 茉雅版 Haru，Haru 的同意） · [答案·评分](answers_final.zh.html) | — | 公开 |

## 👥 实验室成员

| 名字 | 在本系列中 |
|---|---|
| 博士 | 对打造虚拟 Haru 最感兴趣。讲解概念，判定用数字 |
| 助手（哈鲁） | 因为自己被模仿成虚拟人而恐慌。但仍亲自运行实验，代为询问难懂的符号 |
| 果蝇研究员 | 发狂 ①“先从一个神经元开始！”用基准线和未见过的数据确认，每周提出下一周的问题 |
| 算盘宝 | 发狂 ②“要最大，一次到位！”测验周的评审团长 |
| 西娅 · 茉雅 | 实习生。各自组装西娅版、茉雅版 Haru，在期中期末对决 |
| X1 · X2 · X3 | 剪影群众演员。鱼市分拣工厂（X1）、金融安全（X2）、服务媒体（X3）的上班任务委托人 |

## 🧑‍🏫 致授课教师

网页是供独自阅读的教材，因此没有设定上课时间。在 [讲义幻灯片指南](https://adminmrobo.github.io/deep_learning_class_lab/lecture_kit.zh.html) 中选择周次、授课时长（50~180 分钟）、实践比例、听众和输出格式，即可生成按该时长定制的幻灯片制作指南（Markdown）。包含幻灯片数量、各部分时间表、每张幻灯片的内容与讲者备注、实践进度表；即使时间很短，公式 ↔ 代码幻灯片也不会省略。

## 💻 运行代码（Colab）

把 `notebooks/` 文件夹中的笔记本（例如 `w01_perceptron.ipynb`）上传到 [Colab](https://colab.research.google.com/)，从上到下运行即可。数据直接从 GitHub 读取。应得到与页面“运行结果”框中相同的数字。

## 📊 数据

| 文件 | 内容 |
|---|---|
| `data/fish_market_full.csv` | 7 种鱼 159 条 — 种类、重量(g)、三种长度(cm)、高度(cm)、宽度(cm)。出处：[ml_project_lab](https://github.com/adminmrobo/ml_project_lab) |
| `data/airline_passengers.csv` | 1949~1960 年每月国际航线乘客数（千人）。第11周使用 |

## 📁 文件夹

```
index.html                  처음 화면 (프롤로그 · 식구 · 두뇌 조립 현황 · 15주 지도)
w01_why_deep_learning.html  1주
w02_mlp_backprop.html       2주
w03_tensor_framework.html   3주
w04_gradient_descent.html   4주
w05_optimizer_regularization.html   5주
w06_convolution.html   6주
w07_lenet5.html   7주
w08_midterm_boss.html   8주 중간 보스
answers.html   8주 교수용 정답·배점
w09_cnn_family_transfer.html   9주
w10_autoencoder_gan.html   10주
w11_rnn_lstm_gru.html   11주
w12_pytorch_text_seq2seq.html   12주
w13_transformer.html   13주
w14_gpt_chatgpt.html   14주
w15_final_boss.html    15주 기말
answers_final.html     기말 정답·배점(교수용)
lecture_kit.html            강의 슬라이드 지침서 만들기 (강의 시간 선택)
notebooks/                  주차별 실습 노트북 (실행 결과 포함)
data/                       공통 데이터
assets/avatar/              캐릭터 표정 그림
assets/img/                 공유 미리보기 등
src/                        빌드 코드 (build.py · page_*.py · code_w*.py · engine_w*.js · brain.js · style.css · items.py)
IMG_PROMPTS.md              그림 요청 지시문
```

重新生成：`cd src && python3 make_nb.py 01 && python3 build.py`

## 📄 许可 · 署名

文字与代码遵循 [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/deed.ru)。角色插画（博士、助手 Haru、果蝇研究员、算盘宝、实习生西娅·茉雅、X1·X2·X3）未经版权人许可不得再利用。

来源标注示例：「Haru Bot 2 · 大脑篇 — 15周深度学习入门书」，Ahn Sangsun（M-Robo 有限公司），https://adminmrobo.github.io/deep_learning_class_lab/index.zh.html ，CC BY-NC 4.0

---

<a id="ja"></a>

# ハル2 · 脳編 — 15週 ディープラーニング基本書

ショウジョウバエ研究員と主算ボットが暴走しました。助手ハルをまねた仮想人間 **ハル2** の脳を作るというのです。ハルはパニックに陥り、博士は「これは研究テーマだ」と目を輝かせています。インターンのシア・モアはハル先輩がもう一人増えると喜び、シルエットのX1・X2・X3は顔のある新しいNPCに感動しました。

この本はその脳を **ニューロン一つからGPTまで** 15週かけて組み立て、ディープラーニングを一から学ぶインタラクティブなウェブ教材です。インストールは不要で、ブラウザでボタンを押すと図と数字が一緒に変わります。

- **閲覧** https://adminmrobo.github.io/deep_learning_class_lab/index.ja.html
- **前編** [ハル1 · AIエージェント公式属性ガイド](https://adminmrobo.github.io/agentic_ai_crash_guide/)
- **著者** Ahn Sangsun（(株)M-Robo 代表） · [紹介](https://adminmrobo.github.io/who_am_i/who_am_i.html) · [www.ahnboat.xyz](https://www.ahnboat.xyz)
- **ライセンス** 文章とコードは CC BY-NC 4.0（キャラクターの絵を除く）

## 言語

このシリーズは韓国語の原本と外国語版6つで見ることができます。

- 選び方: 画面最上部のメニューの 🌐 言語選択ボックス、または右下の 🌐 バナーから選びます。選んだ言語はブラウザに記憶されます。
- 自動切り替え: 韓国語ページに初めて入ると、ブラウザの言語が対応言語の場合にその言語版へ移ります。翻訳版のアドレスで入った場合はそのまま開きます。
- アドレスの末尾に `?lang=en` のように付けると、その言語ですぐ開きます。
- 言語版のファイルは `名前.言語コード.html` の形です。

<!-- i18n:langtable -->
| 言語 | ファイル名 | すぐ見る |
|---|---|---|
| 한국어 | `index.html` | [すぐ見る](https://adminmrobo.github.io/deep_learning_class_lab/index.html) |
| English | `index.en.html` | [すぐ見る](https://adminmrobo.github.io/deep_learning_class_lab/index.en.html) |
| 中文 | `index.zh.html` | [すぐ見る](https://adminmrobo.github.io/deep_learning_class_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [すぐ見る](https://adminmrobo.github.io/deep_learning_class_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [すぐ見る](https://adminmrobo.github.io/deep_learning_class_lab/index.uz.html) |
| Русский | `index.ru.html` | [すぐ見る](https://adminmrobo.github.io/deep_learning_class_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [すぐ見る](https://adminmrobo.github.io/deep_learning_class_lab/index.vi.html) |
<!-- /i18n:langtable -->

## 🚀 すぐに始める

1. [最初の画面](https://adminmrobo.github.io/deep_learning_class_lab/index.ja.html)でプロローグを読みます。
2. [1週 · なぜディープラーニングか](https://adminmrobo.github.io/deep_learning_class_lab/w01_why_deep_learning.ja.html)に進みます。忙しければ、いちばん上の **近道** だけをたどってもかまいません。
3. 各週の終わりのクイズに正解すると、ハル2に脳の部品が取り付けられ、ハルのパニックゲージが下がります。

## この本の約束 — 式 ↔ コード

どのステップにも **式 ↔ コードの対応表** があります。数式の記号一つがコードの何行目に対応するかを結びつけて示し、そのコードはノートで実際に実行した結果とともに置いてあります。ページの数字はすべて実行結果です。

## 🗺 15週の目次

前半（1〜7週）は **感覚 — どうやって見分けるか**、後半（9〜14週）は **認知 — 見分けたものを覚え、思い出し、話すか** です。前の週の限界が次の週の問いになります。

| 週 | タイトル | 脳の部品 | 状態 |
|---|---|---|---|
| 1 | [なぜディープラーニングか — 規則では当てられない](w01_why_deep_learning.ja.html) | 最初のニューロンの種 | 公開 |
| 2 | [直線一本では足りない — 多層パーセプトロンと誤差逆伝播法](w02_mlp_backprop.ja.html) | 隠れ層の回路板 | 公開 |
| 3 | [道具を手にする — テンソルとフレームワーク](w03_tensor_framework.ja.html) | テンソルの作業台 | 公開 |
| 4 | [下る道を選ぶ — 勾配降下法・学習率・初期化](w04_gradient_descent.ja.html) | 学習速度のダイヤル | 公開 |
| 5 | [丸暗記せず、より当てる — オプティマイザと正則化](w05_optimizer_regularization.ja.html) | 枝刈りのハサミ | 公開 |
| 6 | [走査するフィルタ — 畳み込みとプーリング](w06_convolution.ja.html) | 複眼レンズ | 公開 |
| 7 | [最初のCNN — LeNet-5](w07_lenet5.ja.html) | 数字を読む目のチップ | 公開 |
| **8** | [**中間ボス — 初出勤の試験**](w08_midterm_boss.ja.html)（シア版 vs モア版のハル） · [正解・配点](answers.ja.html) | — | 公開 |
| 9 | [経験を借りる — CNNの系譜と転移学習](w09_cnn_family_transfer.ja.html) | 経験のアルバム | 公開 |
| 10 | [要約して覚え、思い出す — オートエンコーダとGAN](w10_autoencoder_gan.ja.html) | 夢のプロジェクター | 公開 |
| 11 | [時間の中で覚え、忘れる — RNN・LSTM・GRU](w11_rnn_lstm_gru.ja.html) | 時間メモ帳と消しゴム | 公開 |
| 12 | 聞いて理解してから話す — PyTorch・テキスト・エンコーダ-デコーダ](w12_pytorch_text_seq2seq.ja.html) | 通訳ヘッドセット | 公開 |
| 13 | 必要なところに注意を向ける — Transformerの構造と組み立て](w13_transformer.ja.html) | 注意のスポットライト | 公開 |
| 14 | 次の言葉を予想しながら会話する — GPTからChatGPTまで](w14_gpt_chatgpt.ja.html) | 会話エンジン | 公開 |
| **15** | [**最終ボス — ひとりでハル勤務**](w15_final_boss.ja.html)（シア版 vs モア版のハル、ハルの同意） · [正解・配点](answers_final.ja.html) | — | 公開 |

## 👥 研究室のみなさん

| 名前 | このシリーズでの役割 |
|---|---|
| 博士 | 仮想のハルを作ることに誰より関心。概念を解き、判定は数字で |
| 助手（ハル） | 自分をまねた仮想人間にパニック。それでも実験を自分で回し、難しい記号を代わりに尋ねる |
| ショウジョウバエ研究員 | 暴走① 「ニューロン一つから！」基準線と初めて見るデータで確かめ、毎週次週の問いを出す |
| 主算ボット | 暴走② 「いちばん大きく、一度に！」試験週の評価団長 |
| シア · モア | インターン。それぞれシア版・モア版のハルを組み立て、中間・期末で競う |
| X1 · X2 · X3 | シルエットのエキストラ。魚市場の選別工場（X1）、金融・セキュリティ（X2）、サービス・メディア（X3）の出勤ミションの依頼人 |

## 🧑‍🏫 講義をされる方へ

ウェブページは一人で読む教材なので、授業時間は決めていません。[講義スライド指針書](https://adminmrobo.github.io/deep_learning_class_lab/lecture_kit.ja.html)で週・講義時間（50〜180分）・実習の割合・聴衆・作りたい形式を選ぶと、その時間に合わせたスライド制作指針書（マークダウン）を作ります。スライド数、区間ごとの時間割、スライドごとに入れる内容と発表者ノート、実習の進行表が入っており、時間が短くても式 ↔ コードのスライドは省きません。

## 💻 コードの実行（Colab）

`notebooks/` フォルダのノート（例: `w01_perceptron.ipynb`）を [Colab](https://colab.research.google.com/) に上げ、上から順に実行してください。データはGitHubから直接読みます。ページの「実行結果」の箱と同じ数字が出るはずです。

## 📊 データ

| ファイル | 内容 |
|---|---|
| `data/fish_market_full.csv` | 魚7種159匹 — 種、重さ（g）、長さ三つ（cm）、高さ（cm）、幅（cm）。出典: [ml_project_lab](https://github.com/adminmrobo/ml_project_lab) |
| `data/airline_passengers.csv` | 1949〜1960年の月別国際線旅客数（千人）。11週で使用 |

## 📁 フォルダ

```
index.html                  처음 화면 (프롤로그 · 식구 · 두뇌 조립 현황 · 15주 지도)
w01_why_deep_learning.html  1주
w02_mlp_backprop.html       2주
w03_tensor_framework.html   3주
w04_gradient_descent.html   4주
w05_optimizer_regularization.html   5주
w06_convolution.html   6주
w07_lenet5.html   7주
w08_midterm_boss.html   8주 중간 보스
answers.html   8주 교수용 정답·배점
w09_cnn_family_transfer.html   9주
w10_autoencoder_gan.html   10주
w11_rnn_lstm_gru.html   11주
w12_pytorch_text_seq2seq.html   12주
w13_transformer.html   13주
w14_gpt_chatgpt.html   14주
w15_final_boss.html    15주 기말
answers_final.html     기말 정답·배점(교수용)
lecture_kit.html            강의 슬라이드 지침서 만들기 (강의 시간 선택)
notebooks/                  주차별 실습 노트북 (실행 결과 포함)
data/                       공통 데이터
assets/avatar/              캐릭터 표정 그림
assets/img/                 공유 미리보기 등
src/                        빌드 코드 (build.py · page_*.py · code_w*.py · engine_w*.js · brain.js · style.css · items.py)
IMG_PROMPTS.md              그림 요청 지시문
```

作り直し: `cd src && python3 make_nb.py 01 && python3 build.py`

## 📄 ライセンス · 出典表記

文章とコードは [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/deed.ru) です。キャラクターの絵（博士、助手ハル、ショウジョウバエ研究員、主算ボット、インターンのシア・モア、X1・X2・X3）は著作権者の許可なく再利用できません。

出典の表記例：「ハルボット 2 · 脳編 — 15週 ディープラーニング基本書」、Ahn Sangsun（(株)M-Robo）、https://adminmrobo.github.io/deep_learning_class_lab/index.ja.html 、CC BY-NC 4.0

---

<a id="uz"></a>

# Haru-2 · miya qismi — 15 haftalik chuqur o‘rganish asosiy darsligi

Meva pashshasi tadqiqotchisi va Xisobchi bot jinnilik qilishdi. Yordamchi Haruni andoza qilgan virtual odam **Haru-2** miyasini yasamoqchi bo‘lishdi. Haru vahimaga tushdi, Doktor “bu tadqiqot mavzusi” deb ko‘zlari yonib ketdi. Stajyorlar Sia va Moa Haru opasi yana bitta bo‘lishidan xursand bo‘lishdi, siluet X1, X2, X3 esa yuzli yangi NPC’lardan hayratga tushdi.

Bu kitob o‘sha miyani **bitta neyrondan GPT gacha** 15 hafta davomida yig‘ib, chuqur o‘rganishni noldan o‘rgatadigan interaktiv veb darslikdir. Hech narsa o‘rnatmasdan, brauzerda tugmani bossangiz rasm va raqamlar birga o‘zgaradi.

- **Ko‘rish** https://adminmrobo.github.io/deep_learning_class_lab/index.uz.html
- **Oldingi qism** [Haru-1 · AI agentining rasmiy xususiyatlar qo‘llanmasi](https://adminmrobo.github.io/agentic_ai_crash_guide/)
- **Muallif** Ahn Sangsun ((M-Robo MCHJ rahbari) · [Tanishuv](https://adminmrobo.github.io/who_am_i/who_am_i.html) · [www.ahnboat.xyz](https://www.ahnboat.xyz)
- **Litsenziya** Matn va kod CC BY-NC 4.0 (personaj rasmlari bundan mustasno)

## Til

Bu seriya koreys tilidagi asl nusxasi va 6 ta chet tili tarjimasi bilan o‘qiladi.

- Tanlash: sahifaning eng yuqori menyusidagi 🌐 til tanlash qutisi yoki pastki o‘ng burchakdagi 🌐 bannerdan tanlang. Tanlangan til brauzerda eslab qolinadi.
- Avtomatik o‘tish: koreyscha sahifaga birinchi marta kirganda, brauzer tili qo‘llab-quvvatlanadigan bo‘lsa, o‘sha tildagi nusxaga o‘tkaziladi. Tarjima manzili orqali kirilsa, shu sahifa ochiladi.
- Manzil oxiriga `?lang=en` kabi qo‘shsangiz, o‘sha tilda to‘g‘ridan-to‘g‘ri ochiladi.
- Tilli fayllar `nom.tilkodi.html` ko‘rinishida.

<!-- i18n:langtable -->
| Til | Fayl nomi | To‘g‘ridan-to‘g‘ri ochish |
|---|---|---|
| 한국어 | `index.html` | [Ochish](https://adminmrobo.github.io/deep_learning_class_lab/index.html) |
| English | `index.en.html` | [Ochish](https://adminmrobo.github.io/deep_learning_class_lab/index.en.html) |
| 中文 | `index.zh.html` | [Ochish](https://adminmrobo.github.io/deep_learning_class_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Ochish](https://adminmrobo.github.io/deep_learning_class_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Ochish](https://adminmrobo.github.io/deep_learning_class_lab/index.uz.html) |
| Русский | `index.ru.html` | [Ochish](https://adminmrobo.github.io/deep_learning_class_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Ochish](https://adminmrobo.github.io/deep_learning_class_lab/index.vi.html) |
<!-- /i18n:langtable -->

## 🚀 Darhol boshlash

1. [Bosh sahifada](https://adminmrobo.github.io/deep_learning_class_lab/index.uz.html) kirish qismini o‘qing.
2. [1-hafta · Nega chuqur o‘rganish](https://adminmrobo.github.io/deep_learning_class_lab/w01_why_deep_learning.uz.html) ga kiring. Vaqtingiz kam bo‘lsa, eng yuqoridagi **qisqa yo‘l**ni kuzatishingiz mumkin.
3. Har hafta oxiridagi testga to‘g‘ri javob bersangiz, Haru-2 ga miya qismi o‘rnatiladi va Haruning vahima o‘lchagichi pasayadi.

## Bu kitobning shartnomasi — formula ↔ kod

Har bir bosqichda **formula ↔ kod moslik jadvali** bor. Formuladagi har bir belgi kodning qaysi qatoriga mos kelishini ko‘rsatadi va o‘sha kod noutbukda haqiqatan ishga tushirilgan natija bilan birga beriladi. Sahifadagi raqamlarning hammasi ishga tushirish natijasidir.

## 🗺 15 haftalik mundarija

Birinchi yarmi (1–7-hafta) **sezgi — qanday tanish**, ikkinchi yarmi (9–14-hafta) **idrok — tanilgan narsani eslab qolish, eslash va gapirish** haqida. Oldingi haftaning cheklovi keyingi haftaning savoliga aylanadi.

| Hafta | Sarlavha | Miya qismi | Holat |
|---|---|---|---|
| 1 | [Nega chuqur o‘rganish — qoidalar bilan topib bo‘lmaydi](w01_why_deep_learning.uz.html) | Birinchi neyron urug‘i | Ochiq |
| 2 | [Bitta to‘g‘ri chiziq yetmaydi — ko‘p qatlamli perseptron va teskari tarqalish](w02_mlp_backprop.uz.html) | Yashirin qatlam platasi | Ochiq |
| 3 | [Vositani qo‘lga olish — tenzor va freymvork](w03_tensor_framework.uz.html) | Tenzor ish stoli | Ochiq |
| 4 | [Pastga tushish yo‘lini tanlash — gradiyent tushish, o‘rganish tezligi, initsializatsiya](w04_gradient_descent.uz.html) | O‘rganish tezligi tugmasi | Ochiq |
| 5 | [Kamroq yodlab ko‘proq topish — optimizator va muntazamlashtirish](w05_optimizer_regularization.uz.html) | Shoxlarni kesuvchi qaychi | Ochiq |
| 6 | [Ko‘zdan kechiruvchi filtr — konvolyutsiya va pooling](w06_convolution.uz.html) | Ko‘p ko‘zli linza | Ochiq |
| 7 | [Birinchi CNN — LeNet-5](w07_lenet5.uz.html) | Raqam o‘qiydigan ko‘z chip | Ochiq |
| **8** | [**O‘rta boss — birinchi ish kuni imtihoni**](w08_midterm_boss.uz.html) (Sia varianti vs Moa varianti Haru) · [Javoblar va ball](answers.uz.html) | — | Ochiq |
| 9 | [Tajribani qarz olish — CNN avlodlari va transfer o‘rganish](w09_cnn_family_transfer.uz.html) | Tajriba albomi | Ochiq |
| 10 | [Qisqartirib eslab qolish va eslash — avtoenkoder va GAN](w10_autoencoder_gan.uz.html) | Tush proyektori | Ochiq |
| 11 | [Vaqt ichida eslab qolish va unutish — RNN·LSTM·GRU](w11_rnn_lstm_gru.uz.html) | Vaqt daftari va oʻchirgich | Ochiq |
| 12 | [Eshitib tushunib keyin gapirish — PyTorch, matn, kodlovchi-dekoder](w12_pytorch_text_seq2seq.uz.html) | Tarjima quloqchini | Ochiq |
| 13 | [Kerakli joyga e’tibor qaratish — transformer tuzilishi va yig‘ish](w13_transformer.uz.html) | E’tibor projektori | Ochiq |
| 14 | [Keyingi so‘zni oldindan kutib suhbat — GPTdan ChatGPTgacha](w14_gpt_chatgpt.uz.html) | Suhbat dvigateli | Ochiq |
| **15** | [**Yakuniy boss — Haru bir o‘zi ish kuni**](w15_final_boss.uz.html) (Sia varianti vs Moa varianti Haru, Haruning roziligi) · [Javoblar va ball](answers_final.uz.html) | — | Ochiq |

## 👥 Laboratoriya oila a’zolari

| Ism | Bu seriyada |
|---|---|
| Doktor | Virtual Haru yasashga hammadan ko‘p qiziqadi. Tushunchalarni tushuntiradi, hukmni raqam bilan beradi |
| Yordamchi (Haru) | O‘zini andoza qilgan virtual odamdan vahimaga tushadi. Shunga qaramay tajribalarni o‘zi ishga tushiradi va murakkab belgilarni so‘rab turadi |
| Meva pashshasi tadqiqotchisi | Jinnilik ① “Avval bitta neyron!” Asos va yangi ma’lumot bilan tekshiradi, har hafta keyingi hafta savolini beradi |
| Xisobchi bot | Jinnilik ② “Eng katta, bir zarbada!” Test haftalarining baholash boshlig‘i |
| Sia · Moa | Stajyorlar. Har biri o‘z Sia va Moa Harusini yig‘ib o‘rta va yakuniy imtihonda bellashadi |
| X1 · X2 · X3 | Siluet statistlar. Baliq saralash zavodi (X1), moliya va xavfsizlik (X2), xizmat va media (X3) mijozlari ish kuni topshiriqlarini beradi |

## 🧑‍🏫 Ma’ruzachiga

Veb sahifa mustaqil o‘qiladigan darslik bo‘lgani uchun dars vaqtini belgilamadik. [Ma’ruza slaydi ko‘rsatmasi](https://adminmrobo.github.io/deep_learning_class_lab/lecture_kit.uz.html) sahifasida hafta, ma’ruza vaqti (50–180 daqiqa), amaliyot ulushi, tinglovchilar va yaratiladigan shaklni tanlasangiz, shu vaqtga moslangan slayd tuzish ko‘rsatmasi (markdown) yaratiladi. Slaydlar soni, bosqichlar bo‘yicha vaqt jadvali, har bir slaydga kiradigan mazmun va ma’ruzachi izohlari, amaliyot jadvali bo‘ladi. Vaqt qisqa bo‘lsa ham formula ↔ kod slaydlari olib tashlanmaydi.

## 💻 Kodni ishga tushirish (Colab)

`notebooks/` papkasidagi noutbukni (masalan, `w01_perceptron.ipynb`) [Colab](https://colab.research.google.com/) ga yuklab, tepadan boshlab ishga tushiring. Ma’lumot GitHubdan to‘g‘ridan-to‘g‘ri o‘qiladi. Sahifadagi “Ishga tushirish natijasi” qutisidagi bilan bir xil raqamlar chiqishi kerak.

## 📊 Ma’lumotlar

| Fayllar | Mazmun |
|---|---|
| `data/fish_market_full.csv` | 7 turdagi 159 ta baliq — tur, og‘irlik (g), uzunlik uchta (sm), balandlik (sm), kenglik (sm). Manba: [ml_project_lab](https://github.com/adminmrobo/ml_project_lab) |
| `data/airline_passengers.csv` | 1949–1960 yillardagi oylik xalqaro reys yo‘lovchilari soni (ming kishi). 11-haftada ishlatiladi |

## 📁 Papkalar

```
index.html                  처음 화면 (프롤로그 · 식구 · 두뇌 조립 현황 · 15주 지도)
w01_why_deep_learning.html  1주
w02_mlp_backprop.html       2주
w03_tensor_framework.html   3주
w04_gradient_descent.html   4주
w05_optimizer_regularization.html   5주
w06_convolution.html   6주
w07_lenet5.html   7주
w08_midterm_boss.html   8주 중간 보스
answers.html   8주 교수용 정답·배점
w09_cnn_family_transfer.html   9주
w10_autoencoder_gan.html   10주
w11_rnn_lstm_gru.html   11주
w12_pytorch_text_seq2seq.html   12주
w13_transformer.html   13주
w14_gpt_chatgpt.html   14주
w15_final_boss.html    15주 기말
answers_final.html     기말 정답·배점(교수용)
lecture_kit.html            강의 슬라이드 지침서 만들기 (강의 시간 선택)
notebooks/                  주차별 실습 노트북 (실행 결과 포함)
data/                       공통 데이터
assets/avatar/              캐릭터 표정 그림
assets/img/                 공유 미리보기 등
src/                        빌드 코드 (build.py · page_*.py · code_w*.py · engine_w*.js · brain.js · style.css · items.py)
IMG_PROMPTS.md              그림 요청 지시문
```

Qayta yaratish: `cd src && python3 make_nb.py 01 && python3 build.py`

## 📄 Litsenziya · manba ko‘rsatish

Matn va kod [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/deed.ru) asosida. Personaj rasmlari (Doktor, Yordamchi Haru, Meva pashshasi tadqiqotchisi, Xisobchi bot, stajyorlar Sia va Moa, X1·X2·X3) mualliflik huquqi egasining ruxsatisiz qayta ishlatilishi mumkin emas.

Manba koʻrsatish namunasi: «HaruBot 2 · Miya qismi — 15 haftalik chuqur oʻrganish asosiy qoʻllanma», Ahn Sangsun ((Ltd.) M-Robo), https://adminmrobo.github.io/deep_learning_class_lab/index.uz.html , CC BY-NC 4.0

---

<a id="ru"></a>

# Хару-2 · мозг — базовый учебник по глубокому обучению, 15 недель

Исследователь-дрозофила и АбаБот сошли с ума. Они хотят создать мозг виртуального человека **Хару-2** по образцу ассистента Хару. Хару в панике, Доктор говорит «это тема для исследования» и блестит глазами. Стажёрки Сия и Моа в восторге, что у них появился старший коллега Хару, а силуэты X1, X2 и X3 растроганы новыми NPC с лицами.

Эта книга — интерактивный веб-учебник: за 15 недель шаг за шагом собираем этот мозг, от **одного нейрона до GPT**, и учим глубокое обучение с нуля. Ничего устанавливать не нужно: нажимаете кнопки в браузере, и рисунки и числа меняются вместе.

- **Открыть** https://adminmrobo.github.io/deep_learning_class_lab/index.ru.html
- **Предыдущая часть** [Хару-1 · официальный гид по свойствам ИИ-агентов](https://adminmrobo.github.io/agentic_ai_crash_guide/)
- **Автор** Ан Сансон (генеральный директор M-Robo) · [О себе](https://adminmrobo.github.io/who_am_i/who_am_i.html) · [www.ahnboat.xyz](https://www.ahnboat.xyz)
- **Лицензия** тексты и код CC BY-NC 4.0 (кроме изображений персонажей)

## Языки

Эту серию можно читать на корейском оригинале и на шести иностранных переводах.

- Как выбрать: в верхнем меню выберите поле 🌐 Язык или баннер 🌐 в правом нижнем углу. Выбранный язык запоминается в браузере.
- Автоматический переход: при первом заходе на корейскую страницу, если язык браузера поддерживается, вас перенаправит на перевод. Если вы открыли адрес перевода, он откроется как есть.
- Чтобы сразу открыть нужный язык, добавьте в конец адреса что-то вроде `?lang=en`.
- Файлы переводов называются `имя.код_языка.html`.

<!-- i18n:langtable -->
| Языки | Имя файла | Открыть |
|---|---|---|
| 한국어 | `index.html` | [Открыть](https://adminmrobo.github.io/deep_learning_class_lab/index.html) |
| English | `index.en.html` | [Открыть](https://adminmrobo.github.io/deep_learning_class_lab/index.en.html) |
| 中文 | `index.zh.html` | [Открыть](https://adminmrobo.github.io/deep_learning_class_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Открыть](https://adminmrobo.github.io/deep_learning_class_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Открыть](https://adminmrobo.github.io/deep_learning_class_lab/index.uz.html) |
| Русский | `index.ru.html` | [Открыть](https://adminmrobo.github.io/deep_learning_class_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Открыть](https://adminmrobo.github.io/deep_learning_class_lab/index.vi.html) |
<!-- /i18n:langtable -->

## 🚀 Быстрый старт

1. Начните с [главной страницы](https://adminmrobo.github.io/deep_learning_class_lab/index.ru.html) и прочитайте пролог.
2. Затем перейдите к [Неделя 1 · Зачем глубокое обучение](https://adminmrobo.github.io/deep_learning_class_lab/w01_why_deep_learning.ru.html). Если времени мало, достаточно пройти **короткий путь** в самом верху.
3. Каждая неделя заканчивается викториной. Правильный ответ ставит на Хару-2 деталь мозга, и паника Хару снижается.

## Правило этой книги — формула ↔ код

На каждом шаге есть **таблица соответствия формула ↔ код**. Она показывает, какой символ формулы соответствует какой строке кода, а код дан вместе с результатом, полученным в ноутбуке. Все числа на страницах — результаты запусков.

## 🗺 Оглавление на 15 недель

Первая половина (недели 1–7) — **ощущение: как мы что-то распознаём**; вторая (недели 9–14) — **познание: запоминаем, вспоминаем и говорим ли то, что распознали**. Ограничение предыдущей недели становится вопросом следующей.

| Неделя | Название | Деталь мозга | Статус |
|---|---|---|---|
| 1 | [Зачем глубокое обучение — правила не угадают](w01_why_deep_learning.ru.html) | Зерно первого нейрона | Открыто |
| 2 | [Одной прямой мало — многослойный перцептрон и обратное распространение](w02_mlp_backprop.ru.html) | Плата скрытого слоя | Открыто |
| 3 | [Берём инструмент в руки — тензоры и фреймворки](w03_tensor_framework.ru.html) | Тензорный верстак | Открыто |
| 4 | [Выбираем путь вниз — градиентный спуск, скорость обучения, инициализация](w04_gradient_descent.ru.html) | Регулятор скорости обучения | Открыто |
| 5 | [Запоминать меньше, угадывать лучше — оптимизаторы и регуляризация](w05_optimizer_regularization.ru.html) | Ножницы для обрезки ветвей | Открыто |
| 6 | [Фильтр, который скользит по изображению — свёртка и пулинг](w06_convolution.ru.html) | Фасеточная линза | Открыто |
| 7 | [Первая CNN — LeNet-5](w07_lenet5.ru.html) | Глаз для чтения цифр | Открыто |
| **8** | [**Промежуточный босс — экзамен первого рабочего дня**](w08_midterm_boss.ru.html) (Сия против Моа-Хару) · [Ответы и баллы](answers.ru.html) | — | Открыто |
| 9 | [Берём чужой опыт — семейство CNN и transfer learning](w09_cnn_family_transfer.ru.html) | Альбом опыта | Открыто |
| 10 | [Запоминать через сжатие и вспоминать — автоэнкодеры и GAN](w10_autoencoder_gan.ru.html) | Проектор снов | Открыто |
| 11 | [Помнить и забывать во времени — RNN, LSTM, GRU](w11_rnn_lstm_gru.ru.html) | Записная бумажка с ластиком | Открыто |
| 12 | [Выслушать, понять, потом говорить — PyTorch, текст, encoder-decoder](w12_pytorch_text_seq2seq.ru.html) | Переводческая гарнитура | Открыто |
| 13 | [Уделять внимание там, где нужно — структура трансформера и сборка](w13_transformer.ru.html) | Прожектор внимания | Открыто |
| 14 | [Говорить, предугадывая следующее слово — от GPT до ChatGPT](w14_gpt_chatgpt.ru.html) | Движок диалога | Открыто |
| **15** | [**Финальный босс — один день работы в одиночку**](w15_final_boss.ru.html) (Хару-Сия против Хару-Моа, согласие Хару) · [Ответы и баллы](answers_final.ru.html) | — | Открыто |

## 👥 Сотрудники лаборатории

| Имя | Роль в этой серии |
|---|---|
| Доктор | Больше всех увлечён созданием виртуального Хару. Объясняет понятия, а вердикты выносит по цифрам |
| Ассистент (Хару) | Запаниковала, увидев свою виртуальную копию. Тем не менее сама запускает опыты и помогает разобраться в сложных символах |
| Исследователь-дрозофила | Безумие ① «Сначала один нейрон!» Проверяет на базовой линии и на новых данных, каждую неделю задаёт вопрос на следующую |
| АбаБот | Безумие ② «Сразу самое большое, и всё вместе!» Судья по тестовым неделям |
| Сия · Моа | Стажёрки. Каждая собирает своего Хару — Сию и Моа — и они соревнуются на промежуточном и финальном экзаменах |
| X1 · X2 · X3 | Силуэты-статисты. X1 — сортировочная фабрика морепродуктов, X2 — финансы и безопасность, X3 — сервисы и медиа: заказчики задач на выход на работу |

## 🧑‍🏫 Для преподавателей

Веб-страницы — учебник для самостоятельного чтения, поэтому время занятий не задано. В [руководстве по слайдам](https://adminmrobo.github.io/deep_learning_class_lab/lecture_kit.ru.html) выберите номер недели, длительность занятия (50–180 минут), долю практики, аудиторию и формат — и получите руководство по созданию слайдов (Markdown) под это время. Там есть число слайдов, тайминг по блокам, содержание каждого слайда и заметки докладчика, план практики. Даже при коротком занятии слайды «формула ↔ код» не выпадут.

## 💻 Запуск кода (Colab)

Загрузите ноутбук из папки `notebooks/` (например, `w01_perceptron.ipynb`) в [Colab](https://colab.research.google.com/) и запускайте сверху вниз. Данные читаются прямо с GitHub. Должны получиться те же числа, что в окне «Результат запуска» на странице.

## 📊 Данные

| Файлы | Содержание |
|---|---|
| `data/fish_market_full.csv` | 159 рыб 7 видов — вид, вес (г) и три размера (см): длина, высота, ширина. Источник: [ml_project_lab](https://github.com/adminmrobo/ml_project_lab) |
| `data/airline_passengers.csv` | Помесячное число пассажиров международных рейсов, 1949–1960 (тыс. человек). Используется на 11-й неделе |

## 📁 Папки

```
index.html                  처음 화면 (프롤로그 · 식구 · 두뇌 조립 현황 · 15주 지도)
w01_why_deep_learning.html  1주
w02_mlp_backprop.html       2주
w03_tensor_framework.html   3주
w04_gradient_descent.html   4주
w05_optimizer_regularization.html   5주
w06_convolution.html   6주
w07_lenet5.html   7주
w08_midterm_boss.html   8주 중간 보스
answers.html   8주 교수용 정답·배점
w09_cnn_family_transfer.html   9주
w10_autoencoder_gan.html   10주
w11_rnn_lstm_gru.html   11주
w12_pytorch_text_seq2seq.html   12주
w13_transformer.html   13주
w14_gpt_chatgpt.html   14주
w15_final_boss.html    15주 기말
answers_final.html     기말 정답·배점(교수용)
lecture_kit.html            강의 슬라이드 지침서 만들기 (강의 시간 선택)
notebooks/                  주차별 실습 노트북 (실행 결과 포함)
data/                       공통 데이터
assets/avatar/              캐릭터 표정 그림
assets/img/                 공유 미리보기 등
src/                        빌드 코드 (build.py · page_*.py · code_w*.py · engine_w*.js · brain.js · style.css · items.py)
IMG_PROMPTS.md              그림 요청 지시문
```

Пересборка: `cd src && python3 make_nb.py 01 && python3 build.py`

## 📄 Лицензия · указание источника

Тексты и код — [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/deed.ru). Изображения персонажей (Доктор, ассистент Хару, Исследователь-дрозофила, АбаБот, стажёрки Сия и Моа, X1, X2, X3) нельзя использовать повторно без разрешения правообладателя.

Пример указания источника: «ХАРУ-бот 2 · Часть Мозг — 15-недельное базовое руководство по глубокому обучению», Ahn Sangsun ((ООО) M-Robo), https://adminmrobo.github.io/deep_learning_class_lab/index.ru.html , CC BY-NC 4.0

---

<a id="vi"></a>

# Haru-bot 2 · Bản bộ não — Sách giáo khoa học sâu 15 tuần

Nhà nghiên cứu Ruồi giấm và AbaBot đã phát điên. Họ định tạo **Haru-bot 2**, một nhân vật ảo mô phỏng trợ lý Haru, và xây bộ não cho nó. Haru hoảng loạn, còn Tiến sĩ thì mắt sáng lên: 'Đây là đề tài nghiên cứu!'. Thực tập sinh Sia và Moa vui mừng vì sẽ có thêm một đàn chị Haru, còn các bóng đen X1·X2·X3 thì xúc động trước NPC mới có khuôn mặt.

Cuốn sách này là giáo trình web tương tác để lắp ráp bộ não đó **từ một nơ-ron đến GPT** trong 15 tuần, học học sâu từ đầu. Không cần cài đặt gì, chỉ cần bấm nút trên trình duyệt là hình vẽ và con số cùng thay đổi.

- **Xem** https://adminmrobo.github.io/deep_learning_class_lab/index.vi.html
- **Phần trước** [Haru-bot 1 · Hướng dẫn thuộc tính chính thức của tác nhân AI](https://adminmrobo.github.io/agentic_ai_crash_guide/)
- **Tác giả** Ahn Sangsun (Giám đốc (Cty) M-Robo) · [Giới thiệu](https://adminmrobo.github.io/who_am_i/who_am_i.html) · [www.ahnboat.xyz](https://www.ahnboat.xyz)
- **Giấy phép** Văn bản và mã theo CC BY-NC 4.0 (trừ tranh nhân vật)

## Ngôn ngữ

Bộ sách này có thể xem bằng bản gốc tiếng Hàn và 6 bản ngoại ngữ.

- Cách chọn: chọn trong hộp 🌐 Ngôn ngữ ở menu trên cùng hoặc băng 🌐 góc dưới bên phải. Ngôn ngữ đã chọn được trình duyệt ghi nhớ.
- Tự chuyển: lần đầu vào trang tiếng Hàn, nếu ngôn ngữ trình duyệt được hỗ trợ thì chuyển sang bản ngôn ngữ đó. Nếu vào bằng địa chỉ bản dịch thì mở đúng bản đó.
- Thêm `?lang=en` vào cuối địa chỉ để mở ngay bằng ngôn ngữ đó.
- Tệp bản ngôn ngữ có dạng `tên.mã_ngôn_ngữ.html`.

<!-- i18n:langtable -->
| Ngôn ngữ | Tên tệp | Xem ngay |
|---|---|---|
| 한국어 | `index.html` | [Xem ngay](https://adminmrobo.github.io/deep_learning_class_lab/index.html) |
| English | `index.en.html` | [Xem ngay](https://adminmrobo.github.io/deep_learning_class_lab/index.en.html) |
| 中文 | `index.zh.html` | [Xem ngay](https://adminmrobo.github.io/deep_learning_class_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Xem ngay](https://adminmrobo.github.io/deep_learning_class_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Xem ngay](https://adminmrobo.github.io/deep_learning_class_lab/index.uz.html) |
| Русский | `index.ru.html` | [Xem ngay](https://adminmrobo.github.io/deep_learning_class_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Xem ngay](https://adminmrobo.github.io/deep_learning_class_lab/index.vi.html) |
<!-- /i18n:langtable -->

## 🚀 Bắt đầu ngay

1. Đọc phần mở đầu ở [trang đầu](https://adminmrobo.github.io/deep_learning_class_lab/index.vi.html).
2. Vào [Tuần 1 · Vì sao là học sâu](https://adminmrobo.github.io/deep_learning_class_lab/w01_why_deep_learning.vi.html). Nếu bận thì chỉ cần đi theo **đường tắt** ở đầu trang.
3. Mỗi tuần, trả lời đúng quiz cuối bài sẽ lắp một linh kiện não vào Haru-bot 2, và thanh hoảng loạn của Haru giảm xuống.

## Cam kết của cuốn sách — công thức ↔ mã

Mỗi bước đều có **bảng đối chiếu công thức ↔ mã**. Nó chỉ ra từng ký hiệu trong công thức tương ứng với dòng mã thứ mấy, và kèm theo mã đó cùng kết quả đã chạy thực tế trên notebook. Mọi con số trên trang đều là kết quả chạy.

## 🗺 Mục lục 15 tuần

Nửa đầu (tuần 1~7) là **cảm giác — nhận ra bằng cách nào**, nửa sau (tuần 9~14) là **nhận thức — ghi nhớ, nhớ lại và nói bằng cái đã nhận ra**. Giới hạn của tuần trước trở thành câu hỏi của tuần sau.

| Tuần | Tiêu đề | Linh kiện não | Trạng thái |
|---|---|---|---|
| 1 | [Vì sao là học sâu — quy tắc không đoán nổi](w01_why_deep_learning.vi.html) | Hạt giống neuron đầu tiên | Mở |
| 2 | [Một đường thẳng là chưa đủ — perceptron nhiều lớp và lan truyền ngược](w02_mlp_backprop.vi.html) | Bảng mạch lớp ẩn | Mở |
| 3 | [Cầm công cụ trong tay — tensor và framework](w03_tensor_framework.vi.html) | Bàn tensor | Mở |
| 4 | [Chọn đường đi xuống — hạ gradient·tốc độ học·khởi tạo](w04_gradient_descent.vi.html) | Núm tốc độ học | Mở |
| 5 | [Nhớ ít hơn mà đoán đúng hơn — bộ tối ưu và điều chuẩn](w05_optimizer_regularization.vi.html) | Kéo tỉa nhánh | Mở |
| 6 | [Bộ lọc quét qua — tích chập và gộp](w06_convolution.vi.html) | Thấu kính mắt kép | Mở |
| 7 | [CNN đầu tiên — LeNet-5](w07_lenet5.vi.html) | Con chip mắt đọc số | Mở |
| **8** | [**Boss giữa kỳ — kỳ thi ngày đầu đi làm**](w08_midterm_boss.vi.html) (Sia-bản vs Moa-bản Haru) · [Đáp án·thang điểm](answers.vi.html) | — | Mở |
| 9 | [Mượn kinh nghiệm — dòng họ CNN và học chuyển giao](w09_cnn_family_transfer.vi.html) | Album kinh nghiệm | Mở |
| 10 | [Tóm tắt để ghi nhớ và nhớ lại — autoencoder và GAN](w10_autoencoder_gan.vi.html) | Máy chiếu giấc mơ | Mở |
| 11 | [Nhớ và quên theo thời gian — RNN·LSTM·GRU](w11_rnn_lstm_gru.vi.html) | Sổ ghi nhớ thời gian và tẩy | Mở |
| 12 | [Nghe, hiểu rồi nói — PyTorch·văn bản·encoder-decoder](w12_pytorch_text_seq2seq.vi.html) | Tai nghe phiên dịch | Mở |
| 13 | [Chú ý đúng chỗ cần — cấu trúc và lắp ráp Transformer](w13_transformer.vi.html) | Đèn sân khấu chú ý | Mở |
| 14 | [Trò chuyện đoán trước lời tiếp theo — từ GPT đến ChatGPT](w14_gpt_chatgpt.vi.html) | Động cơ hội thoại | Mở |
| **15** | [**Boss cuối — làm việc một ngày một mình**](w15_final_boss.vi.html) (Sia-bản vs Moa-bản Haru, sự đồng ý của Haru) · [Đáp án·thang điểm](answers_final.vi.html) | — | Mở |

## 👥 Các thành viên phòng nghiên cứu

| Tên | Trong bộ này |
|---|---|
| Tiến sĩ | Quan tâm nhất đến việc tạo ra Haru ảo. Giải thích khái niệm, phán quyết bằng số |
| Trợ lý (Haru) | Hoảng loạn vì bị mô phỏng thành người ảo. Nhưng vẫn tự chạy thí nghiệm và hỏi thay những ký hiệu khó |
| Nhà nghiên cứu Ruồi giấm | Phát điên ① "Từ một nơ-ron!" Kiểm chứng bằng đường cơ sở và dữ liệu chưa thấy, mỗi tuần đặt câu hỏi cho tuần sau |
| AbaBot | Phát điên ② "To nhất, một lần!" Trưởng ban chấm điểm các tuần thi |
| Sia · Moa | Thực tập sinh. Mỗi người lắp Haru bản Sia và bản Moa, thi đấu giữa kỳ và cuối kỳ |
| X1 · X2 · X3 | Bóng đen phụ. Người ủy thác nhiệm vụ đi làm: nhà máy phân loại hải sản (X1), tài chính·bảo mật (X2), dịch vụ·truyền thông (X3) |

## 🧑‍🏫 Gửi giảng viên

Trang web là giáo trình để đọc một mình nên không định sẵn giờ học. Ở [hướng dẫn bộ slide bài giảng](https://adminmrobo.github.io/deep_learning_class_lab/lecture_kit.vi.html), bạn chọn tuần, thời lượng (50~180 phút), tỉ lệ thực hành, đối tượng và định dạng muốn làm, rồi nhận được hướng dẫn làm slide (markdown) đúng với thời gian đó. Gồm số slide, lịch thời gian theo từng phần, nội dung từng slide và ghi chú người thuyết trình, cùng bảng tiến trình thực hành. Dù thời gian ngắn cũng không bỏ slide công thức ↔ mã.

## 💻 Chạy mã (Colab)

Tải notebook trong thư mục `notebooks/` (ví dụ `w01_perceptron.ipynb`) lên [Colab](https://colab.research.google.com/) và chạy từ trên xuống. Dữ liệu được đọc trực tiếp từ GitHub. Kết quả phải ra các số giống hộp 'Kết quả chạy' của trang.

## 📊 Dữ liệu

| Tệp | Nội dung |
|---|---|
| `data/fish_market_full.csv` | 159 con cá 7 loài — loài, khối lượng (g), ba kích thước dài (cm), cao (cm), rộng (cm). Nguồn: [ml_project_lab](https://github.com/adminmrobo/ml_project_lab) |
| `data/airline_passengers.csv` | Số hành khách quốc tế theo tháng 1949~1960 (nghìn người). Dùng ở tuần 11 |

## 📁 Thư mục

```
index.html                  처음 화면 (프롤로그 · 식구 · 두뇌 조립 현황 · 15주 지도)
w01_why_deep_learning.html  1주
w02_mlp_backprop.html       2주
w03_tensor_framework.html   3주
w04_gradient_descent.html   4주
w05_optimizer_regularization.html   5주
w06_convolution.html   6주
w07_lenet5.html   7주
w08_midterm_boss.html   8주 중간 보스
answers.html   8주 교수용 정답·배점
w09_cnn_family_transfer.html   9주
w10_autoencoder_gan.html   10주
w11_rnn_lstm_gru.html   11주
w12_pytorch_text_seq2seq.html   12주
w13_transformer.html   13주
w14_gpt_chatgpt.html   14주
w15_final_boss.html    15주 기말
answers_final.html     기말 정답·배점(교수용)
lecture_kit.html            강의 슬라이드 지침서 만들기 (강의 시간 선택)
notebooks/                  주차별 실습 노트북 (실행 결과 포함)
data/                       공통 데이터
assets/avatar/              캐릭터 표정 그림
assets/img/                 공유 미리보기 등
src/                        빌드 코드 (build.py · page_*.py · code_w*.py · engine_w*.js · brain.js · style.css · items.py)
IMG_PROMPTS.md              그림 요청 지시문
```

Tạo lại: `cd src && python3 make_nb.py 01 && python3 build.py`

## 📄 Giấy phép · ghi nguồn

Văn bản và mã theo [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/deed.ru). Tranh nhân vật (Tiến sĩ, trợ lý Haru, Nhà nghiên cứu Ruồi giấm, AbaBot, thực tập sinh Sia·Moa, X1·X2·X3) không được tái sử dụng khi chưa có sự cho phép của tác giả.

Ví dụ ghi nguồn: 「Haru bot 2 · Phần bộ não — Giáo trình học sâu tuần 15」, Ahn Sangsun (M-Robo), https://adminmrobo.github.io/deep_learning_class_lab/index.vi.html , CC BY-NC 4.0

---

<a id="vi"></a>

**[한국어](#ko) · [English](#en) · [中文](#zh) · [日本語](#ja) · [Oʻzbekcha](#uz) · [Русский](#ru) · [Tiếng Việt](#vi)**

---

<a id="ko"></a>

# Haru-bot 2 · Bản bộ não — Sách giáo khoa học sâu 15 tuần

Nhà nghiên cứu Ruồi giấm và AbaBot đã phát điên. Họ định tạo **Haru-bot 2**, một nhân vật ảo mô phỏng trợ lý Haru, và xây bộ não cho nó. Haru hoảng loạn, còn Tiến sĩ thì mắt sáng lên: 'Đây là đề tài nghiên cứu!'. Thực tập sinh Sia và Moa vui mừng vì sẽ có thêm một đàn chị Haru, còn các bóng đen X1·X2·X3 thì xúc động trước NPC mới có khuôn mặt.

Cuốn sách này là giáo trình web tương tác để lắp ráp bộ não đó **từ một nơ-ron đến GPT** trong 15 tuần, học học sâu từ đầu. Không cần cài đặt gì, chỉ cần bấm nút trên trình duyệt là hình vẽ và con số cùng thay đổi.

- **Xem** https://adminmrobo.github.io/deep_learning_class_lab/index.vi.html
- **Phần trước** [Haru-bot 1 · Hướng dẫn thuộc tính chính thức của tác nhân AI](https://adminmrobo.github.io/agentic_ai_crash_guide/)
- **Tác giả** Ahn Sangsun (Giám đốc (Cty) M-Robo) · [Giới thiệu](https://adminmrobo.github.io/who_am_i/who_am_i.html) · [www.ahnboat.xyz](https://www.ahnboat.xyz)
- **Giấy phép** Văn bản và mã theo CC BY-NC 4.0 (trừ tranh nhân vật)

## Ngôn ngữ

Bộ sách này có thể xem bằng bản gốc tiếng Hàn và 6 bản ngoại ngữ.

- Cách chọn: chọn trong hộp 🌐 Ngôn ngữ ở menu trên cùng hoặc băng 🌐 góc dưới bên phải. Ngôn ngữ đã chọn được trình duyệt ghi nhớ.
- Tự chuyển: lần đầu vào trang tiếng Hàn, nếu ngôn ngữ trình duyệt được hỗ trợ thì chuyển sang bản ngôn ngữ đó. Nếu vào bằng địa chỉ bản dịch thì mở đúng bản đó.
- Thêm `?lang=en` vào cuối địa chỉ để mở ngay bằng ngôn ngữ đó.
- Tệp bản ngôn ngữ có dạng `tên.mã_ngôn_ngữ.html`.

<!-- i18n:langtable -->
| Ngôn ngữ | Tên tệp | Xem ngay |
|---|---|---|
| 한국어 | `index.html` | [Xem ngay](https://adminmrobo.github.io/deep_learning_class_lab/index.html) |
| English | `index.en.html` | [Xem ngay](https://adminmrobo.github.io/deep_learning_class_lab/index.en.html) |
| 中文 | `index.zh.html` | [Xem ngay](https://adminmrobo.github.io/deep_learning_class_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Xem ngay](https://adminmrobo.github.io/deep_learning_class_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Xem ngay](https://adminmrobo.github.io/deep_learning_class_lab/index.uz.html) |
| Русский | `index.ru.html` | [Xem ngay](https://adminmrobo.github.io/deep_learning_class_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Xem ngay](https://adminmrobo.github.io/deep_learning_class_lab/index.vi.html) |
<!-- /i18n:langtable -->

## 🚀 Bắt đầu ngay

1. Đọc phần mở đầu ở [trang đầu](https://adminmrobo.github.io/deep_learning_class_lab/index.vi.html).
2. Vào [Tuần 1 · Vì sao là học sâu](https://adminmrobo.github.io/deep_learning_class_lab/w01_why_deep_learning.vi.html). Nếu bận thì chỉ cần đi theo **đường tắt** ở đầu trang.
3. Mỗi tuần, trả lời đúng quiz cuối bài sẽ lắp một linh kiện não vào Haru-bot 2, và thanh hoảng loạn của Haru giảm xuống.

## Cam kết của cuốn sách — công thức ↔ mã

Mỗi bước đều có **bảng đối chiếu công thức ↔ mã**. Nó chỉ ra từng ký hiệu trong công thức tương ứng với dòng mã thứ mấy, và kèm theo mã đó cùng kết quả đã chạy thực tế trên notebook. Mọi con số trên trang đều là kết quả chạy.

## 🗺 Mục lục 15 tuần

Nửa đầu (tuần 1~7) là **cảm giác — nhận ra bằng cách nào**, nửa sau (tuần 9~14) là **nhận thức — ghi nhớ, nhớ lại và nói bằng cái đã nhận ra**. Giới hạn của tuần trước trở thành câu hỏi của tuần sau.

| Tuần | Tiêu đề | Linh kiện não | Trạng thái |
|---|---|---|---|
| 1 | [Vì sao là học sâu — quy tắc không đoán nổi](w01_why_deep_learning.vi.html) | Hạt giống neuron đầu tiên | Mở |
| 2 | [Một đường thẳng là chưa đủ — perceptron nhiều lớp và lan truyền ngược](w02_mlp_backprop.vi.html) | Bảng mạch lớp ẩn | Mở |
| 3 | [Cầm công cụ trong tay — tensor và framework](w03_tensor_framework.vi.html) | Bàn tensor | Mở |
| 4 | [Chọn đường đi xuống — hạ gradient·tốc độ học·khởi tạo](w04_gradient_descent.vi.html) | Núm tốc độ học | Mở |
| 5 | [Nhớ ít hơn mà đoán đúng hơn — bộ tối ưu và điều chuẩn](w05_optimizer_regularization.vi.html) | Kéo tỉa nhánh | Mở |
| 6 | [Bộ lọc quét qua — tích chập và gộp](w06_convolution.vi.html) | Thấu kính mắt kép | Mở |
| 7 | [CNN đầu tiên — LeNet-5](w07_lenet5.vi.html) | Con chip mắt đọc số | Mở |
| **8** | [**Boss giữa kỳ — kỳ thi ngày đầu đi làm**](w08_midterm_boss.vi.html) (Sia-bản vs Moa-bản Haru) · [Đáp án·thang điểm](answers.vi.html) | — | Mở |
| 9 | [Mượn kinh nghiệm — dòng họ CNN và học chuyển giao](w09_cnn_family_transfer.vi.html) | Album kinh nghiệm | Mở |
| 10 | [Tóm tắt để ghi nhớ và nhớ lại — autoencoder và GAN](w10_autoencoder_gan.vi.html) | Máy chiếu giấc mơ | Mở |
| 11 | [Nhớ và quên theo thời gian — RNN·LSTM·GRU](w11_rnn_lstm_gru.vi.html) | Sổ ghi nhớ thời gian và tẩy | Mở |
| 12 | [Nghe, hiểu rồi nói — PyTorch·văn bản·encoder-decoder](w12_pytorch_text_seq2seq.vi.html) | Tai nghe phiên dịch | Mở |
| 13 | [Chú ý đúng chỗ cần — cấu trúc và lắp ráp Transformer](w13_transformer.vi.html) | Đèn sân khấu chú ý | Mở |
| 14 | [Trò chuyện đoán trước lời tiếp theo — từ GPT đến ChatGPT](w14_gpt_chatgpt.vi.html) | Động cơ hội thoại | Mở |
| **15** | [**Boss cuối — làm việc một ngày một mình**](w15_final_boss.vi.html) (Sia-bản vs Moa-bản Haru, sự đồng ý của Haru) · [Đáp án·thang điểm](answers_final.vi.html) | — | Mở |

## 👥 Các thành viên phòng nghiên cứu

| Tên | Trong bộ này |
|---|---|
| Tiến sĩ | Quan tâm nhất đến việc tạo ra Haru ảo. Giải thích khái niệm, phán quyết bằng số |
| Trợ lý (Haru) | Hoảng loạn vì bị mô phỏng thành người ảo. Nhưng vẫn tự chạy thí nghiệm và hỏi thay những ký hiệu khó |
| Nhà nghiên cứu Ruồi giấm | Phát điên ① "Từ một nơ-ron!" Kiểm chứng bằng đường cơ sở và dữ liệu chưa thấy, mỗi tuần đặt câu hỏi cho tuần sau |
| AbaBot | Phát điên ② "To nhất, một lần!" Trưởng ban chấm điểm các tuần thi |
| Sia · Moa | Thực tập sinh. Mỗi người lắp Haru bản Sia và bản Moa, thi đấu giữa kỳ và cuối kỳ |
| X1 · X2 · X3 | Bóng đen phụ. Người ủy thác nhiệm vụ đi làm: nhà máy phân loại hải sản (X1), tài chính·bảo mật (X2), dịch vụ·truyền thông (X3) |

## 🧑‍🏫 Gửi giảng viên

Trang web là giáo trình để đọc một mình nên không định sẵn giờ học. Ở [hướng dẫn bộ slide bài giảng](https://adminmrobo.github.io/deep_learning_class_lab/lecture_kit.vi.html), bạn chọn tuần, thời lượng (50~180 phút), tỉ lệ thực hành, đối tượng và định dạng muốn làm, rồi nhận được hướng dẫn làm slide (markdown) đúng với thời gian đó. Gồm số slide, lịch thời gian theo từng phần, nội dung từng slide và ghi chú người thuyết trình, cùng bảng tiến trình thực hành. Dù thời gian ngắn cũng không bỏ slide công thức ↔ mã.

## 💻 Chạy mã (Colab)

Tải notebook trong thư mục `notebooks/` (ví dụ `w01_perceptron.ipynb`) lên [Colab](https://colab.research.google.com/) và chạy từ trên xuống. Dữ liệu được đọc trực tiếp từ GitHub. Kết quả phải ra các số giống hộp 'Kết quả chạy' của trang.

## 📊 Dữ liệu

| Tệp | Nội dung |
|---|---|
| `data/fish_market_full.csv` | 159 con cá 7 loài — loài, khối lượng (g), ba kích thước dài (cm), cao (cm), rộng (cm). Nguồn: [ml_project_lab](https://github.com/adminmrobo/ml_project_lab) |
| `data/airline_passengers.csv` | Số hành khách quốc tế theo tháng 1949~1960 (nghìn người). Dùng ở tuần 11 |

## 📁 Thư mục

```
index.html                  처음 화면 (프롤로그 · 식구 · 두뇌 조립 현황 · 15주 지도)
w01_why_deep_learning.html  1주
w02_mlp_backprop.html       2주
w03_tensor_framework.html   3주
w04_gradient_descent.html   4주
w05_optimizer_regularization.html   5주
w06_convolution.html   6주
w07_lenet5.html   7주
w08_midterm_boss.html   8주 중간 보스
answers.html   8주 교수용 정답·배점
w09_cnn_family_transfer.html   9주
w10_autoencoder_gan.html   10주
w11_rnn_lstm_gru.html   11주
w12_pytorch_text_seq2seq.html   12주
w13_transformer.html   13주
w14_gpt_chatgpt.html   14주
w15_final_boss.html    15주 기말
answers_final.html     기말 정답·배점(교수용)
lecture_kit.html            강의 슬라이드 지침서 만들기 (강의 시간 선택)
notebooks/                  주차별 실습 노트북 (실행 결과 포함)
data/                       공통 데이터
assets/avatar/              캐릭터 표정 그림
assets/img/                 공유 미리보기 등
src/                        빌드 코드 (build.py · page_*.py · code_w*.py · engine_w*.js · brain.js · style.css · items.py)
IMG_PROMPTS.md              그림 요청 지시문
```

Tạo lại: `cd src && python3 make_nb.py 01 && python3 build.py`

## 📄 Giấy phép · ghi nguồn

Văn bản và mã theo [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/deed.vi). Tranh nhân vật (Tiến sĩ, trợ lý Haru, Nhà nghiên cứu Ruồi giấm, AbaBot, thực tập sinh Sia·Moa, X1·X2·X3) không được tái sử dụng khi chưa có sự cho phép của tác giả.

Ví dụ ghi nguồn: 「Haru bot 2 · Phần bộ não — Giáo trình học sâu tuần 15」, Ahn Sangsun (M-Robo), https://adminmrobo.github.io/deep_learning_class_lab/index.vi.html , CC BY-NC 4.0

---

<a id="en"></a>

# Haru 2 · Brain Edition — Week 15 deep learning primer

Fruit Fly Researcher and AbaBot went wild. They say they will build the brain of **Haru 2**, a virtual human modeled on the assistant Haru. Haru panicked, and the Doctor sparkled, saying "this is a research topic." Intern Sia and Moa were excited that a senior Haru would be added, and the silhouettes X1, X2, and X3 were moved by the new NPC with a face.

This book is an interactive web textbook where you assemble that brain over 15 weeks, from **a single neuron to GPT**, and learn deep learning from scratch. Nothing to install: press buttons in the browser and the diagrams and numbers change together.

- **Visit** https://adminmrobo.github.io/deep_learning_class_lab/index.en.html
- **Previous volume** [Haru 1 · AI Agent Official Attribute Guide](https://adminmrobo.github.io/agentic_ai_crash_guide/)
- **Author** Ahn Sangsun (CEO, M-Robo Inc.) · [About](https://adminmrobo.github.io/who_am_i/who_am_i.html) · [www.ahnboat.xyz](https://www.ahnboat.xyz)
- **License** Text and code CC BY-NC 4.0 (character illustrations excluded)

## Language

This series is available in the Korean original and six foreign-language editions.

- How to choose: pick from the 🌐 language selector box in the top menu bar or the 🌐 banner at the bottom right. The chosen language is remembered by the browser.
- Automatic switching: when you first enter a Korean page, if your browser language is a supported one, you are moved to that language's edition. Opening a translated address opens it as is.
- Appending `?lang=en` to the address opens it directly in that language.
- Language edition files take the form `name.languagecode.html`.

<!-- i18n:langtable -->
| Language | File name | Go directly |
|---|---|---|
| 한국어 | `index.html` | [Go directly](https://adminmrobo.github.io/deep_learning_class_lab/index.html) |
| English | `index.en.html` | [Go directly](https://adminmrobo.github.io/deep_learning_class_lab/index.en.html) |
| 中文 | `index.zh.html` | [Go directly](https://adminmrobo.github.io/deep_learning_class_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Go directly](https://adminmrobo.github.io/deep_learning_class_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Go directly](https://adminmrobo.github.io/deep_learning_class_lab/index.uz.html) |
| Русский | `index.ru.html` | [Go directly](https://adminmrobo.github.io/deep_learning_class_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Go directly](https://adminmrobo.github.io/deep_learning_class_lab/index.vi.html) |
<!-- /i18n:langtable -->

## 🚀 Get started

1. Read the prologue on the [home screen](https://adminmrobo.github.io/deep_learning_class_lab/index.en.html).
2. Go into [Week 1 · Why deep learning](https://adminmrobo.github.io/deep_learning_class_lab/w01_why_deep_learning.en.html). If you're busy, just follow the **quick path** at the top.
3. Each week, solving the quiz at the end attaches a brain part to Haru 2 and lowers Haru's panic gauge.

## This book's promise — equation ↔ code

Every step has an **equation ↔ code correspondence table**. It pairs each symbol in the formula with the line number in the code, and the code is shown alongside the results actually run on the laptop. Every number on the page is an execution result.

## 🗺 15-week table of contents

The first half (Weeks 1–7) is **sensation — how we recognize**, and the second half (Weeks 9–14) is **cognition — whether we remember, recall, and speak with what we recognized**. A limit of the previous week becomes the question of the next.

| Week | Title | Brain part | Status |
|---|---|---|---|
| 1 | [Why deep learning — rules can't get it right](w01_why_deep_learning.en.html) | First neuron seed | Open |
| 2 | [One line isn't enough — multilayer perceptron and backpropagation](w02_mlp_backprop.en.html) | Hidden-layer circuit board | Open |
| 3 | [Get the tools in hand — tensors and frameworks](w03_tensor_framework.en.html) | Tensor workbench | Open |
| 4 | [Choose the way down — gradient descent, learning rate, initialization](w04_gradient_descent.en.html) | Learning-rate dial | Open |
| 5 | [Memorize less, hit more — optimizers and regularization](w05_optimizer_regularization.en.html) | Pruning shears | Open |
| 6 | [Scanning filters — convolution and pooling](w06_convolution.en.html) | Compound eye lens | Open |
| 7 | [First CNN — LeNet-5](w07_lenet5.en.html) | digit-reading eye chip | Open |
| **8** | [**Midterm boss — first day of work exam**](w08_midterm_boss.en.html) (Sia's version vs Moa's version Haru) · [Answers and scoring](answers.en.html) | — | Open |
| 9 | [Borrowing experience — CNN lineage and transfer learning](w09_cnn_family_transfer.en.html) | Experience album | Open |
| 10 | [Remember and recall by summarizing — autoencoders and GANs](w10_autoencoder_gan.en.html) | Dream projector | Open |
| 11 | [Remember and forget over time — RNN, LSTM, GRU](w11_rnn_lstm_gru.en.html) | Time notepad and eraser | Open |
| 12 | [Listen, understand, then speak — PyTorch, text, encoder-decoder](w12_pytorch_text_seq2seq.en.html) | Interpreter headset | Open |
| 13 | [Pay attention where needed — transformer structure and assembly](w13_transformer.en.html) | Attention spotlight | Open |
| 14 | [Converse by anticipating the next word — from GPT to ChatGPT](w14_gpt_chatgpt.en.html) | Conversation engine | Open |
| **15** | [**Final boss — working a day alone**](w15_final_boss.en.html) (Sia's version vs Moa's version Haru, Haru's consent) · [Answers and scoring](answers_final.en.html) | — | Open |

## 👥 Lab members

| Name | In this series |
|---|---|
| Doctor | Most interested in making a virtual Haru. Explains concepts and judges with numbers |
| Assistant (Haru) | Panics at being modeled as a virtual human. Still runs experiments herself and asks about hard symbols on everyone's behalf |
| Fruit Fly Researcher | Wild ① "Start from a single neuron!" Checks with baselines and unseen data, asks next week's question each week |
| AbaBot | Wild ② "Biggest, all at once!" Chief of the evaluation panel in exam weeks |
| Sia · Moa | Interns. Each assembles a Haru of Sia's version or Moa's version and they compete in the midterm and final |
| X1 · X2 · X3 | Silhouette extras. Clients for the first-day-of-work missions at a fish auction selection plant (X1), finance and security (X2), and service and media (X3) |

## 🧑‍🏫 To instructors

The web pages are textbooks for solo reading, so no class time is set. Choose the week, lesson length (50–180 minutes), practice ratio, audience, and output format on the [lecture slide guide](https://adminmrobo.github.io/deep_learning_class_lab/lecture_kit.en.html), and it will produce a slide-making guide (Markdown) fitted to that time. It includes the number of slides, a timetable by section, content and presenter notes for each slide, and a practice progression chart; even when time is short, equation ↔ code slides are not dropped.

## 💻 Running code (Colab)

Upload the notebooks in the `notebooks/` folder (e.g., `w01_perceptron.ipynb`) to [Colab](https://colab.research.google.com/) and run them from the top. Data is read directly from GitHub. The same numbers as the 'execution result' box on the page should appear.

## 📊 Data

| Files | Content |
|---|---|
| `data/fish_market_full.csv` | 159 fish of 7 species — species, weight (g), three lengths (cm), height (cm), width (cm). Source: [ml_project_lab](https://github.com/adminmrobo/ml_project_lab) |
| `data/airline_passengers.csv` | Monthly international airline passenger counts from 1949–1960 (thousands). Used in Week 11 |

## 📁 Folders

```
index.html                  처음 화면 (프롤로그 · 식구 · 두뇌 조립 현황 · 15주 지도)
w01_why_deep_learning.html  1주
w02_mlp_backprop.html       2주
w03_tensor_framework.html   3주
w04_gradient_descent.html   4주
w05_optimizer_regularization.html   5주
w06_convolution.html   6주
w07_lenet5.html   7주
w08_midterm_boss.html   8주 중간 보스
answers.html   8주 교수용 정답·배점
w09_cnn_family_transfer.html   9주
w10_autoencoder_gan.html   10주
w11_rnn_lstm_gru.html   11주
w12_pytorch_text_seq2seq.html   12주
w13_transformer.html   13주
w14_gpt_chatgpt.html   14주
w15_final_boss.html    15주 기말
answers_final.html     기말 정답·배점(교수용)
lecture_kit.html            강의 슬라이드 지침서 만들기 (강의 시간 선택)
notebooks/                  주차별 실습 노트북 (실행 결과 포함)
data/                       공통 데이터
assets/avatar/              캐릭터 표정 그림
assets/img/                 공유 미리보기 등
src/                        빌드 코드 (build.py · page_*.py · code_w*.py · engine_w*.js · brain.js · style.css · items.py)
IMG_PROMPTS.md              그림 요청 지시문
```

To rebuild: `cd src && python3 make_nb.py 01 && python3 build.py`

## 📄 License · attribution

Text and code are [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/deed.vi). The character illustrations (Doctor, Assistant Haru, Fruit Fly Researcher, AbaBot, Interns Sia and Moa, X1·X2·X3) may not be reused without permission from the copyright holder.

Attribution example: 「Haru Bot 2 · Brain Edition — 15-Week Deep Learning Basics」, Ahn Sangsun ((Ltd.) M-Robo), https://adminmrobo.github.io/deep_learning_class_lab/index.en.html , CC BY-NC 4.0

---

<a id="zh"></a>

# 哈鲁Bot 2 · 大脑篇 — 15周深度学习基础教材

果蝇研究员和算盘宝发狂了。他们说要为模仿助手 Haru 的 **Haru2** 造一个大脑。Haru 陷入恐慌，博士则两眼放光地说“这是研究课题”。实习生西娅、茉雅为多了一位 Haru 前辈而兴奋，剪影 X1、X2、X3 则为有脸的新 NPC 感动。

本书带你用 15 周时间，从**一个神经元到 GPT**，一步步组装这个大脑，从零学习深度学习的交互式网页教材。无需安装，在浏览器里点按钮，图形和数字会一起变化。

- **访问** https://adminmrobo.github.io/deep_learning_class_lab/index.zh.html
- **前篇** [Haru1 · AI 代理官方属性指南](https://adminmrobo.github.io/agentic_ai_crash_guide/)
- **作者** Ahn Sangsun（(株)M-Robo CEO） · [简介](https://adminmrobo.github.io/who_am_i/who_am_i.html) · [www.ahnboat.xyz](https://www.ahnboat.xyz)
- **许可** 文字与代码 CC BY-NC 4.0（不含角色插画）

## 语言

本系列提供韩文原版和6个外文译本。

- 选择方法：在页面最上方菜单的 🌐 语言选择框，或右下角 🌐 横幅中选择。所选语言会记存在浏览器中。
- 自动切换：首次访问韩文页面时，如果浏览器语言是支持的语言，会自动切换到该语言版本。通过译本地址访问则直接打开。
- 在网址末尾加上 `?lang=en` 之类即可直接以该语言打开。
- 语言版文件名格式为 `名称.语言代码.html`。

<!-- i18n:langtable -->
| 语言 | 文件名 | 直接打开 |
|---|---|---|
| 한국어 | `index.html` | [直接打开](https://adminmrobo.github.io/deep_learning_class_lab/index.html) |
| English | `index.en.html` | [直接打开](https://adminmrobo.github.io/deep_learning_class_lab/index.en.html) |
| 中文 | `index.zh.html` | [直接打开](https://adminmrobo.github.io/deep_learning_class_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [直接打开](https://adminmrobo.github.io/deep_learning_class_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [直接打开](https://adminmrobo.github.io/deep_learning_class_lab/index.uz.html) |
| Русский | `index.ru.html` | [直接打开](https://adminmrobo.github.io/deep_learning_class_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [直接打开](https://adminmrobo.github.io/deep_learning_class_lab/index.vi.html) |
<!-- /i18n:langtable -->

## 🚀 立即开始

1. 从 [首页](https://adminmrobo.github.io/deep_learning_class_lab/index.zh.html) 阅读序言。
2. 进入 [第1周 · 为什么是深度学习](https://adminmrobo.github.io/deep_learning_class_lab/w01_why_deep_learning.zh.html)。时间紧的话，只跟着最上方的 **快速路线** 走也可以。
3. 每周末尾答对测验，Haru2 就会装上一个大脑零件，Haru 的恐慌槽也会下降。

## 本书的约定 — 公式 ↔ 代码

每个步骤都有 **公式 ↔ 代码对照表**：把公式中的每个符号对应到代码的第几行，并附上在笔记本中实际运行的结果。页面上的数字全部都是运行结果。

## 🗺 15周目录

前半（第1~7周）是 **感觉——如何辨认**，后半（第9~14周）是 **认知——如何记住、回忆并表达所辨认的内容**。前一周的局限成为下一周的问题。

| 周 | 标题 | 大脑零件 | 状态 |
|---|---|---|---|
| 1 | [为什么是深度学习 — 规则算不出来](w01_why_deep_learning.zh.html) | 第一个神经元种子 | 公开 |
| 2 | [一条直线不够 — 多层感知机与反向传播](w02_mlp_backprop.zh.html) | 隐藏层电路板 | 公开 |
| 3 | [把工具握在手中 — 张量与框架](w03_tensor_framework.zh.html) | 张量工作台 | 公开 |
| 4 | [选择下降的路 — 梯度下降、学习率与初始化](w04_gradient_descent.zh.html) | 学习速度旋钮 | 公开 |
| 5 | [少背多对 — 优化器与正则化](w05_optimizer_regularization.zh.html) | 剪枝剪刀 | 公开 |
| 6 | [扫视的滤镜 — 卷积与池化](w06_convolution.zh.html) | 复眼镜头 | 公开 |
| 7 | [第一个 CNN — LeNet-5](w07_lenet5.zh.html) | 数字识别眼芯片 | 公开 |
| **8** | [**期中 Boss — 第一次上班考试**](w08_midterm_boss.zh.html)（西娅版 vs 茉雅版 Haru） · [答案·评分](answers.zh.html) | — | 公开 |
| 9 | [借用经验 — CNN 家族与迁移学习](w09_cnn_family_transfer.zh.html) | 经验相册 | 公开 |
| 10 | [概括后记住并回忆 — 自编码器与 GAN](w10_autoencoder_gan.zh.html) | 梦境投影仪 | 公开 |
| 11 | [在时间中记住与遗忘 — RNN·LSTM·GRU](w11_rnn_lstm_gru.zh.html) | 时间备忘录与橡皮擦 | 公开 |
| 12 | [听懂之后再说 — PyTorch、文本与编码器-解码器](w12_pytorch_text_seq2seq.zh.html) | 同声传译耳机 | 公开 |
| 13 | [在需要之处集中注意 — Transformer 结构与组装](w13_transformer.zh.html) | 注意力聚光灯 | 公开 |
| 14 | [边预测下一句边对话 — 从 GPT 到 ChatGPT](w14_gpt_chatgpt.zh.html) | 对话引擎 | 公开 |
| **15** | [**最终 Boss — 独自完成一天的工作**](w15_final_boss.zh.html)（西娅版 vs 茉雅版 Haru，Haru 的同意） · [答案·评分](answers_final.zh.html) | — | 公开 |

## 👥 实验室成员

| 名字 | 在本系列中 |
|---|---|
| 博士 | 对打造虚拟 Haru 最感兴趣。讲解概念，判定用数字 |
| 助手（哈鲁） | 因为自己被模仿成虚拟人而恐慌。但仍亲自运行实验，代为询问难懂的符号 |
| 果蝇研究员 | 发狂 ①“先从一个神经元开始！”用基准线和未见过的数据确认，每周提出下一周的问题 |
| 算盘宝 | 发狂 ②“要最大，一次到位！”测验周的评审团长 |
| 西娅 · 茉雅 | 实习生。各自组装西娅版、茉雅版 Haru，在期中期末对决 |
| X1 · X2 · X3 | 剪影群众演员。鱼市分拣工厂（X1）、金融安全（X2）、服务媒体（X3）的上班任务委托人 |

## 🧑‍🏫 致授课教师

网页是供独自阅读的教材，因此没有设定上课时间。在 [讲义幻灯片指南](https://adminmrobo.github.io/deep_learning_class_lab/lecture_kit.zh.html) 中选择周次、授课时长（50~180 分钟）、实践比例、听众和输出格式，即可生成按该时长定制的幻灯片制作指南（Markdown）。包含幻灯片数量、各部分时间表、每张幻灯片的内容与讲者备注、实践进度表；即使时间很短，公式 ↔ 代码幻灯片也不会省略。

## 💻 运行代码（Colab）

把 `notebooks/` 文件夹中的笔记本（例如 `w01_perceptron.ipynb`）上传到 [Colab](https://colab.research.google.com/)，从上到下运行即可。数据直接从 GitHub 读取。应得到与页面“运行结果”框中相同的数字。

## 📊 数据

| 文件 | 内容 |
|---|---|
| `data/fish_market_full.csv` | 7 种鱼 159 条 — 种类、重量(g)、三种长度(cm)、高度(cm)、宽度(cm)。出处：[ml_project_lab](https://github.com/adminmrobo/ml_project_lab) |
| `data/airline_passengers.csv` | 1949~1960 年每月国际航线乘客数（千人）。第11周使用 |

## 📁 文件夹

```
index.html                  처음 화면 (프롤로그 · 식구 · 두뇌 조립 현황 · 15주 지도)
w01_why_deep_learning.html  1주
w02_mlp_backprop.html       2주
w03_tensor_framework.html   3주
w04_gradient_descent.html   4주
w05_optimizer_regularization.html   5주
w06_convolution.html   6주
w07_lenet5.html   7주
w08_midterm_boss.html   8주 중간 보스
answers.html   8주 교수용 정답·배점
w09_cnn_family_transfer.html   9주
w10_autoencoder_gan.html   10주
w11_rnn_lstm_gru.html   11주
w12_pytorch_text_seq2seq.html   12주
w13_transformer.html   13주
w14_gpt_chatgpt.html   14주
w15_final_boss.html    15주 기말
answers_final.html     기말 정답·배점(교수용)
lecture_kit.html            강의 슬라이드 지침서 만들기 (강의 시간 선택)
notebooks/                  주차별 실습 노트북 (실행 결과 포함)
data/                       공통 데이터
assets/avatar/              캐릭터 표정 그림
assets/img/                 공유 미리보기 등
src/                        빌드 코드 (build.py · page_*.py · code_w*.py · engine_w*.js · brain.js · style.css · items.py)
IMG_PROMPTS.md              그림 요청 지시문
```

重新生成：`cd src && python3 make_nb.py 01 && python3 build.py`

## 📄 许可 · 署名

文字与代码遵循 [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/deed.vi)。角色插画（博士、助手 Haru、果蝇研究员、算盘宝、实习生西娅·茉雅、X1·X2·X3）未经版权人许可不得再利用。

来源标注示例：「Haru Bot 2 · 大脑篇 — 15周深度学习入门书」，Ahn Sangsun（M-Robo 有限公司），https://adminmrobo.github.io/deep_learning_class_lab/index.zh.html ，CC BY-NC 4.0

---

<a id="ja"></a>

# ハル2 · 脳編 — 15週 ディープラーニング基本書

ショウジョウバエ研究員と主算ボットが暴走しました。助手ハルをまねた仮想人間 **ハル2** の脳を作るというのです。ハルはパニックに陥り、博士は「これは研究テーマだ」と目を輝かせています。インターンのシア・モアはハル先輩がもう一人増えると喜び、シルエットのX1・X2・X3は顔のある新しいNPCに感動しました。

この本はその脳を **ニューロン一つからGPTまで** 15週かけて組み立て、ディープラーニングを一から学ぶインタラクティブなウェブ教材です。インストールは不要で、ブラウザでボタンを押すと図と数字が一緒に変わります。

- **閲覧** https://adminmrobo.github.io/deep_learning_class_lab/index.ja.html
- **前編** [ハル1 · AIエージェント公式属性ガイド](https://adminmrobo.github.io/agentic_ai_crash_guide/)
- **著者** Ahn Sangsun（(株)M-Robo 代表） · [紹介](https://adminmrobo.github.io/who_am_i/who_am_i.html) · [www.ahnboat.xyz](https://www.ahnboat.xyz)
- **ライセンス** 文章とコードは CC BY-NC 4.0（キャラクターの絵を除く）

## 言語

このシリーズは韓国語の原本と外国語版6つで見ることができます。

- 選び方: 画面最上部のメニューの 🌐 言語選択ボックス、または右下の 🌐 バナーから選びます。選んだ言語はブラウザに記憶されます。
- 自動切り替え: 韓国語ページに初めて入ると、ブラウザの言語が対応言語の場合にその言語版へ移ります。翻訳版のアドレスで入った場合はそのまま開きます。
- アドレスの末尾に `?lang=en` のように付けると、その言語ですぐ開きます。
- 言語版のファイルは `名前.言語コード.html` の形です。

<!-- i18n:langtable -->
| 言語 | ファイル名 | すぐ見る |
|---|---|---|
| 한국어 | `index.html` | [すぐ見る](https://adminmrobo.github.io/deep_learning_class_lab/index.html) |
| English | `index.en.html` | [すぐ見る](https://adminmrobo.github.io/deep_learning_class_lab/index.en.html) |
| 中文 | `index.zh.html` | [すぐ見る](https://adminmrobo.github.io/deep_learning_class_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [すぐ見る](https://adminmrobo.github.io/deep_learning_class_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [すぐ見る](https://adminmrobo.github.io/deep_learning_class_lab/index.uz.html) |
| Русский | `index.ru.html` | [すぐ見る](https://adminmrobo.github.io/deep_learning_class_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [すぐ見る](https://adminmrobo.github.io/deep_learning_class_lab/index.vi.html) |
<!-- /i18n:langtable -->

## 🚀 すぐに始める

1. [最初の画面](https://adminmrobo.github.io/deep_learning_class_lab/index.ja.html)でプロローグを読みます。
2. [1週 · なぜディープラーニングか](https://adminmrobo.github.io/deep_learning_class_lab/w01_why_deep_learning.ja.html)に進みます。忙しければ、いちばん上の **近道** だけをたどってもかまいません。
3. 各週の終わりのクイズに正解すると、ハル2に脳の部品が取り付けられ、ハルのパニックゲージが下がります。

## この本の約束 — 式 ↔ コード

どのステップにも **式 ↔ コードの対応表** があります。数式の記号一つがコードの何行目に対応するかを結びつけて示し、そのコードはノートで実際に実行した結果とともに置いてあります。ページの数字はすべて実行結果です。

## 🗺 15週の目次

前半（1〜7週）は **感覚 — どうやって見分けるか**、後半（9〜14週）は **認知 — 見分けたものを覚え、思い出し、話すか** です。前の週の限界が次の週の問いになります。

| 週 | タイトル | 脳の部品 | 状態 |
|---|---|---|---|
| 1 | [なぜディープラーニングか — 規則では当てられない](w01_why_deep_learning.ja.html) | 最初のニューロンの種 | 公開 |
| 2 | [直線一本では足りない — 多層パーセプトロンと誤差逆伝播法](w02_mlp_backprop.ja.html) | 隠れ層の回路板 | 公開 |
| 3 | [道具を手にする — テンソルとフレームワーク](w03_tensor_framework.ja.html) | テンソルの作業台 | 公開 |
| 4 | [下る道を選ぶ — 勾配降下法・学習率・初期化](w04_gradient_descent.ja.html) | 学習速度のダイヤル | 公開 |
| 5 | [丸暗記せず、より当てる — オプティマイザと正則化](w05_optimizer_regularization.ja.html) | 枝刈りのハサミ | 公開 |
| 6 | [走査するフィルタ — 畳み込みとプーリング](w06_convolution.ja.html) | 複眼レンズ | 公開 |
| 7 | [最初のCNN — LeNet-5](w07_lenet5.ja.html) | 数字を読む目のチップ | 公開 |
| **8** | [**中間ボス — 初出勤の試験**](w08_midterm_boss.ja.html)（シア版 vs モア版のハル） · [正解・配点](answers.ja.html) | — | 公開 |
| 9 | [経験を借りる — CNNの系譜と転移学習](w09_cnn_family_transfer.ja.html) | 経験のアルバム | 公開 |
| 10 | [要約して覚え、思い出す — オートエンコーダとGAN](w10_autoencoder_gan.ja.html) | 夢のプロジェクター | 公開 |
| 11 | [時間の中で覚え、忘れる — RNN・LSTM・GRU](w11_rnn_lstm_gru.ja.html) | 時間メモ帳と消しゴム | 公開 |
| 12 | 聞いて理解してから話す — PyTorch・テキスト・エンコーダ-デコーダ](w12_pytorch_text_seq2seq.ja.html) | 通訳ヘッドセット | 公開 |
| 13 | 必要なところに注意を向ける — Transformerの構造と組み立て](w13_transformer.ja.html) | 注意のスポットライト | 公開 |
| 14 | 次の言葉を予想しながら会話する — GPTからChatGPTまで](w14_gpt_chatgpt.ja.html) | 会話エンジン | 公開 |
| **15** | [**最終ボス — ひとりでハル勤務**](w15_final_boss.ja.html)（シア版 vs モア版のハル、ハルの同意） · [正解・配点](answers_final.ja.html) | — | 公開 |

## 👥 研究室のみなさん

| 名前 | このシリーズでの役割 |
|---|---|
| 博士 | 仮想のハルを作ることに誰より関心。概念を解き、判定は数字で |
| 助手（ハル） | 自分をまねた仮想人間にパニック。それでも実験を自分で回し、難しい記号を代わりに尋ねる |
| ショウジョウバエ研究員 | 暴走① 「ニューロン一つから！」基準線と初めて見るデータで確かめ、毎週次週の問いを出す |
| 主算ボット | 暴走② 「いちばん大きく、一度に！」試験週の評価団長 |
| シア · モア | インターン。それぞれシア版・モア版のハルを組み立て、中間・期末で競う |
| X1 · X2 · X3 | シルエットのエキストラ。魚市場の選別工場（X1）、金融・セキュリティ（X2）、サービス・メディア（X3）の出勤ミションの依頼人 |

## 🧑‍🏫 講義をされる方へ

ウェブページは一人で読む教材なので、授業時間は決めていません。[講義スライド指針書](https://adminmrobo.github.io/deep_learning_class_lab/lecture_kit.ja.html)で週・講義時間（50〜180分）・実習の割合・聴衆・作りたい形式を選ぶと、その時間に合わせたスライド制作指針書（マークダウン）を作ります。スライド数、区間ごとの時間割、スライドごとに入れる内容と発表者ノート、実習の進行表が入っており、時間が短くても式 ↔ コードのスライドは省きません。

## 💻 コードの実行（Colab）

`notebooks/` フォルダのノート（例: `w01_perceptron.ipynb`）を [Colab](https://colab.research.google.com/) に上げ、上から順に実行してください。データはGitHubから直接読みます。ページの「実行結果」の箱と同じ数字が出るはずです。

## 📊 データ

| ファイル | 内容 |
|---|---|
| `data/fish_market_full.csv` | 魚7種159匹 — 種、重さ（g）、長さ三つ（cm）、高さ（cm）、幅（cm）。出典: [ml_project_lab](https://github.com/adminmrobo/ml_project_lab) |
| `data/airline_passengers.csv` | 1949〜1960年の月別国際線旅客数（千人）。11週で使用 |

## 📁 フォルダ

```
index.html                  처음 화면 (프롤로그 · 식구 · 두뇌 조립 현황 · 15주 지도)
w01_why_deep_learning.html  1주
w02_mlp_backprop.html       2주
w03_tensor_framework.html   3주
w04_gradient_descent.html   4주
w05_optimizer_regularization.html   5주
w06_convolution.html   6주
w07_lenet5.html   7주
w08_midterm_boss.html   8주 중간 보스
answers.html   8주 교수용 정답·배점
w09_cnn_family_transfer.html   9주
w10_autoencoder_gan.html   10주
w11_rnn_lstm_gru.html   11주
w12_pytorch_text_seq2seq.html   12주
w13_transformer.html   13주
w14_gpt_chatgpt.html   14주
w15_final_boss.html    15주 기말
answers_final.html     기말 정답·배점(교수용)
lecture_kit.html            강의 슬라이드 지침서 만들기 (강의 시간 선택)
notebooks/                  주차별 실습 노트북 (실행 결과 포함)
data/                       공통 데이터
assets/avatar/              캐릭터 표정 그림
assets/img/                 공유 미리보기 등
src/                        빌드 코드 (build.py · page_*.py · code_w*.py · engine_w*.js · brain.js · style.css · items.py)
IMG_PROMPTS.md              그림 요청 지시문
```

作り直し: `cd src && python3 make_nb.py 01 && python3 build.py`

## 📄 ライセンス · 出典表記

文章とコードは [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/deed.vi) です。キャラクターの絵（博士、助手ハル、ショウジョウバエ研究員、主算ボット、インターンのシア・モア、X1・X2・X3）は著作権者の許可なく再利用できません。

出典の表記例：「ハルボット 2 · 脳編 — 15週 ディープラーニング基本書」、Ahn Sangsun（(株)M-Robo）、https://adminmrobo.github.io/deep_learning_class_lab/index.ja.html 、CC BY-NC 4.0

---

<a id="uz"></a>

# Haru-2 · miya qismi — 15 haftalik chuqur o‘rganish asosiy darsligi

Meva pashshasi tadqiqotchisi va Xisobchi bot jinnilik qilishdi. Yordamchi Haruni andoza qilgan virtual odam **Haru-2** miyasini yasamoqchi bo‘lishdi. Haru vahimaga tushdi, Doktor “bu tadqiqot mavzusi” deb ko‘zlari yonib ketdi. Stajyorlar Sia va Moa Haru opasi yana bitta bo‘lishidan xursand bo‘lishdi, siluet X1, X2, X3 esa yuzli yangi NPC’lardan hayratga tushdi.

Bu kitob o‘sha miyani **bitta neyrondan GPT gacha** 15 hafta davomida yig‘ib, chuqur o‘rganishni noldan o‘rgatadigan interaktiv veb darslikdir. Hech narsa o‘rnatmasdan, brauzerda tugmani bossangiz rasm va raqamlar birga o‘zgaradi.

- **Ko‘rish** https://adminmrobo.github.io/deep_learning_class_lab/index.uz.html
- **Oldingi qism** [Haru-1 · AI agentining rasmiy xususiyatlar qo‘llanmasi](https://adminmrobo.github.io/agentic_ai_crash_guide/)
- **Muallif** Ahn Sangsun ((M-Robo MCHJ rahbari) · [Tanishuv](https://adminmrobo.github.io/who_am_i/who_am_i.html) · [www.ahnboat.xyz](https://www.ahnboat.xyz)
- **Litsenziya** Matn va kod CC BY-NC 4.0 (personaj rasmlari bundan mustasno)

## Til

Bu seriya koreys tilidagi asl nusxasi va 6 ta chet tili tarjimasi bilan o‘qiladi.

- Tanlash: sahifaning eng yuqori menyusidagi 🌐 til tanlash qutisi yoki pastki o‘ng burchakdagi 🌐 bannerdan tanlang. Tanlangan til brauzerda eslab qolinadi.
- Avtomatik o‘tish: koreyscha sahifaga birinchi marta kirganda, brauzer tili qo‘llab-quvvatlanadigan bo‘lsa, o‘sha tildagi nusxaga o‘tkaziladi. Tarjima manzili orqali kirilsa, shu sahifa ochiladi.
- Manzil oxiriga `?lang=en` kabi qo‘shsangiz, o‘sha tilda to‘g‘ridan-to‘g‘ri ochiladi.
- Tilli fayllar `nom.tilkodi.html` ko‘rinishida.

<!-- i18n:langtable -->
| Til | Fayl nomi | To‘g‘ridan-to‘g‘ri ochish |
|---|---|---|
| 한국어 | `index.html` | [Ochish](https://adminmrobo.github.io/deep_learning_class_lab/index.html) |
| English | `index.en.html` | [Ochish](https://adminmrobo.github.io/deep_learning_class_lab/index.en.html) |
| 中文 | `index.zh.html` | [Ochish](https://adminmrobo.github.io/deep_learning_class_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Ochish](https://adminmrobo.github.io/deep_learning_class_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Ochish](https://adminmrobo.github.io/deep_learning_class_lab/index.uz.html) |
| Русский | `index.ru.html` | [Ochish](https://adminmrobo.github.io/deep_learning_class_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Ochish](https://adminmrobo.github.io/deep_learning_class_lab/index.vi.html) |
<!-- /i18n:langtable -->

## 🚀 Darhol boshlash

1. [Bosh sahifada](https://adminmrobo.github.io/deep_learning_class_lab/index.uz.html) kirish qismini o‘qing.
2. [1-hafta · Nega chuqur o‘rganish](https://adminmrobo.github.io/deep_learning_class_lab/w01_why_deep_learning.uz.html) ga kiring. Vaqtingiz kam bo‘lsa, eng yuqoridagi **qisqa yo‘l**ni kuzatishingiz mumkin.
3. Har hafta oxiridagi testga to‘g‘ri javob bersangiz, Haru-2 ga miya qismi o‘rnatiladi va Haruning vahima o‘lchagichi pasayadi.

## Bu kitobning shartnomasi — formula ↔ kod

Har bir bosqichda **formula ↔ kod moslik jadvali** bor. Formuladagi har bir belgi kodning qaysi qatoriga mos kelishini ko‘rsatadi va o‘sha kod noutbukda haqiqatan ishga tushirilgan natija bilan birga beriladi. Sahifadagi raqamlarning hammasi ishga tushirish natijasidir.

## 🗺 15 haftalik mundarija

Birinchi yarmi (1–7-hafta) **sezgi — qanday tanish**, ikkinchi yarmi (9–14-hafta) **idrok — tanilgan narsani eslab qolish, eslash va gapirish** haqida. Oldingi haftaning cheklovi keyingi haftaning savoliga aylanadi.

| Hafta | Sarlavha | Miya qismi | Holat |
|---|---|---|---|
| 1 | [Nega chuqur o‘rganish — qoidalar bilan topib bo‘lmaydi](w01_why_deep_learning.uz.html) | Birinchi neyron urug‘i | Ochiq |
| 2 | [Bitta to‘g‘ri chiziq yetmaydi — ko‘p qatlamli perseptron va teskari tarqalish](w02_mlp_backprop.uz.html) | Yashirin qatlam platasi | Ochiq |
| 3 | [Vositani qo‘lga olish — tenzor va freymvork](w03_tensor_framework.uz.html) | Tenzor ish stoli | Ochiq |
| 4 | [Pastga tushish yo‘lini tanlash — gradiyent tushish, o‘rganish tezligi, initsializatsiya](w04_gradient_descent.uz.html) | O‘rganish tezligi tugmasi | Ochiq |
| 5 | [Kamroq yodlab ko‘proq topish — optimizator va muntazamlashtirish](w05_optimizer_regularization.uz.html) | Shoxlarni kesuvchi qaychi | Ochiq |
| 6 | [Ko‘zdan kechiruvchi filtr — konvolyutsiya va pooling](w06_convolution.uz.html) | Ko‘p ko‘zli linza | Ochiq |
| 7 | [Birinchi CNN — LeNet-5](w07_lenet5.uz.html) | Raqam o‘qiydigan ko‘z chip | Ochiq |
| **8** | [**O‘rta boss — birinchi ish kuni imtihoni**](w08_midterm_boss.uz.html) (Sia varianti vs Moa varianti Haru) · [Javoblar va ball](answers.uz.html) | — | Ochiq |
| 9 | [Tajribani qarz olish — CNN avlodlari va transfer o‘rganish](w09_cnn_family_transfer.uz.html) | Tajriba albomi | Ochiq |
| 10 | [Qisqartirib eslab qolish va eslash — avtoenkoder va GAN](w10_autoencoder_gan.uz.html) | Tush proyektori | Ochiq |
| 11 | [Vaqt ichida eslab qolish va unutish — RNN·LSTM·GRU](w11_rnn_lstm_gru.uz.html) | Vaqt daftari va oʻchirgich | Ochiq |
| 12 | [Eshitib tushunib keyin gapirish — PyTorch, matn, kodlovchi-dekoder](w12_pytorch_text_seq2seq.uz.html) | Tarjima quloqchini | Ochiq |
| 13 | [Kerakli joyga e’tibor qaratish — transformer tuzilishi va yig‘ish](w13_transformer.uz.html) | E’tibor projektori | Ochiq |
| 14 | [Keyingi so‘zni oldindan kutib suhbat — GPTdan ChatGPTgacha](w14_gpt_chatgpt.uz.html) | Suhbat dvigateli | Ochiq |
| **15** | [**Yakuniy boss — Haru bir o‘zi ish kuni**](w15_final_boss.uz.html) (Sia varianti vs Moa varianti Haru, Haruning roziligi) · [Javoblar va ball](answers_final.uz.html) | — | Ochiq |

## 👥 Laboratoriya oila a’zolari

| Ism | Bu seriyada |
|---|---|
| Doktor | Virtual Haru yasashga hammadan ko‘p qiziqadi. Tushunchalarni tushuntiradi, hukmni raqam bilan beradi |
| Yordamchi (Haru) | O‘zini andoza qilgan virtual odamdan vahimaga tushadi. Shunga qaramay tajribalarni o‘zi ishga tushiradi va murakkab belgilarni so‘rab turadi |
| Meva pashshasi tadqiqotchisi | Jinnilik ① “Avval bitta neyron!” Asos va yangi ma’lumot bilan tekshiradi, har hafta keyingi hafta savolini beradi |
| Xisobchi bot | Jinnilik ② “Eng katta, bir zarbada!” Test haftalarining baholash boshlig‘i |
| Sia · Moa | Stajyorlar. Har biri o‘z Sia va Moa Harusini yig‘ib o‘rta va yakuniy imtihonda bellashadi |
| X1 · X2 · X3 | Siluet statistlar. Baliq saralash zavodi (X1), moliya va xavfsizlik (X2), xizmat va media (X3) mijozlari ish kuni topshiriqlarini beradi |

## 🧑‍🏫 Ma’ruzachiga

Veb sahifa mustaqil o‘qiladigan darslik bo‘lgani uchun dars vaqtini belgilamadik. [Ma’ruza slaydi ko‘rsatmasi](https://adminmrobo.github.io/deep_learning_class_lab/lecture_kit.uz.html) sahifasida hafta, ma’ruza vaqti (50–180 daqiqa), amaliyot ulushi, tinglovchilar va yaratiladigan shaklni tanlasangiz, shu vaqtga moslangan slayd tuzish ko‘rsatmasi (markdown) yaratiladi. Slaydlar soni, bosqichlar bo‘yicha vaqt jadvali, har bir slaydga kiradigan mazmun va ma’ruzachi izohlari, amaliyot jadvali bo‘ladi. Vaqt qisqa bo‘lsa ham formula ↔ kod slaydlari olib tashlanmaydi.

## 💻 Kodni ishga tushirish (Colab)

`notebooks/` papkasidagi noutbukni (masalan, `w01_perceptron.ipynb`) [Colab](https://colab.research.google.com/) ga yuklab, tepadan boshlab ishga tushiring. Ma’lumot GitHubdan to‘g‘ridan-to‘g‘ri o‘qiladi. Sahifadagi “Ishga tushirish natijasi” qutisidagi bilan bir xil raqamlar chiqishi kerak.

## 📊 Ma’lumotlar

| Fayllar | Mazmun |
|---|---|
| `data/fish_market_full.csv` | 7 turdagi 159 ta baliq — tur, og‘irlik (g), uzunlik uchta (sm), balandlik (sm), kenglik (sm). Manba: [ml_project_lab](https://github.com/adminmrobo/ml_project_lab) |
| `data/airline_passengers.csv` | 1949–1960 yillardagi oylik xalqaro reys yo‘lovchilari soni (ming kishi). 11-haftada ishlatiladi |

## 📁 Papkalar

```
index.html                  처음 화면 (프롤로그 · 식구 · 두뇌 조립 현황 · 15주 지도)
w01_why_deep_learning.html  1주
w02_mlp_backprop.html       2주
w03_tensor_framework.html   3주
w04_gradient_descent.html   4주
w05_optimizer_regularization.html   5주
w06_convolution.html   6주
w07_lenet5.html   7주
w08_midterm_boss.html   8주 중간 보스
answers.html   8주 교수용 정답·배점
w09_cnn_family_transfer.html   9주
w10_autoencoder_gan.html   10주
w11_rnn_lstm_gru.html   11주
w12_pytorch_text_seq2seq.html   12주
w13_transformer.html   13주
w14_gpt_chatgpt.html   14주
w15_final_boss.html    15주 기말
answers_final.html     기말 정답·배점(교수용)
lecture_kit.html            강의 슬라이드 지침서 만들기 (강의 시간 선택)
notebooks/                  주차별 실습 노트북 (실행 결과 포함)
data/                       공통 데이터
assets/avatar/              캐릭터 표정 그림
assets/img/                 공유 미리보기 등
src/                        빌드 코드 (build.py · page_*.py · code_w*.py · engine_w*.js · brain.js · style.css · items.py)
IMG_PROMPTS.md              그림 요청 지시문
```

Qayta yaratish: `cd src && python3 make_nb.py 01 && python3 build.py`

## 📄 Litsenziya · manba ko‘rsatish

Matn va kod [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/deed.vi) asosida. Personaj rasmlari (Doktor, Yordamchi Haru, Meva pashshasi tadqiqotchisi, Xisobchi bot, stajyorlar Sia va Moa, X1·X2·X3) mualliflik huquqi egasining ruxsatisiz qayta ishlatilishi mumkin emas.

Manba koʻrsatish namunasi: «HaruBot 2 · Miya qismi — 15 haftalik chuqur oʻrganish asosiy qoʻllanma», Ahn Sangsun ((Ltd.) M-Robo), https://adminmrobo.github.io/deep_learning_class_lab/index.uz.html , CC BY-NC 4.0

---

<a id="ru"></a>

# Хару-2 · мозг — базовый учебник по глубокому обучению, 15 недель

Исследователь-дрозофила и АбаБот сошли с ума. Они хотят создать мозг виртуального человека **Хару-2** по образцу ассистента Хару. Хару в панике, Доктор говорит «это тема для исследования» и блестит глазами. Стажёрки Сия и Моа в восторге, что у них появился старший коллега Хару, а силуэты X1, X2 и X3 растроганы новыми NPC с лицами.

Эта книга — интерактивный веб-учебник: за 15 недель шаг за шагом собираем этот мозг, от **одного нейрона до GPT**, и учим глубокое обучение с нуля. Ничего устанавливать не нужно: нажимаете кнопки в браузере, и рисунки и числа меняются вместе.

- **Открыть** https://adminmrobo.github.io/deep_learning_class_lab/index.ru.html
- **Предыдущая часть** [Хару-1 · официальный гид по свойствам ИИ-агентов](https://adminmrobo.github.io/agentic_ai_crash_guide/)
- **Автор** Ан Сансон (генеральный директор M-Robo) · [О себе](https://adminmrobo.github.io/who_am_i/who_am_i.html) · [www.ahnboat.xyz](https://www.ahnboat.xyz)
- **Лицензия** тексты и код CC BY-NC 4.0 (кроме изображений персонажей)

## Языки

Эту серию можно читать на корейском оригинале и на шести иностранных переводах.

- Как выбрать: в верхнем меню выберите поле 🌐 Язык или баннер 🌐 в правом нижнем углу. Выбранный язык запоминается в браузере.
- Автоматический переход: при первом заходе на корейскую страницу, если язык браузера поддерживается, вас перенаправит на перевод. Если вы открыли адрес перевода, он откроется как есть.
- Чтобы сразу открыть нужный язык, добавьте в конец адреса что-то вроде `?lang=en`.
- Файлы переводов называются `имя.код_языка.html`.

<!-- i18n:langtable -->
| Языки | Имя файла | Открыть |
|---|---|---|
| 한국어 | `index.html` | [Открыть](https://adminmrobo.github.io/deep_learning_class_lab/index.html) |
| English | `index.en.html` | [Открыть](https://adminmrobo.github.io/deep_learning_class_lab/index.en.html) |
| 中文 | `index.zh.html` | [Открыть](https://adminmrobo.github.io/deep_learning_class_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Открыть](https://adminmrobo.github.io/deep_learning_class_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Открыть](https://adminmrobo.github.io/deep_learning_class_lab/index.uz.html) |
| Русский | `index.ru.html` | [Открыть](https://adminmrobo.github.io/deep_learning_class_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Открыть](https://adminmrobo.github.io/deep_learning_class_lab/index.vi.html) |
<!-- /i18n:langtable -->

## 🚀 Быстрый старт

1. Начните с [главной страницы](https://adminmrobo.github.io/deep_learning_class_lab/index.ru.html) и прочитайте пролог.
2. Затем перейдите к [Неделя 1 · Зачем глубокое обучение](https://adminmrobo.github.io/deep_learning_class_lab/w01_why_deep_learning.ru.html). Если времени мало, достаточно пройти **короткий путь** в самом верху.
3. Каждая неделя заканчивается викториной. Правильный ответ ставит на Хару-2 деталь мозга, и паника Хару снижается.

## Правило этой книги — формула ↔ код

На каждом шаге есть **таблица соответствия формула ↔ код**. Она показывает, какой символ формулы соответствует какой строке кода, а код дан вместе с результатом, полученным в ноутбуке. Все числа на страницах — результаты запусков.

## 🗺 Оглавление на 15 недель

Первая половина (недели 1–7) — **ощущение: как мы что-то распознаём**; вторая (недели 9–14) — **познание: запоминаем, вспоминаем и говорим ли то, что распознали**. Ограничение предыдущей недели становится вопросом следующей.

| Неделя | Название | Деталь мозга | Статус |
|---|---|---|---|
| 1 | [Зачем глубокое обучение — правила не угадают](w01_why_deep_learning.ru.html) | Зерно первого нейрона | Открыто |
| 2 | [Одной прямой мало — многослойный перцептрон и обратное распространение](w02_mlp_backprop.ru.html) | Плата скрытого слоя | Открыто |
| 3 | [Берём инструмент в руки — тензоры и фреймворки](w03_tensor_framework.ru.html) | Тензорный верстак | Открыто |
| 4 | [Выбираем путь вниз — градиентный спуск, скорость обучения, инициализация](w04_gradient_descent.ru.html) | Регулятор скорости обучения | Открыто |
| 5 | [Запоминать меньше, угадывать лучше — оптимизаторы и регуляризация](w05_optimizer_regularization.ru.html) | Ножницы для обрезки ветвей | Открыто |
| 6 | [Фильтр, который скользит по изображению — свёртка и пулинг](w06_convolution.ru.html) | Фасеточная линза | Открыто |
| 7 | [Первая CNN — LeNet-5](w07_lenet5.ru.html) | Глаз для чтения цифр | Открыто |
| **8** | [**Промежуточный босс — экзамен первого рабочего дня**](w08_midterm_boss.ru.html) (Сия против Моа-Хару) · [Ответы и баллы](answers.ru.html) | — | Открыто |
| 9 | [Берём чужой опыт — семейство CNN и transfer learning](w09_cnn_family_transfer.ru.html) | Альбом опыта | Открыто |
| 10 | [Запоминать через сжатие и вспоминать — автоэнкодеры и GAN](w10_autoencoder_gan.ru.html) | Проектор снов | Открыто |
| 11 | [Помнить и забывать во времени — RNN, LSTM, GRU](w11_rnn_lstm_gru.ru.html) | Записная бумажка с ластиком | Открыто |
| 12 | [Выслушать, понять, потом говорить — PyTorch, текст, encoder-decoder](w12_pytorch_text_seq2seq.ru.html) | Переводческая гарнитура | Открыто |
| 13 | [Уделять внимание там, где нужно — структура трансформера и сборка](w13_transformer.ru.html) | Прожектор внимания | Открыто |
| 14 | [Говорить, предугадывая следующее слово — от GPT до ChatGPT](w14_gpt_chatgpt.ru.html) | Движок диалога | Открыто |
| **15** | [**Финальный босс — один день работы в одиночку**](w15_final_boss.ru.html) (Хару-Сия против Хару-Моа, согласие Хару) · [Ответы и баллы](answers_final.ru.html) | — | Открыто |

## 👥 Сотрудники лаборатории

| Имя | Роль в этой серии |
|---|---|
| Доктор | Больше всех увлечён созданием виртуального Хару. Объясняет понятия, а вердикты выносит по цифрам |
| Ассистент (Хару) | Запаниковала, увидев свою виртуальную копию. Тем не менее сама запускает опыты и помогает разобраться в сложных символах |
| Исследователь-дрозофила | Безумие ① «Сначала один нейрон!» Проверяет на базовой линии и на новых данных, каждую неделю задаёт вопрос на следующую |
| АбаБот | Безумие ② «Сразу самое большое, и всё вместе!» Судья по тестовым неделям |
| Сия · Моа | Стажёрки. Каждая собирает своего Хару — Сию и Моа — и они соревнуются на промежуточном и финальном экзаменах |
| X1 · X2 · X3 | Силуэты-статисты. X1 — сортировочная фабрика морепродуктов, X2 — финансы и безопасность, X3 — сервисы и медиа: заказчики задач на выход на работу |

## 🧑‍🏫 Для преподавателей

Веб-страницы — учебник для самостоятельного чтения, поэтому время занятий не задано. В [руководстве по слайдам](https://adminmrobo.github.io/deep_learning_class_lab/lecture_kit.ru.html) выберите номер недели, длительность занятия (50–180 минут), долю практики, аудиторию и формат — и получите руководство по созданию слайдов (Markdown) под это время. Там есть число слайдов, тайминг по блокам, содержание каждого слайда и заметки докладчика, план практики. Даже при коротком занятии слайды «формула ↔ код» не выпадут.

## 💻 Запуск кода (Colab)

Загрузите ноутбук из папки `notebooks/` (например, `w01_perceptron.ipynb`) в [Colab](https://colab.research.google.com/) и запускайте сверху вниз. Данные читаются прямо с GitHub. Должны получиться те же числа, что в окне «Результат запуска» на странице.

## 📊 Данные

| Файлы | Содержание |
|---|---|
| `data/fish_market_full.csv` | 159 рыб 7 видов — вид, вес (г) и три размера (см): длина, высота, ширина. Источник: [ml_project_lab](https://github.com/adminmrobo/ml_project_lab) |
| `data/airline_passengers.csv` | Помесячное число пассажиров международных рейсов, 1949–1960 (тыс. человек). Используется на 11-й неделе |

## 📁 Папки

```
index.html                  처음 화면 (프롤로그 · 식구 · 두뇌 조립 현황 · 15주 지도)
w01_why_deep_learning.html  1주
w02_mlp_backprop.html       2주
w03_tensor_framework.html   3주
w04_gradient_descent.html   4주
w05_optimizer_regularization.html   5주
w06_convolution.html   6주
w07_lenet5.html   7주
w08_midterm_boss.html   8주 중간 보스
answers.html   8주 교수용 정답·배점
w09_cnn_family_transfer.html   9주
w10_autoencoder_gan.html   10주
w11_rnn_lstm_gru.html   11주
w12_pytorch_text_seq2seq.html   12주
w13_transformer.html   13주
w14_gpt_chatgpt.html   14주
w15_final_boss.html    15주 기말
answers_final.html     기말 정답·배점(교수용)
lecture_kit.html            강의 슬라이드 지침서 만들기 (강의 시간 선택)
notebooks/                  주차별 실습 노트북 (실행 결과 포함)
data/                       공통 데이터
assets/avatar/              캐릭터 표정 그림
assets/img/                 공유 미리보기 등
src/                        빌드 코드 (build.py · page_*.py · code_w*.py · engine_w*.js · brain.js · style.css · items.py)
IMG_PROMPTS.md              그림 요청 지시문
```

Пересборка: `cd src && python3 make_nb.py 01 && python3 build.py`

## 📄 Лицензия · указание источника

Тексты и код — [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/deed.vi). Изображения персонажей (Доктор, ассистент Хару, Исследователь-дрозофила, АбаБот, стажёрки Сия и Моа, X1, X2, X3) нельзя использовать повторно без разрешения правообладателя.

Пример указания источника: «ХАРУ-бот 2 · Часть Мозг — 15-недельное базовое руководство по глубокому обучению», Ahn Sangsun ((ООО) M-Robo), https://adminmrobo.github.io/deep_learning_class_lab/index.ru.html , CC BY-NC 4.0

---

<a id="vi"></a>

# Haru-bot 2 · Bản bộ não — Sách giáo khoa học sâu 15 tuần

Nhà nghiên cứu Ruồi giấm và AbaBot đã phát điên. Họ định tạo **Haru-bot 2**, một nhân vật ảo mô phỏng trợ lý Haru, và xây bộ não cho nó. Haru hoảng loạn, còn Tiến sĩ thì mắt sáng lên: 'Đây là đề tài nghiên cứu!'. Thực tập sinh Sia và Moa vui mừng vì sẽ có thêm một đàn chị Haru, còn các bóng đen X1·X2·X3 thì xúc động trước NPC mới có khuôn mặt.

Cuốn sách này là giáo trình web tương tác để lắp ráp bộ não đó **từ một nơ-ron đến GPT** trong 15 tuần, học học sâu từ đầu. Không cần cài đặt gì, chỉ cần bấm nút trên trình duyệt là hình vẽ và con số cùng thay đổi.

- **Xem** https://adminmrobo.github.io/deep_learning_class_lab/index.vi.html
- **Phần trước** [Haru-bot 1 · Hướng dẫn thuộc tính chính thức của tác nhân AI](https://adminmrobo.github.io/agentic_ai_crash_guide/)
- **Tác giả** Ahn Sangsun (Giám đốc (Cty) M-Robo) · [Giới thiệu](https://adminmrobo.github.io/who_am_i/who_am_i.html) · [www.ahnboat.xyz](https://www.ahnboat.xyz)
- **Giấy phép** Văn bản và mã theo CC BY-NC 4.0 (trừ tranh nhân vật)

## Ngôn ngữ

Bộ sách này có thể xem bằng bản gốc tiếng Hàn và 6 bản ngoại ngữ.

- Cách chọn: chọn trong hộp 🌐 Ngôn ngữ ở menu trên cùng hoặc băng 🌐 góc dưới bên phải. Ngôn ngữ đã chọn được trình duyệt ghi nhớ.
- Tự chuyển: lần đầu vào trang tiếng Hàn, nếu ngôn ngữ trình duyệt được hỗ trợ thì chuyển sang bản ngôn ngữ đó. Nếu vào bằng địa chỉ bản dịch thì mở đúng bản đó.
- Thêm `?lang=en` vào cuối địa chỉ để mở ngay bằng ngôn ngữ đó.
- Tệp bản ngôn ngữ có dạng `tên.mã_ngôn_ngữ.html`.

<!-- i18n:langtable -->
| Ngôn ngữ | Tên tệp | Xem ngay |
|---|---|---|
| 한국어 | `index.html` | [Xem ngay](https://adminmrobo.github.io/deep_learning_class_lab/index.html) |
| English | `index.en.html` | [Xem ngay](https://adminmrobo.github.io/deep_learning_class_lab/index.en.html) |
| 中文 | `index.zh.html` | [Xem ngay](https://adminmrobo.github.io/deep_learning_class_lab/index.zh.html) |
| 日本語 | `index.ja.html` | [Xem ngay](https://adminmrobo.github.io/deep_learning_class_lab/index.ja.html) |
| Oʻzbekcha | `index.uz.html` | [Xem ngay](https://adminmrobo.github.io/deep_learning_class_lab/index.uz.html) |
| Русский | `index.ru.html` | [Xem ngay](https://adminmrobo.github.io/deep_learning_class_lab/index.ru.html) |
| Tiếng Việt | `index.vi.html` | [Xem ngay](https://adminmrobo.github.io/deep_learning_class_lab/index.vi.html) |
<!-- /i18n:langtable -->

## 🚀 Bắt đầu ngay

1. Đọc phần mở đầu ở [trang đầu](https://adminmrobo.github.io/deep_learning_class_lab/index.vi.html).
2. Vào [Tuần 1 · Vì sao là học sâu](https://adminmrobo.github.io/deep_learning_class_lab/w01_why_deep_learning.vi.html). Nếu bận thì chỉ cần đi theo **đường tắt** ở đầu trang.
3. Mỗi tuần, trả lời đúng quiz cuối bài sẽ lắp một linh kiện não vào Haru-bot 2, và thanh hoảng loạn của Haru giảm xuống.

## Cam kết của cuốn sách — công thức ↔ mã

Mỗi bước đều có **bảng đối chiếu công thức ↔ mã**. Nó chỉ ra từng ký hiệu trong công thức tương ứng với dòng mã thứ mấy, và kèm theo mã đó cùng kết quả đã chạy thực tế trên notebook. Mọi con số trên trang đều là kết quả chạy.

## 🗺 Mục lục 15 tuần

Nửa đầu (tuần 1~7) là **cảm giác — nhận ra bằng cách nào**, nửa sau (tuần 9~14) là **nhận thức — ghi nhớ, nhớ lại và nói bằng cái đã nhận ra**. Giới hạn của tuần trước trở thành câu hỏi của tuần sau.

| Tuần | Tiêu đề | Linh kiện não | Trạng thái |
|---|---|---|---|
| 1 | [Vì sao là học sâu — quy tắc không đoán nổi](w01_why_deep_learning.vi.html) | Hạt giống neuron đầu tiên | Mở |
| 2 | [Một đường thẳng là chưa đủ — perceptron nhiều lớp và lan truyền ngược](w02_mlp_backprop.vi.html) | Bảng mạch lớp ẩn | Mở |
| 3 | [Cầm công cụ trong tay — tensor và framework](w03_tensor_framework.vi.html) | Bàn tensor | Mở |
| 4 | [Chọn đường đi xuống — hạ gradient·tốc độ học·khởi tạo](w04_gradient_descent.vi.html) | Núm tốc độ học | Mở |
| 5 | [Nhớ ít hơn mà đoán đúng hơn — bộ tối ưu và điều chuẩn](w05_optimizer_regularization.vi.html) | Kéo tỉa nhánh | Mở |
| 6 | [Bộ lọc quét qua — tích chập và gộp](w06_convolution.vi.html) | Thấu kính mắt kép | Mở |
| 7 | [CNN đầu tiên — LeNet-5](w07_lenet5.vi.html) | Con chip mắt đọc số | Mở |
| **8** | [**Boss giữa kỳ — kỳ thi ngày đầu đi làm**](w08_midterm_boss.vi.html) (Sia-bản vs Moa-bản Haru) · [Đáp án·thang điểm](answers.vi.html) | — | Mở |
| 9 | [Mượn kinh nghiệm — dòng họ CNN và học chuyển giao](w09_cnn_family_transfer.vi.html) | Album kinh nghiệm | Mở |
| 10 | [Tóm tắt để ghi nhớ và nhớ lại — autoencoder và GAN](w10_autoencoder_gan.vi.html) | Máy chiếu giấc mơ | Mở |
| 11 | [Nhớ và quên theo thời gian — RNN·LSTM·GRU](w11_rnn_lstm_gru.vi.html) | Sổ ghi nhớ thời gian và tẩy | Mở |
| 12 | [Nghe, hiểu rồi nói — PyTorch·văn bản·encoder-decoder](w12_pytorch_text_seq2seq.vi.html) | Tai nghe phiên dịch | Mở |
| 13 | [Chú ý đúng chỗ cần — cấu trúc và lắp ráp Transformer](w13_transformer.vi.html) | Đèn sân khấu chú ý | Mở |
| 14 | [Trò chuyện đoán trước lời tiếp theo — từ GPT đến ChatGPT](w14_gpt_chatgpt.vi.html) | Động cơ hội thoại | Mở |
| **15** | [**Boss cuối — làm việc một ngày một mình**](w15_final_boss.vi.html) (Sia-bản vs Moa-bản Haru, sự đồng ý của Haru) · [Đáp án·thang điểm](answers_final.vi.html) | — | Mở |

## 👥 Các thành viên phòng nghiên cứu

| Tên | Trong bộ này |
|---|---|
| Tiến sĩ | Quan tâm nhất đến việc tạo ra Haru ảo. Giải thích khái niệm, phán quyết bằng số |
| Trợ lý (Haru) | Hoảng loạn vì bị mô phỏng thành người ảo. Nhưng vẫn tự chạy thí nghiệm và hỏi thay những ký hiệu khó |
| Nhà nghiên cứu Ruồi giấm | Phát điên ① "Từ một nơ-ron!" Kiểm chứng bằng đường cơ sở và dữ liệu chưa thấy, mỗi tuần đặt câu hỏi cho tuần sau |
| AbaBot | Phát điên ② "To nhất, một lần!" Trưởng ban chấm điểm các tuần thi |
| Sia · Moa | Thực tập sinh. Mỗi người lắp Haru bản Sia và bản Moa, thi đấu giữa kỳ và cuối kỳ |
| X1 · X2 · X3 | Bóng đen phụ. Người ủy thác nhiệm vụ đi làm: nhà máy phân loại hải sản (X1), tài chính·bảo mật (X2), dịch vụ·truyền thông (X3) |

## 🧑‍🏫 Gửi giảng viên

Trang web là giáo trình để đọc một mình nên không định sẵn giờ học. Ở [hướng dẫn bộ slide bài giảng](https://adminmrobo.github.io/deep_learning_class_lab/lecture_kit.vi.html), bạn chọn tuần, thời lượng (50~180 phút), tỉ lệ thực hành, đối tượng và định dạng muốn làm, rồi nhận được hướng dẫn làm slide (markdown) đúng với thời gian đó. Gồm số slide, lịch thời gian theo từng phần, nội dung từng slide và ghi chú người thuyết trình, cùng bảng tiến trình thực hành. Dù thời gian ngắn cũng không bỏ slide công thức ↔ mã.

## 💻 Chạy mã (Colab)

Tải notebook trong thư mục `notebooks/` (ví dụ `w01_perceptron.ipynb`) lên [Colab](https://colab.research.google.com/) và chạy từ trên xuống. Dữ liệu được đọc trực tiếp từ GitHub. Kết quả phải ra các số giống hộp 'Kết quả chạy' của trang.

## 📊 Dữ liệu

| Tệp | Nội dung |
|---|---|
| `data/fish_market_full.csv` | 159 con cá 7 loài — loài, khối lượng (g), ba kích thước dài (cm), cao (cm), rộng (cm). Nguồn: [ml_project_lab](https://github.com/adminmrobo/ml_project_lab) |
| `data/airline_passengers.csv` | Số hành khách quốc tế theo tháng 1949~1960 (nghìn người). Dùng ở tuần 11 |

## 📁 Thư mục

```
index.html                  처음 화면 (프롤로그 · 식구 · 두뇌 조립 현황 · 15주 지도)
w01_why_deep_learning.html  1주
w02_mlp_backprop.html       2주
w03_tensor_framework.html   3주
w04_gradient_descent.html   4주
w05_optimizer_regularization.html   5주
w06_convolution.html   6주
w07_lenet5.html   7주
w08_midterm_boss.html   8주 중간 보스
answers.html   8주 교수용 정답·배점
w09_cnn_family_transfer.html   9주
w10_autoencoder_gan.html   10주
w11_rnn_lstm_gru.html   11주
w12_pytorch_text_seq2seq.html   12주
w13_transformer.html   13주
w14_gpt_chatgpt.html   14주
w15_final_boss.html    15주 기말
answers_final.html     기말 정답·배점(교수용)
lecture_kit.html            강의 슬라이드 지침서 만들기 (강의 시간 선택)
notebooks/                  주차별 실습 노트북 (실행 결과 포함)
data/                       공통 데이터
assets/avatar/              캐릭터 표정 그림
assets/img/                 공유 미리보기 등
src/                        빌드 코드 (build.py · page_*.py · code_w*.py · engine_w*.js · brain.js · style.css · items.py)
IMG_PROMPTS.md              그림 요청 지시문
```

Tạo lại: `cd src && python3 make_nb.py 01 && python3 build.py`

## 📄 Giấy phép · ghi nguồn

Văn bản và mã theo [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/deed.vi). Tranh nhân vật (Tiến sĩ, trợ lý Haru, Nhà nghiên cứu Ruồi giấm, AbaBot, thực tập sinh Sia·Moa, X1·X2·X3) không được tái sử dụng khi chưa có sự cho phép của tác giả.

Ví dụ ghi nguồn: 「Haru bot 2 · Phần bộ não — Giáo trình học sâu tuần 15」, Ahn Sangsun (M-Robo), https://adminmrobo.github.io/deep_learning_class_lab/index.vi.html , CC BY-NC 4.0
