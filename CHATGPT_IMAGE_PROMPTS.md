# ChatGPT 그림 요청문 — 하루봇 2 · 두뇌 편 (연구소 식구 버전)

ChatGPT 채팅 창에 그대로 붙여 넣어 쓰는 요청문입니다(API가 아니라 대화로 요청). 표지 1장, 주차 그림 15장, 단계·의뢰 그림 97장으로 모두 113장입니다. 표지(`cover.webp`)는 받아서 넣었습니다.

## 쓰는 순서

1. **새 대화를 하나 열고 「0. 첫 메시지」를 먼저 보냅니다.** 캐릭터 참고 그림을 함께 올리면 그림체가 맞습니다. 요청 꾸러미 `ref/` 폴더의 그림(표지와 표지에서 잘라 낸 캐릭터 7장)을 올립니다.
2. 같은 대화에서 **표지부터** 요청합니다. 표지 그림체가 마음에 들면, 이후 요청마다 "표지와 같은 그림체로"라는 말이 이미 들어 있으니 차례대로 보내면 됩니다.
3. 한 번에 한 장씩 요청합니다. 마음에 들지 않으면 "같은 구도로 ○○만 고쳐 줘"처럼 고칠 점만 말합니다.
4. 받은 그림은 아래 파일 이름으로 `assets/img/`에 넣습니다. 다음 빌드부터 표지는 처음 화면 맨 위에, 주차 그림은 그 주 머리(히어로) 오른쪽에 자동으로 들어갑니다.
   - 표지 `cover.webp` 1600×900, 220 KB 이하 · 주차 그림 `ch_w01.webp` ~ `ch_w15.webp` 1600×900, 220 KB 이하(LANCZOS로 줄여 WebP 저장)
   - 단계 그림 `lv_wNN_sK.webp`(NN주 K단계), 의뢰 그림 `lv_w08_ta.webp`처럼 — 1200×800, 180 KB 이하. 각 단계 제목 바로 아래에 들어갑니다.
   - 이름을 맞추기 번거로우면 받은 그대로 올려 주세요. 순서대로 이름을 붙여 넣겠습니다.

## 0. 첫 메시지 (그림체와 기준 — 한 번만)

```text
지금부터 한 시리즈의 그림 16장을 한 장씩 부탁할게요. 모든 그림에 아래 규칙을 똑같이 지켜 주세요.

[그림체]
- 16-bit RPG pixel art, drawn natively at 1600 px wide or larger, with small, dense pixels so faces, hands and props are finely detailed. Bold dark outline, 2–3 tone shading.
- Bright white research-lab setting (white walls, light teal and soft orange accents). 16:9 landscape. Main characters and key props inside the central 60% of the width.
- Do not draw it on a small grid and upscale it; no big chunky square blocks.

[연구소 식구 — 첨부한 참고 그림과 같은 겉모습]
- 박사: adult man, round glasses, one white streak in dark hair, white lab coat.
- 하루(조수): adult woman in her twenties, pink hair in two round buns with a navy streak, lavender hoodie under a white lab coat, jeans.
- 초파리 연구원: small fruit-fly researcher, black body, red compound eyes, blue helmet with a gold line and pink/blue cables trailing back, white lab coat, transparent wings.
- 주판봇: robot with a round white head, short antenna, black face screen with yellow eyes, blue light on the chest, floating short body.
- 시아(인턴): adult woman in her twenties, long straight black hair, black long-sleeve work dress with a grey bow and a white frilled apron.
- 모아(인턴): adult woman in her twenties, long light-brown hair with a white frilled headpiece and white ribbon, mustard cardigan, red plaid bow, white frilled apron.
- X1·X2·X3: three plain black silhouettes of adult office workers (client roles), no faces.
- 하루봇 2: a desk monitor with an orange frame showing 하루's pixel face, connected by a cable to a pink pixel "brain" with 13 empty sockets (7 on the upper half, 6 on the lower half).

[지킬 것]
All characters are adults (women in their twenties unless stated) with adult faces and adult proportions of about 7 heads tall (horizontally longer eyes, a defined nose); never childlike.
Broadcast-safe, general TV level: natural adult body shapes and fitted everyday clothing are fine, in any pose or camera angle; no nudity, no underwear or lingerie, no see-through clothing, nothing explicit.
No school uniforms or school clothing.
Not resembling any real person or famous character; no text, letters, numbers or logos in the image (screens, papers and signs show only simple shapes or color blocks).
No weapons, no blood.

이해했으면 "준비 완료"라고만 답해 주세요. 그림은 다음 메시지부터 한 장씩 부탁할게요.
```

## 1. 표지 — `cover.webp`

```text
[표지] 위 규칙 그대로, 16:9 한 장을 그려 주세요.
A bright white lab. In the center, the 하루봇 2 monitor (orange frame, 하루's pixel face looking surprised) stands on a desk, cabled to a big pink pixel brain with 13 empty glowing sockets. From the left, the fruit-fly researcher carries one tiny glowing neuron toward the brain; from the right, 주판봇 hauls a huge tangled bundle of circuit boards toward it, both racing to plug parts in. Behind them the real 하루 holds her head with both hands in a comic panic. 박사 leans in with a magnifying glass, fascinated. 시아 and 모아 clap happily at the side, each holding a small toolbox. In the far background X1, X2 and X3 silhouettes wipe tears, deeply moved. Cheerful, busy, comedic mood.
```

## 2. 주차 그림 — `ch_w01.webp` ~ `ch_w15.webp`

각 요청문 앞에 **"표지와 같은 그림체와 규칙으로, 16:9 한 장"**이 들어 있습니다.

### 1주 왜 딥러닝인가 — `ch_w01.webp`
```text
[1주] 표지와 같은 그림체와 규칙으로, 16:9 한 장.
A fish-market sorting line inside the lab. On a whiteboard on the left, a long rule table (only lines and boxes, no letters) is crossed out with one big red stroke. In the center, 박사 holds up one glowing artificial neuron: three thin input lines join into a round node with a small step-shaped curve next to it. 하루 compares it with a model of a real nerve cell on the desk. The fruit-fly researcher sorts fish on a conveyor into two baskets, and a straight yellow line of light separates big fish from small fish. The first socket of the pink brain glows with a small sprout-shaped part.
```

### 2주 직선 하나로는 부족하다 — `ch_w02.webp`
```text
[2주] 표지와 같은 그림체와 규칙으로, 16:9 한 장.
A big floor board with four round tiles at the corners of a square: two diagonal tiles glow orange and the other two are dark. 주판봇 tries to split them with one long straight pole and keeps failing, scratching its head. The fruit-fly researcher calmly lays down two poles that form a band between them, and the orange tiles fall neatly inside the band. Above them hangs a layered neuron sculpture (3 → 5 → 1 nodes) where small red sparks travel backwards along the connections. 하루 writes on a clipboard. The second brain socket glows with a small circuit-board part.
```

### 3주 도구를 손에 쥔다 — `ch_w03.webp`
```text
[3주] 표지와 같은 그림체와 규칙으로, 16:9 한 장.
A workshop table full of stackable glass boxes: a single cube, a row of cubes, a flat tray of cubes and a deep block of cubes, like toy building blocks of increasing dimension. 하루 stacks Lego-like layer blocks into a neat tower (input, hidden, output). 박사 presses a big round "record" button on a tape machine whose tape winds forward in green and rewinds in orange. The fruit-fly researcher weighs a fish on a scale while measuring its length with a ruler. The third brain socket glows with a small workbench part.
```

### 4주 내려가는 길을 고른다 — `ch_w04.webp`
```text
[4주] 표지와 같은 그림체와 규칙으로, 16:9 한 장.
A large tabletop terrain model of a valley shaped like a bowl, with contour rings. Three small marbles roll down: one takes tiny cautious steps, one rolls smoothly to the bottom, one bounces wildly across the valley and flies off the edge while 주판봇 gasps. 하루 turns a big dial with three stops (small, medium, large) on a control panel. The fruit-fly researcher reshapes a long narrow valley into a round one with a rolling pin. 박사 times them with a stopwatch. The fourth brain socket glows with a small dial part.
```

### 5주 덜 외우고 더 맞힌다 — `ch_w05.webp`
```text
[5주] 표지와 같은 그림체와 규칙으로, 16:9 한 장.
A race on a valley model: six small toy cars with different colored flags take different paths to the bottom; one with a heavy flywheel overshoots and swings back. On the right, a neuron sculpture where about half of the nodes are switched off with little red caps, and 하루 removes caps at random with a grabber. A wall chart shows two lines going down and then one of them starting to rise; 박사 points at the turning point with a pointer and raises a stop sign (blank, no letters). The fruit-fly researcher trims an overgrown plant with garden scissors. The fifth brain socket glows with a small scissors part.
```

### 6주 훑어보는 필터 — `ch_w06.webp`
```text
[6주] 표지와 같은 그림체와 규칙으로, 16:9 한 장.
A big lightboard showing a pixelated handwritten-looking curve (a shape only, not a readable digit or letter). The fruit-fly researcher slides a small 3×3 glass window across it like a magnifier, and each spot it passes lights up on a smaller board on the right. Her red compound eyes reflect a grid pattern. 하루 holds several small colored filter glasses fanned out like playing cards. 주판봇 squeezes a 4-tile block into one tile, keeping the brightest. The sixth brain socket glows with a small compound-eye lens part.
```

### 7주 첫 CNN — LeNet-5 — `ch_w07.webp`
```text
[7주] 표지와 같은 그림체와 규칙으로, 16:9 한 장.
A long conveyor tunnel built from stacked glass panels that get smaller and deeper toward the right: one wide panel, then six thinner panels, then sixteen small panels, then a short row of lights. A pixelated handwritten shape enters on the left and comes out on the right as one lit lamp among ten lamps. 박사 reads an old 1990s-style computer manual (blank pages), smiling with nostalgia. 하루 counts parts with a tally counter. The seventh brain socket glows with a small eye-chip part; all seven upper sockets are now filled.
```

### 8주 중간 보스 — `ch_w08.webp`
```text
[8주] 표지와 같은 그림체와 규칙으로, 16:9 한 장.
An exam hall in the lab. Two 하루봇 2 monitors sit side by side at exam desks, one with a teal frame (시아's version) and one with a pink frame (모아's version), each with a half-filled pink brain. 시아 and 모아 stand behind their own monitor, nervous but excited. In front, three judge desks with X1, X2, X3 silhouettes, and 주판봇 as head judge with a gavel. 박사 sits on a raised referee chair. The fruit-fly researcher checks papers with a magnifying glass. The real 하루 watches from the doorway with mixed feelings. Dramatic boss-battle lighting, but still bright and friendly.
```

### 9주 경험을 빌려 본다 — `ch_w09.webp`
```text
[9주] 표지와 같은 그림체와 규칙으로, 16:9 한 장.
A museum-like hall of famous neural network models shown as tall towers of different heights: a medium tower, a very tall thin tower of small 3×3 blocks, a tower with branching side paths, and a very deep tower with glowing bridges that skip over every two floors. 하루 borrows a thick photo album from a shelf and hands it to a new camera on a tripod. The fruit-fly researcher shines a flashlight through a single thin glass sheet that compresses a thick stack of colored layers into one. 주판봇 measures the tallest tower with a tape measure, amazed. The eighth socket (first of the lower half) glows with a small photo-album part.
```

### 10주 요약해 기억하고 떠올린다 — `ch_w10.webp`
```text
[10주] 표지와 같은 그림체와 규칙으로, 16:9 한 장.
A bow-tie shaped machine: a big picture card goes into the wide left funnel, is squeezed into two tiny glowing beads in the narrow middle, and a slightly blurry copy of the card comes out of the wide right funnel. On the right side, a friendly forger character (주판봇 wearing a beret) paints copies of a simple flower picture, while the fruit-fly researcher, as the art judge, compares them with a real one through a loupe. 하루 stands between them holding up a blank consent form and looking serious. The ninth brain socket glows with a small projector part.
```

### 11주 시간 속에서 기억하고 잊는다 — `ch_w11.webp`
```text
[11주] 표지와 같은 그림체와 규칙으로, 16:9 한 장.
An airport-themed corner of the lab: a long wall chart of a zig-zag line rising over the years (no numbers), with seasonal bumps. A row of identical memo boxes is connected by a conveyor belt; each box passes a small notebook to the next one. Above the belt runs a golden tube that carries one notebook almost unchanged from far left to far right, with three small gates (open, half-open, closed). 하루 operates the gates with levers. 박사 holds an hourglass. The tenth brain socket glows with a small memo-pad part.
```

### 12주 듣고 이해한 뒤 말한다 — `ch_w12.webp`
```text
[12주] 표지와 같은 그림체와 규칙으로, 16:9 한 장.
A translator booth in the lab. On the left, a row of number-shaped wooden blocks (abstract shapes, not readable digits) slides into a listening machine; in the middle, a single glowing capsule; on the right, a speaking machine lets out speech-bubble balloons (empty). Thin yellow spotlight beams from the speaking machine point back to specific blocks on the left, one at a time. 하루 wears big headphones and takes notes. A circular track around the booth shows a small cart looping through five stations. The eleventh brain socket glows with a small headset part.
```

### 13주 필요한 곳에 주의를 기울인다 — `ch_w13.webp`
```text
[13주] 표지와 같은 그림체와 규칙으로, 16:9 한 장.
A stage with a row of word tiles (blank colored tiles). Several spotlights on the ceiling, operated by 하루, 시아 and 모아, each shine from one tile to several others with different brightness, drawing arcs of light between tiles. Each tile wears a small badge with a wave pattern showing its position (no numbers). 박사 conducts with a baton as if it were an orchestra. The fruit-fly researcher swaps two tiles and frowns because the waves on their badges no longer match. The twelfth brain socket glows with a small spotlight part.
```

### 14주 다음 말을 예상하며 대화한다 — `ch_w14.webp`
```text
[14주] 표지와 같은 그림체와 규칙으로, 16:9 한 장.
A customer-service counter in the lab. The 하루봇 2 monitor (now with 12 filled sockets) talks with X3's silhouette through a speech bubble (empty). Behind the counter a tall stack of identical blocks with one-way arrows going upward, and a small floating display of five bars of different heights next to the monitor. 하루 pulls the right order record from a filing cabinet and slides it to the monitor. 주판봇 proudly hands out gold star stickers to every answer, while 박사 lifts the corner of a rug to find a small pile of dust hidden under it. The thirteenth (last) brain socket starts to glow.
```

### 15주 최종 보스 — `ch_w15.webp`
```text
[15주] 표지와 같은 그림체와 규칙으로, 16:9 한 장.
Sunrise through the lab windows. The 하루봇 2 monitor with all 13 sockets of its pink brain glowing works at a desk alone, while the real 하루 stands in front of it and holds out a single sheet of paper with four checkbox squares (no writing), calm and smiling. 모아 raises a small trophy, 시아 congratulates her with a high five. 박사 nods with his arms crossed. The fruit-fly researcher draws a dashed baseline across a whiteboard chart (no numbers). 주판봇 takes a group photo with a camera on a tripod. X1, X2, X3 silhouettes applaud in the back. Warm, hopeful ending mood.
```

## 3. 받은 뒤 넣는 법

```bash
# 받은 그림(PNG)을 1600×900 WebP로 줄여 넣기
python3 - <<'EOF'
from PIL import Image
im = Image.open("받은그림.png").convert("RGB").resize((1600, 900), Image.LANCZOS)   # 단계 그림은 (1200, 800)
im.save("assets/img/ch_w01.webp", "WEBP", quality=60, method=6)   # 픽셀아트는 촘촘해 품질 45~60에서 용량을 맞춤
EOF
cd src && python3 build.py && python3 postbuild.py && python3 verify.py
```

- 용량을 넘으면 quality를 낮춥니다(표지는 45에서 219 KB였습니다).
- 얼굴이 어려 보이거나 실존 인물과 닮았으면 "성인 얼굴과 7두신 비율로 다시"라고 요청합니다.
- 그림 안에 글자가 생기면 "글자 없이 다시"라고 요청합니다.

## 4. 단계 그림 — `lv_wNN_sK.webp` (3:2, 1200×800, 180 KB 이하)

주마다 단계 하나에 한 장씩, 시험 주(8·15주)는 의뢰마다 한 장씩입니다(모두 97장). 받은 그림을 파일 이름대로 `assets/img/`에 넣으면 그 단계 제목 바로 아래에 들어갑니다.

- 표지를 받은 대화에서 이어서 보내면 그림체가 맞습니다. 한 주(6~8장)씩 끊어 보내고, 한 메시지에 한 장씩 요청합니다.
- 단계 그림은 **3:2 가로**입니다(표지·주차 그림은 16:9).

### 1주

**1단계 머핀일까, 푸들일까 — 규칙으로 써 보기** — `lv_w01_s1.webp`
```text
[1주 1단계] 표지와 같은 그림체와 규칙으로, 3:2 가로 한 장.
박사 shows two look-alike photo frames side by side, one of a blueberry muffin and one of a curly poodle face, both blank-labeled. 주판봇 writes an endless rule list on a long paper scroll that unrolls across the floor, while 하루 holds two question-mark cards and the fruit-fly researcher squints at the frames with a magnifying glass.
```

**2단계 동물은 규칙 대신 연결의 세기로 기억한다** — `lv_w01_s2.webp`
```text
[1주 2단계] 표지와 같은 그림체와 규칙으로, 3:2 가로 한 장.
A soft museum-style display: a glowing nerve cell model on the left and a small fruit fly with a tiny glowing mushroom-shaped memory organ in its head on the right. 박사 points to the brightening connections between them like a teacher. 하루 notes it on a clipboard. A wall timeline shows simple old and new device icons (no numbers).
```

**3단계 뉴런 하나 — 곱하고, 더하고, 문턱을 넘는가** — `lv_w01_s3.webp`
```text
[1주 3단계] 표지와 같은 그림체와 규칙으로, 3:2 가로 한 장.
박사 at a whiteboard-sized balance: two input pipes pour colored marbles (different sizes = weights) into a round mixing bowl; when the bowl fills past a red line, a small lamp lights up. 하루 adjusts one pipe's valve, the fruit-fly researcher watches the red line.
```

**4단계 활성함수 도감 — 같은 u, 다른 반응** — `lv_w01_s4.webp`
```text
[1주 4단계] 표지와 같은 그림체와 규칙으로, 3:2 가로 한 장.
A gallery wall of seven glowing curve-shaped neon signs (step, S-curve, smooth S, bent line, gentle bent line, smooth bent curve) with no text. 하루 walks past them with a small glowing ball that changes brightness under each sign. 주판봇 poses proudly under the bent-line sign.
```

**5단계 단층 퍼셉트론 — 틀리면, 틀린 만큼 고친다** — `lv_w01_s5.webp`
```text
[1주 5단계] 표지와 같은 그림체와 규칙으로, 3:2 가로 한 장.
The fish sorting conveyor: a long straight bar of yellow light divides big fish from small fish on a board. Each time a fish lands on the wrong side, 하루 nudges the light bar a little with a long stick while the fruit-fly researcher rings a small bell. A counter of tally marks (no digits) grows on the wall.
```

**6단계 일반화 오류 — 학습용 100%, 그다음은?** — `lv_w01_s6.webp`
```text
[1주 6단계] 표지와 같은 그림체와 규칙으로, 3:2 가로 한 장.
Two exam tables: on the left, 주판봇 scores a perfect gold star on a practice sheet it has seen before; on the right, a new stack of unfamiliar fish arrives in a crate and 주판봇 looks unsure. 박사 holds a sealed envelope labeled only with a lock icon. the fruit-fly researcher grins knowingly.
```

### 2주

**1단계 직선 하나로는 안 된다 — XOR** — `lv_w02_s1.webp`
```text
[2주 1단계] 표지와 같은 그림체와 규칙으로, 3:2 가로 한 장.
Four floor tiles at the corners of a square, two diagonal tiles glowing. 주판봇 tries one straight pole at many angles and keeps failing, sweating. the fruit-fly researcher sits on a crate with arms crossed. 하루 draws the failed attempts as faint lines.
```

**2단계 직선 두 개를 겹친다 — 은닉층** — `lv_w02_s2.webp`
```text
[2주 2단계] 표지와 같은 그림체와 규칙으로, 3:2 가로 한 장.
the fruit-fly researcher lays two parallel poles to make a glowing band through the middle tiles; above, two small neuron lamps (hidden layer) connect to one output lamp. 하루 gives a thumbs up, 주판봇 stares open-mouthed.
```

**3단계 다층 퍼셉트론의 학습 — 매끈한 계단과 손실** — `lv_w02_s3.webp`
```text
[2주 3단계] 표지와 같은 그림체와 규칙으로, 3:2 가로 한 장.
A staircase-shaped sculpture is being smoothed into a gentle S-shaped slope by 하루 with a sanding block; a marble rolls down the smooth slope. 박사 points to a downhill arrow sign without letters.
```

**4단계 역전파 — 틀린 책임을 거꾸로 나눈다** — `lv_w02_s4.webp`
```text
[2주 4단계] 표지와 같은 그림체와 규칙으로, 3:2 가로 한 장.
A relay race running backwards: red baton-shaped sparks travel from the output lamp back through a layered network of lamps, and each runner (하루, the fruit-fly researcher, 주판봇) passes a smaller and smaller red spark to the next. 박사 holds a stopwatch.
```

**5단계 모멘텀 — 관성을 더해 빨리 내려간다** — `lv_w02_s5.webp`
```text
[2주 5단계] 표지와 같은 그림체와 규칙으로, 3:2 가로 한 장.
A skate park bowl: one skateboarder without momentum stops at each bump, another with a heavy backpack flywheel glides smoothly to the bottom. 하루 watches the glider, 주판봇 cheers loudly.
```

**6단계 여러 종을 한 번에 — 소프트맥스와 교차 엔트로피** — `lv_w02_s6.webp`
```text
[2주 6단계] 표지와 같은 그림체와 규칙으로, 3:2 가로 한 장.
Seven fish-shaped trophies on a podium in different heights (probabilities), the tallest glowing. 박사 pours water from one jug into seven glasses so the total stays the same. the fruit-fly researcher checks the glass of the correct fish.
```

**7단계 실습 — 물고기 7종 분류기와 추론** — `lv_w02_s7.webp`
```text
[2주 7단계] 표지와 같은 그림체와 규칙으로, 3:2 가로 한 장.
The real fish market sorting line with seven bins. A small screen above each bin shows a confidence bar; a few uncertain fish are sent to a human worker (X1 silhouette) on the side. 하루 adjusts a dial for the confidence threshold.
```

### 3주

**1단계 도구가 필요한 이유 — 프레임워크가 대신하는 것** — `lv_w03_s1.webp`
```text
[3주 1단계] 표지와 같은 그림체와 규칙으로, 3:2 가로 한 장.
A workbench with three toolboxes in different colors (different frameworks, no logos). 하루 lifts a power drill replacing a hand screwdriver; 박사 explains with an open toolbox. 주판봇 tries to carry all three toolboxes at once.
```

**2단계 텐서 — 숫자를 담는 상자의 차수와 모양** — `lv_w03_s2.webp`
```text
[3주 2단계] 표지와 같은 그림체와 규칙으로, 3:2 가로 한 장.
Glass blocks of increasing dimension: one cube, a row, a flat tray, a deep block. 하루 checks the shape of each with a measuring tape; the fruit-fly researcher tries to push a five-cube row into a six-slot rack and it does not fit.
```

**3단계 실행 모드 — 즉시 실행과 그래프** — `lv_w03_s3.webp`
```text
[3주 3단계] 표지와 같은 그림체와 규칙으로, 3:2 가로 한 장.
Two kitchens: on the left 하루 cooks one dish step by step tasting each time (eager), on the right 주판봇 runs a fast automated assembly line of pots following a printed recipe diagram (graph). 박사 compares timing with two stopwatches.
```

**4단계 자동 미분 — 계산을 녹화해 거꾸로 재생한다** — `lv_w03_s4.webp`
```text
[3주 4단계] 표지와 같은 그림체와 규칙으로, 3:2 가로 한 장.
A retro tape recorder: green tape winds forward while values are recorded, then rewinds in orange; 박사 presses the rewind button, 하루 catches small orange arrows (gradients) popping out.
```

**5단계 자동 미분으로 회귀 — 물고기 길이로 무게 맞히기** — `lv_w03_s5.webp`
```text
[3주 5단계] 표지와 같은 그림체와 규칙으로, 3:2 가로 한 장.
A fish on a scale and a ruler; a curved chalk line on a board follows the dots of many fish (length vs weight). 하루 bends a flexible ruler to match the curve, while a stiff straight ruler held by 주판봇 misses the small fish.
```

**6단계 Keras — 2주의 분류기를 몇 줄로** — `lv_w03_s6.webp`
```text
[3주 6단계] 표지와 같은 그림체와 규칙으로, 3:2 가로 한 장.
하루 snaps together three Lego-like layer blocks into a small tower and presses a single big start button; the tower lights up. 주판봇 looks disappointed that it was that easy.
```

**7단계 저장하고 내보내기 — 브라우저 선별기** — `lv_w03_s7.webp`
```text
[3주 7단계] 표지와 같은 그림체와 규칙으로, 3:2 가로 한 장.
A tiny glowing file capsule is handed from the lab to the factory: 하루 gives it to X1's silhouette, and on a laptop browser in the factory a simple sorter interface (blocks only) runs. the fruit-fly researcher carries a small box of two numbers (mean, spread) shown as two dials.
```

### 4주

**1단계 기울기 반대로 한 걸음 — 경사하강법과 학습률** — `lv_w04_s1.webp`
```text
[4주 1단계] 표지와 같은 그림체와 규칙으로, 3:2 가로 한 장.
A hiker (하루) on a foggy hill takes steps downhill following the steepness of the ground under her feet; footprints show step sizes. 주판봇 jumps huge leaps and overshoots the valley.
```

**2단계 손실 면의 모양 — 표준화가 길을 곧게 편다** — `lv_w04_s2.webp`
```text
[4주 2단계] 표지와 같은 그림체와 규칙으로, 3:2 가로 한 장.
the fruit-fly researcher uses a giant rolling pin to reshape a long narrow valley model into a round bowl; a marble that zigzagged in the narrow valley now rolls straight to the center. 박사 applauds.
```

**3단계 한 번에 몇 마리를 보고 고칠까 — 배치·확률적·미니배치** — `lv_w04_s3.webp`
```text
[4주 3단계] 표지와 같은 그림체와 규칙으로, 3:2 가로 한 장.
A fish-tasting table: 하루 tastes one fish at a time and adjusts quickly, 주판봇 waits to taste the whole basket before deciding, the fruit-fly researcher tastes small handfuls. Three small trails on the floor show their paths.
```

**4단계 처음엔 성큼, 나중엔 살살 — 동적 학습률** — `lv_w04_s4.webp`
```text
[4주 4단계] 표지와 같은 그림체와 규칙으로, 3:2 가로 한 장.
A downhill ski course: at the top big strides, near the bottom tiny careful steps. 하루 turns down a big dial as she descends. Flags along the course get closer together.
```

**5단계 층이 깊으면 기울기가 사라진다 — 불안정한 경사** — `lv_w04_s5.webp`
```text
[4주 5단계] 표지와 같은 그림체와 규칙으로, 3:2 가로 한 장.
A long chain of people passing a whisper: the message gets fainter and fainter until the last person (주판봇) hears almost nothing. the fruit-fly researcher measures the sound with a small meter that drops to near zero.
```

**6단계 출발점을 알맞게 — Glorot · He 초기화** — `lv_w04_s6.webp`
```text
[4주 6단계] 표지와 같은 그림체와 규칙으로, 3:2 가로 한 장.
Starting blocks on a running track with different spring stiffness; 박사 adjusts each block carefully so runners start balanced. 하루 compares two kinds of blocks labeled only with colors.
```

**7단계 먼저 요약을 배워 두고 출발 — 층별 사전 학습** — `lv_w04_s7.webp`
```text
[4주 7단계] 표지와 같은 그림체와 규칙으로, 3:2 가로 한 장.
하루 first reads a stack of picture books with no answer keys, summarizing each into a small card, then takes a short quiz with the cards in hand. 박사 nods approvingly.
```

### 5주

**1단계 더 똑똑하게 내려가기 — 최적화기 여섯** — `lv_w05_s1.webp`
```text
[5주 1단계] 표지와 같은 그림체와 규칙으로, 3:2 가로 한 장.
Six toy cars with different engines race down a valley model on different paths: one swings wide with a flywheel, one adjusts its tires per direction. 하루 films them, 주판봇 bets on the fastest-looking one.
```

**2단계 새 데이터 — 손글씨 숫자 1,797장** — `lv_w05_s2.webp`
```text
[5주 2단계] 표지와 같은 그림체와 규칙으로, 3:2 가로 한 장.
A wall of many small handwritten-style picture cards (shapes only, not readable digits) being sorted into three bins: practice, check, final exam. the fruit-fly researcher locks the final-exam bin with a padlock.
```

**3단계 학습 이력 그리기 — 외우기 시작하는 순간** — `lv_w05_s3.webp`
```text
[5주 3단계] 표지와 같은 그림체와 규칙으로, 3:2 가로 한 장.
Two lines on a giant wall chart: one keeps going down, the other goes down then bends upward. 박사 points at the bend with a pointer; 주판봇 is still celebrating the line that goes down.
```

**4단계 큰 가중치에 벌점 — L2 · L1 규제** — `lv_w05_s4.webp`
```text
[5주 4단계] 표지와 같은 그림체와 규칙으로, 3:2 가로 한 장.
A weight-lifting gym where giant dumbbells get a small fine tag (penalty) attached; 하루 swaps them for lighter balanced weights. the fruit-fly researcher sweeps tiny unused weights away to zero.
```

**5단계 뉴런을 무작위로 끈다 — 드롭아웃** — `lv_w05_s5.webp`
```text
[5주 5단계] 표지와 같은 그림체와 규칙으로, 3:2 가로 한 장.
A neuron sculpture where half of the lamps are covered with little caps chosen by a spinning lottery wheel each round. 하루 spins the wheel; the remaining lamps glow brighter.
```

**6단계 나빠지면 멈춘다 — 조기 종료** — `lv_w05_s6.webp`
```text
[5주 6단계] 표지와 같은 그림체와 규칙으로, 3:2 가로 한 장.
A runner (주판봇) on a treadmill watching a check monitor; when the curve on the monitor stops improving, 박사 raises a blank stop paddle and 하루 saves a snapshot photo of the best moment.
```

**7단계 층마다 크기를 다시 맞춘다 — 배치 정규화** — `lv_w05_s7.webp`
```text
[5주 7단계] 표지와 같은 그림체와 규칙으로, 3:2 가로 한 장.
Several measuring cups of different sizes pour into identical standard cups at each floor of a small building; 하루 labels each floor with a color, everything lines up level. the fruit-fly researcher checks with a spirit level.
```

**8단계 시험 — 처음 보는 997장에 한 번만** — `lv_w05_s8.webp`
```text
[5주 8단계] 표지와 같은 그림체와 규칙으로, 3:2 가로 한 장.
An exam hall where a sealed box of brand-new picture cards is opened only once. 하루 grades with a big grid chart where most marks fall on the diagonal. 박사 watches solemnly.
```

### 6주

**1단계 한 픽셀만 옮겨도 — 펴서 넣는 신경망의 약점** — `lv_w06_s1.webp`
```text
[6주 1단계] 표지와 같은 그림체와 규칙으로, 3:2 가로 한 장.
A picture on a lightboard is shifted one tile to the right, and 주판봇's rigid sorter machine panics because every input wire is now in the wrong place. the fruit-fly researcher giggles.
```

**2단계 작은 창을 밀며 곱해 더한다 — 합성곱** — `lv_w06_s2.webp`
```text
[6주 2단계] 표지와 같은 그림체와 규칙으로, 3:2 가로 한 장.
the fruit-fly researcher slides a small 3×3 magnifying window across a big pixel picture; each stop lights one tile on a smaller board. 하루 records the glowing tiles.
```

**3단계 보폭과 패딩 — 출력 크기를 정한다** — `lv_w06_s3.webp`
```text
[6주 3단계] 표지와 같은 그림체와 규칙으로, 3:2 가로 한 장.
Picture frames with a padded border of blank tiles; 하루 steps the window two tiles at a time like hopscotch. 박사 measures the resulting smaller board with a ruler.
```

**4단계 필터 여러 장과 채널 — 매개변수 수** — `lv_w06_s4.webp`
```text
[6주 4단계] 표지와 같은 그림체와 규칙으로, 3:2 가로 한 장.
A deck of transparent colored filter glasses fanned out; each glass casts a different pattern onto its own board. 주판봇 holds up many boards at once, 하루 counts the few filter glasses needed.
```

**5단계 풀링 — 작은 이동에 덜 흔들리게 요약한다** — `lv_w06_s5.webp`
```text
[6주 5단계] 표지와 같은 그림체와 규칙으로, 3:2 가로 한 장.
A 4-tile block of different-brightness lamps squeezed by 주판봇's press into one tile keeping the brightest light; next to it a gentle averaging press used by 박사.
```

**6단계 합쳐서 작은 CNN — 같은 손글씨, 옮긴 손글씨** — `lv_w06_s6.webp`
```text
[6주 6단계] 표지와 같은 그림체와 규칙으로, 3:2 가로 한 장.
A compact assembly line: scanning windows, then a squeezing press, repeated twice, then a final selector with ten lamps. 하루 feeds pictures in, and even shifted pictures come out right.
```

**7단계 옮긴 사진도 보여 주며 학습 — 데이터 증강** — `lv_w06_s7.webp`
```text
[6주 7단계] 표지와 같은 그림체와 규칙으로, 3:2 가로 한 장.
하루 feeds the same picture card into the machine several times, slightly moved and tilted each time; a pile of shifted copies grows. the fruit-fly researcher approves.
```

**8단계 CNN이 스스로 배운 필터** — `lv_w06_s8.webp`
```text
[6주 8단계] 표지와 같은 그림체와 규칙으로, 3:2 가로 한 장.
A gallery of small learned filter patterns (stripes, edges, dots) framed on a wall. 박사 and 하루 admire them like abstract art; 주판봇 tries to hang one upside down.
```

### 7주

**1단계 입력 크기 맞추기 — 8×8을 32×32로** — `lv_w07_s1.webp`
```text
[7주 1단계] 표지와 같은 그림체와 규칙으로, 3:2 가로 한 장.
하루 gently enlarges a tiny 8×8 mosaic tile picture into a bigger 32×32 mosaic using a magic loupe; the image becomes smoother. the fruit-fly researcher compares the two.
```

**2단계 LeNet-5 쌓기 — 층마다 모양과 매개변수** — `lv_w07_s2.webp`
```text
[7주 2단계] 표지와 같은 그림체와 규칙으로, 3:2 가로 한 장.
A tall glass tower built floor by floor: one wide floor, six thin floors, sixteen small floors, then three narrowing floors of lamps. 박사 holds blueprints with only diagrams; 주판봇 counts bricks on the biggest floor.
```

**3단계 학습 — 1998년식 대 요즘식** — `lv_w07_s3.webp`
```text
[7주 3단계] 표지와 같은 그림체와 규칙으로, 3:2 가로 한 장.
A retro 1990s computer and a modern laptop face off running the same task; both screens show similar progress bars. 박사 smiles with nostalgia, 주판봇 expected the modern one to win by far.
```

**4단계 정직한 비교 — MLP · 작은 CNN · LeNet-5** — `lv_w07_s4.webp`
```text
[7주 4단계] 표지와 같은 그림체와 규칙으로, 3:2 가로 한 장.
Three contestants on a quiz stage: a small simple robot, a medium robot and a tall tower robot; their scoreboards are nearly the same height. 하루 reads the results calmly.
```

**5단계 학습용을 늘리면 — 누가 더 자라나** — `lv_w07_s5.webp`
```text
[7주 5단계] 표지와 같은 그림체와 규칙으로, 3:2 가로 한 장.
Two plants watered with a small bucket and a big bucket: the tall complex plant grows much more with more water than the small plant. the fruit-fly researcher measures their growth with a ruler.
```

**6단계 층을 따라가 보기 — 특징 지도** — `lv_w07_s6.webp`
```text
[7주 6단계] 표지와 같은 그림체와 규칙으로, 3:2 가로 한 장.
하루 looks through a series of glass panels in a tunnel; the picture becomes edges, then shapes, then glowing dots. 박사 holds a flashlight behind them.
```

**7단계 어디서 틀리나 — 혼동과 확신 문턱** — `lv_w07_s7.webp`
```text
[7주 7단계] 표지와 같은 그림체와 규칙으로, 3:2 가로 한 장.
A sorting counter with a confidence gauge: confident items go straight into the bin automatically, uncertain ones are handed to X2's silhouette for a human check. 하루 sets the gauge needle high.
```

### 8주 — 시험 의뢰

**의뢰 A — X1의 물고기 7종 선별기** — `lv_w08_ta.webp`
```text
[8주 의뢰 A] 표지와 같은 그림체와 규칙으로, 3:2 가로 한 장.
A sorting line where two monitors (teal frame and pink frame) receive fish data; one forgot to rescale the measurements and its predictions scatter wildly. X1's silhouette brings the request.
```

**의뢰 B — X2의 수표 숫자 판독기** — `lv_w08_tb.webp`
```text
[8주 의뢰 B] 표지와 같은 그림체와 규칙으로, 3:2 가로 한 장.
A bank counter where cheque-shaped papers (blank) are read by two monitors; one keeps training too long and its gauge drifts upward. X2's silhouette waits.
```

**의뢰 C — X3의 고객 사진 숫자 인식** — `lv_w08_tc.webp`
```text
[8주 의뢰 C] 표지와 같은 그림체와 규칙으로, 3:2 가로 한 장.
Customers' photos taken slightly off-center are read by two monitors; the one that practiced with shifted pictures reads them correctly. X3's silhouette holds a phone.
```

### 9주

**1단계 계보 읽기 — 네 모델의 크기와 생각** — `lv_w09_s1.webp`
```text
[9주 1단계] 표지와 같은 그림체와 규칙으로, 3:2 가로 한 장.
A museum hall with four model towers of very different heights and shapes; 주판봇 measures the tallest one, the fruit-fly researcher admires the slim, efficient one.
```

**2단계 VGG의 생각 — 3×3을 겹치면 넓게 본다** — `lv_w09_s2.webp`
```text
[9주 2단계] 표지와 같은 그림체와 규칙으로, 3:2 가로 한 장.
Two stacked small 3×3 windows cover the same area as one big 5×5 window; 하루 demonstrates with transparent overlays, 박사 nods.
```

**3단계 GoogLeNet의 1×1 — 채널을 줄여 계산을 아낀다** — `lv_w09_s3.webp`
```text
[9주 3단계] 표지와 같은 그림체와 규칙으로, 3:2 가로 한 장.
A thick stack of colored glass layers is squeezed into one thin glass by a single narrow press, and a heavy calculator drawing on the wall gets much lighter. the fruit-fly researcher pushes the press, 하루 weighs the result.
```

**4단계 ResNet의 지름길 — 50층을 쌓아도 배운다** — `lv_w09_s4.webp`
```text
[9주 4단계] 표지와 같은 그림체와 규칙으로, 3:2 가로 한 장.
A very tall building where glowing bridges skip every two floors; a messenger runs down using the bridges and reaches the ground fast. 주판봇 gasps, 박사 points proudly.
```

**5단계 남의 경험 만들기 — 옛 카메라로 배운 눈, 새 카메라** — `lv_w09_s5.webp`
```text
[9주 5단계] 표지와 같은 그림체와 규칙으로, 3:2 가로 한 장.
An old camera and a new camera photograph the same object; the new photo has different colors and lighting. 하루 looks worried holding both photos.
```

**6단계 전이학습 — 정답 20장으로 새 카메라 맞추기** — `lv_w09_s6.webp`
```text
[9주 6단계] 표지와 같은 그림체와 규칙으로, 3:2 가로 한 장.
하루 hands a thick photo album (old experience) to the new camera, and with just a few new photos it learns quickly. the fruit-fly researcher counts only a few photos on the table.
```

**7단계 빌린 눈이 방해될 때 — 부정적 전이** — `lv_w09_s7.webp`
```text
[9주 7단계] 표지와 같은 그림체와 규칙으로, 3:2 가로 한 장.
The photo album is given to a completely different task (sorting tools instead of pictures) and the robot gets confused; a robot that learned from scratch does better. 박사 raises an eyebrow.
```

### 10주

**1단계 오토인코더 — 64개를 2개로 요약했다가 되살리기** — `lv_w10_s1.webp`
```text
[10주 1단계] 표지와 같은 그림체와 규칙으로, 3:2 가로 한 장.
A bow-tie shaped machine squeezes a big picture card into two glowing beads and expands it back into a slightly blurry copy. 하루 compares original and copy.
```

**2단계 요약을 몇 개로 할까 — 잠재 공간 크기** — `lv_w10_s2.webp`
```text
[10주 2단계] 표지와 같은 그림체와 규칙으로, 3:2 가로 한 장.
Four bow-tie machines with middle beads of 2, 4, 8 and 16 sizes shown as bead counts; the copies get sharper from left to right. 주판봇 wants the biggest, the fruit-fly researcher asks about cost.
```

**3단계 불량 찾기 — 되살리지 못하면 이상하다** — `lv_w10_s3.webp`
```text
[10주 3단계] 표지와 같은 그림체와 규칙으로, 3:2 가로 한 장.
A factory line where normal items pass the bow-tie machine with clean copies, but a scribbled defective item comes out badly copied and a red lamp lights. X2's silhouette inspects it.
```

**4단계 떠올리기 — 요약 공간에서 그리기** — `lv_w10_s4.webp`
```text
[10주 4단계] 표지와 같은 그림체와 규칙으로, 3:2 가로 한 장.
하루 turns two knobs in the middle of the machine and new imaginary pictures appear on the right side, shifting smoothly from one style to another.
```

**5단계 GAN — 위조범과 감별사의 경쟁** — `lv_w10_s5.webp`
```text
[10주 5단계] 표지와 같은 그림체와 규칙으로, 3:2 가로 한 장.
An art studio: 주판봇 in a beret paints forgeries of a flower picture, the fruit-fly researcher as a judge compares them with the real one through a loupe; round by round, the forgeries get better.
```

**6단계 가짜를 판정하기 — 그리고 동의를 묻기** — `lv_w10_s6.webp`
```text
[10주 6단계] 표지와 같은 그림체와 규칙으로, 3:2 가로 한 장.
하루 stands between a portrait of herself and a forged copy, holding up a blank consent form, serious but calm. 박사 listens carefully.
```

### 11주

**1단계 순환 한 걸음 — 어제 기억과 오늘 입력을 섞는다** — `lv_w11_s1.webp`
```text
[11주 1단계] 표지와 같은 그림체와 규칙으로, 3:2 가로 한 장.
A row of identical memo boxes on a conveyor; each box receives today's note and yesterday's notebook, writes, and passes the notebook on. 하루 watches the flow.
```

**2단계 항공 승객 — 기준선부터** — `lv_w11_s2.webp`
```text
[11주 2단계] 표지와 같은 그림체와 규칙으로, 3:2 가로 한 장.
An airport departure board-like wall with a rising zig-zag line of passengers (no numbers). 박사 draws a simple last-year line next to it with chalk.
```

**3단계 창 회귀 — 지난 12달로 다음 달** — `lv_w11_s3.webp`
```text
[11주 3단계] 표지와 같은 그림체와 규칙으로, 3:2 가로 한 장.
하루 looks through a window frame showing only the last twelve months on the chart and predicts the next point with a ruler.
```

**4단계 순환 신경망을 그대로 — 처음 보는 높이에서 무너진다** — `lv_w11_s4.webp`
```text
[11주 4단계] 표지와 같은 그림체와 규칙으로, 3:2 가로 한 장.
A memo machine that has never seen such high values tries to draw beyond its paper and falls flat; 주판봇 is shocked, the fruit-fly researcher shrugs.
```

**5단계 추세·계절을 빼고 — 작년 대비 변화를 맞히기** — `lv_w11_s5.webp`
```text
[11주 5단계] 표지와 같은 그림체와 규칙으로, 3:2 가로 한 장.
하루 subtracts last year's same-month bars from this year's bars, leaving only small change blocks that are easy to stack. 박사 approves.
```

**6단계 시간 역전파 — 기울기는 며칠 전까지 닿나** — `lv_w11_s6.webp`
```text
[11주 6단계] 표지와 같은 그림체와 규칙으로, 3:2 가로 한 장.
A long line of messengers passing a message back in time; the red glowing message fades as it goes further back. the fruit-fly researcher listens with an ear trumpet at the far end.
```

**7단계 덧셈 과제 — 멀리 떨어진 두 날을 기억해 더하기** — `lv_w11_s7.webp`
```text
[11주 7단계] 표지와 같은 그림체와 규칙으로, 3:2 가로 한 장.
A golden pipe carries a notebook almost unchanged across many boxes, with three gates operated by 하루; two distant numbers glow at the beginning and end of the belt.
```

### 12주

**1단계 파이토치 첫걸음 — 3주와 같은 미분을 다른 도구로** — `lv_w12_s1.webp`
```text
[12주 1단계] 표지와 같은 그림체와 규칙으로, 3:2 가로 한 장.
하루 switches from one toolbox to another (different framework) and finds the same tools inside; the same tape recorder for gradients. 박사 smiles.
```

**2단계 nn.Module과 학습 반복문 — 3주의 7종 분류기를 직접 돌리기** — `lv_w12_s2.webp`
```text
[12주 2단계] 표지와 같은 그림체와 규칙으로, 3:2 가로 한 장.
A round cart track with five stations; a small cart loops through them again and again: compute, measure, clear, rewind, adjust. 하루 drives the cart.
```

**3단계 글자를 숫자로 — 사전과 패딩** — `lv_w12_s3.webp`
```text
[12주 3단계] 표지와 같은 그림체와 규칙으로, 3:2 가로 한 장.
A row of letter-tiles being turned into number-tiles by a counting machine, then padded with blank tiles to equal length. the fruit-fly researcher checks the lengths.
```

**4단계 임베딩 + GRU — 문의 분류와 글자 주머니 기준선** — `lv_w12_s4.webp`
```text
[12주 4단계] 표지와 같은 그림체와 규칙으로, 3:2 가로 한 장.
A help desk sorting customer message envelopes into three bins (delivery, refund, quality) shown with icons only. 하루 reads, X3's silhouette waits.
```

**5단계 다른 길이로 말하기 — 숫자를 한국어로 읽기** — `lv_w12_s5.webp`
```text
[12주 5단계] 표지와 같은 그림체와 규칙으로, 3:2 가로 한 장.
Number-shaped wooden blocks enter a booth and come out as speech bubbles of different length (empty). 박사 explains the idea with two arrows.
```

**6단계 인코더-디코더 — 듣고 한 줄 요약에 담아 말하기** — `lv_w12_s6.webp`
```text
[12주 6단계] 표지와 같은 그림체와 규칙으로, 3:2 가로 한 장.
A listener machine stuffs a whole long message into a single small capsule and a speaker machine tries to talk from it; the capsule is overflowing. 주판봇 squeezes harder.
```

**7단계 어텐션 — 말할 때마다 입력의 어디를 볼지 고른다** — `lv_w12_s7.webp`
```text
[12주 7단계] 표지와 같은 그림체와 규칙으로, 3:2 가로 한 장.
Spotlight beams from the speaker machine point back to specific blocks as it talks, one by one. 하루 operates the spotlight with headphones on.
```

### 13주

**1단계 셀프 어텐션 손계산 — 단어들이 서로를 본다** — `lv_w13_s1.webp`
```text
[13주 1단계] 표지와 같은 그림체와 규칙으로, 3:2 가로 한 장.
Three word tiles on a stage each hold three cards (question, key, value) shown as colored shapes; arcs of light connect matching questions and keys. 박사 conducts.
```

**2단계 순서를 모른다 — 위치 표시** — `lv_w13_s2.webp`
```text
[13주 2단계] 표지와 같은 그림체와 규칙으로, 3:2 가로 한 장.
Word tiles wearing badges with wave patterns showing their positions; the fruit-fly researcher swaps two tiles and the waves no longer match. 하루 laughs.
```

**3단계 멀티헤드 — 여러 개의 주의를 나란히** — `lv_w13_s3.webp`
```text
[13주 3단계] 표지와 같은 그림체와 규칙으로, 3:2 가로 한 장.
Several spotlights operated by 하루, 시아 and 모아 each shine different arcs between the same tiles. 주판봇 tries to operate all of them.
```

**4단계 인코더 층 조립 — 주의 · 지름길 · 정규화 · 앞먹임** — `lv_w13_s4.webp`
```text
[13주 4단계] 표지와 같은 그림체와 규칙으로, 3:2 가로 한 장.
A layered cake being assembled: attention layer, add-and-normalize glaze, feed-forward layer, glaze again; a skip ribbon runs around each layer. 하루 decorates it.
```

**5단계 12주와 같은 숫자 읽기 문제** — `lv_w13_s5.webp`
```text
[13주 5단계] 표지와 같은 그림체와 규칙으로, 3:2 가로 한 장.
The same exam table as week 12 with the same number blocks; a new tall transformer robot and the old booth machine sit side by side for a fair comparison. 박사 referees.
```

**6단계 작은 트랜스포머 — 한꺼번에 읽고 말하기** — `lv_w13_s6.webp`
```text
[13주 6단계] 표지와 같은 그림체와 규칙으로, 3:2 가로 한 장.
A speaking machine that reads everything at once with many spotlights, while a curtain hides the future words to its right. the fruit-fly researcher holds the curtain.
```

**7단계 위치 표시를 빼면 — 305와 503을 구별할까** — `lv_w13_s7.webp`
```text
[13주 7단계] 표지와 같은 그림체와 규칙으로, 3:2 가로 한 장.
Two number-block sequences that contain the same blocks in different order; a robot without position badges thinks they are the same and is confused. 하루 hands it badges.
```

### 14주

**1단계 글 자체가 정답이다 — 상담 기록 말뭉치** — `lv_w14_s1.webp`
```text
[14주 1단계] 표지와 같은 그림체와 규칙으로, 3:2 가로 한 장.
A huge library of customer-chat scrolls; 하루 covers the next word on a scroll with her finger and guesses it. 박사 reads along.
```

**2단계 기준선 — 앞 글자 하나로 세기** — `lv_w14_s2.webp`
```text
[14주 2단계] 표지와 같은 그림체와 규칙으로, 3:2 가로 한 장.
A simple counting machine that only looks at the last letter and picks the most frequent next one from a tally board. 주판봇 feeds it, the fruit-fly researcher smirks.
```

**3단계 작은 GPT — 디코더만 쌓아 사전학습** — `lv_w14_s3.webp`
```text
[14주 3단계] 표지와 같은 그림체와 규칙으로, 3:2 가로 한 장.
A tall tower of stacked identical decoder blocks with one-way arrows going up; 하루 pours a stream of text into the bottom. 박사 watches the top light up.
```

**4단계 말하기 — 한 글자씩 뽑기와 온도** — `lv_w14_s4.webp`
```text
[14주 4단계] 표지와 같은 그림체와 규칙으로, 3:2 가로 한 장.
A temperature dial on the talking monitor: low setting gives a calm, neat speech bubble; high setting gives a wild, scrambled speech bubble (empty shapes). 하루 turns the dial low.
```

**5단계 키우면 나아질까 — 크기와 손실** — `lv_w14_s5.webp`
```text
[14주 5단계] 표지와 같은 그림체와 규칙으로, 3:2 가로 한 장.
Five towers of different sizes with a measuring stick showing the error going down and flattening; 주판봇 wants to build a giant tower, the fruit-fly researcher points at a small library pile.
```

**6단계 문맥 안에서 배우기 — 그리고 지어내기** — `lv_w14_s6.webp`
```text
[14주 6단계] 표지와 같은 그림체와 규칙으로, 3:2 가로 한 장.
The talking monitor answers a question about a missing record with a confident face but an empty filing drawer behind it; 하루 pulls the right record from another cabinet.
```

**7단계 사람의 선택으로 다듬기 — 그리고 그 빈틈** — `lv_w14_s7.webp`
```text
[14주 7단계] 표지와 같은 그림체와 규칙으로, 3:2 가로 한 장.
주판봇 hands out gold star stickers for every answer, including a messy one; 박사 lifts a rug and finds dust hidden underneath. X3's silhouette looks puzzled.
```

### 15주 — 시험 의뢰

**의뢰 A — X1의 다음 2년 입고량 예측** — `lv_w15_ta.webp`
```text
[15주 의뢰 A] 표지와 같은 그림체와 규칙으로, 3:2 가로 한 장.
A warehouse with stacks of boxes growing over time; two monitors forecast the next two years. One secretly peeks at future calendar pages mixed into its practice. X1's silhouette checks a calendar.
```

**의뢰 B — X2의 불량 사진 탐지기** — `lv_w15_tb.webp`
```text
[15주 의뢰 B] 표지와 같은 그림체와 규칙으로, 3:2 가로 한 장.
A defect inspection line; one monitor sets its alarm line after peeking at the answer sheet, the other sets it in advance from normal items only. X2's silhouette inspects a scratched part.
```

**의뢰 C — X3의 배송일 안내 챗봇** — `lv_w15_tc.webp`
```text
[15주 의뢰 C] 표지와 같은 그림체와 규칙으로, 3:2 가로 한 장.
A delivery-date chatbot counter; one monitor answers from memory with a confident face, the other opens the order cabinet first and shows a blank speech bubble with a small hourglass icon when a record is missing. X3's silhouette waits.
```
