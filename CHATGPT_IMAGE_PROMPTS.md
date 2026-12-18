# ChatGPT 그림 요청문 — 하루봇 2 · 두뇌 편 (연구소 식구 버전)

ChatGPT 채팅 창에 그대로 붙여 넣어 쓰는 요청문입니다(API가 아니라 대화로 요청). 표지 1장, 주차 그림 15장으로 모두 16장입니다.

## 쓰는 순서

1. **새 대화를 하나 열고 「0. 첫 메시지」를 먼저 보냅니다.** 캐릭터 참고 그림을 함께 올리면 그림체가 맞습니다. 저장소 `assets/avatar/`의 표정 그림 중 `dr_smile.webp`(박사), `haru_smile.webp`(하루), `fly_smile.webp`(초파리 연구원), `aba_smile.webp`(주판봇), `sia_smile.webp`·`moa_smile.webp`(시아·모아)를 올립니다.
2. 같은 대화에서 **표지부터** 요청합니다. 표지 그림체가 마음에 들면, 이후 요청마다 "표지와 같은 그림체로"라는 말이 이미 들어 있으니 차례대로 보내면 됩니다.
3. 한 번에 한 장씩 요청합니다. 마음에 들지 않으면 "같은 구도로 ○○만 고쳐 줘"처럼 고칠 점만 말합니다.
4. 받은 그림은 아래 파일 이름으로 `assets/img/`에 넣습니다. 다음 빌드부터 표지는 처음 화면 맨 위에, 주차 그림은 그 주 머리(히어로) 오른쪽에 자동으로 들어갑니다.
   - 표지 `cover.webp` 1600×900, 220 KB 이하 · 주차 그림 `ch_w01.webp` ~ `ch_w15.webp` 1600×900, 220 KB 이하(LANCZOS로 줄여 WebP 저장)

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
- 시아·모아(인턴): two adult women in their twenties, same lab intern outfits as the reference images; 시아 has teal accents, 모아 has pink accents.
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
im = Image.open("받은그림.png").convert("RGB").resize((1600, 900), Image.LANCZOS)
im.save("assets/img/ch_w01.webp", "WEBP", quality=82)
EOF
cd src && python3 build.py && python3 verify.py
```

- 220 KB가 넘으면 quality를 75로 낮춥니다.
- 얼굴이 어려 보이거나 실존 인물과 닮았으면 "성인 얼굴과 7두신 비율로 다시"라고 요청합니다.
- 그림 안에 글자가 생기면 "글자 없이 다시"라고 요청합니다.
