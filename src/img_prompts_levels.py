# -*- coding: utf-8 -*-
"""단계·의뢰 그림 요청문(97장)을 CHATGPT_IMAGE_PROMPTS.md 「4. 단계 그림」으로 씁니다.
사용: python3 img_prompts_levels.py  (문서의 「4.」 이하를 새로 씀)"""
import pathlib
REPO = pathlib.Path(__file__).parent.parent
D = "박사"; H = "하루"; F = "the fruit-fly researcher"; A = "주판봇"

S = {
1: ["Muffin or poodle?",
    [f"{D} shows two look-alike photo frames side by side, one of a blueberry muffin and one of a curly poodle face, both blank-labeled. {A} writes an endless rule list on a long paper scroll that unrolls across the floor, while {H} holds two question-mark cards and {F} squints at the frames with a magnifying glass.",
     f"A soft museum-style display: a glowing nerve cell model on the left and a small fruit fly with a tiny glowing mushroom-shaped memory organ in its head on the right. {D} points to the brightening connections between them like a teacher. {H} notes it on a clipboard. A wall timeline shows simple old and new device icons (no numbers).",
     f"{D} at a whiteboard-sized balance: two input pipes pour colored marbles (different sizes = weights) into a round mixing bowl; when the bowl fills past a red line, a small lamp lights up. {H} adjusts one pipe's valve, {F} watches the red line.",
     f"A gallery wall of seven glowing curve-shaped neon signs (step, S-curve, smooth S, bent line, gentle bent line, smooth bent curve) with no text. {H} walks past them with a small glowing ball that changes brightness under each sign. {A} poses proudly under the bent-line sign.",
     f"The fish sorting conveyor: a long straight bar of yellow light divides big fish from small fish on a board. Each time a fish lands on the wrong side, {H} nudges the light bar a little with a long stick while {F} rings a small bell. A counter of tally marks (no digits) grows on the wall.",
     f"Two exam tables: on the left, {A} scores a perfect gold star on a practice sheet it has seen before; on the right, a new stack of unfamiliar fish arrives in a crate and {A} looks unsure. {D} holds a sealed envelope labeled only with a lock icon. {F} grins knowingly."]],
2: ["Two lines are better than one",
    [f"Four floor tiles at the corners of a square, two diagonal tiles glowing. {A} tries one straight pole at many angles and keeps failing, sweating. {F} sits on a crate with arms crossed. {H} draws the failed attempts as faint lines.",
     f"{F} lays two parallel poles to make a glowing band through the middle tiles; above, two small neuron lamps (hidden layer) connect to one output lamp. {H} gives a thumbs up, {A} stares open-mouthed.",
     f"A staircase-shaped sculpture is being smoothed into a gentle S-shaped slope by {H} with a sanding block; a marble rolls down the smooth slope. {D} points to a downhill arrow sign without letters.",
     f"A relay race running backwards: red baton-shaped sparks travel from the output lamp back through a layered network of lamps, and each runner ({H}, {F}, {A}) passes a smaller and smaller red spark to the next. {D} holds a stopwatch.",
     f"A skate park bowl: one skateboarder without momentum stops at each bump, another with a heavy backpack flywheel glides smoothly to the bottom. {H} watches the glider, {A} cheers loudly.",
     f"Seven fish-shaped trophies on a podium in different heights (probabilities), the tallest glowing. {D} pours water from one jug into seven glasses so the total stays the same. {F} checks the glass of the correct fish.",
     f"The real fish market sorting line with seven bins. A small screen above each bin shows a confidence bar; a few uncertain fish are sent to a human worker (X1 silhouette) on the side. {H} adjusts a dial for the confidence threshold."]],
3: ["Tools in hand",
    [f"A workbench with three toolboxes in different colors (different frameworks, no logos). {H} lifts a power drill replacing a hand screwdriver; {D} explains with an open toolbox. {A} tries to carry all three toolboxes at once.",
     f"Glass blocks of increasing dimension: one cube, a row, a flat tray, a deep block. {H} checks the shape of each with a measuring tape; {F} tries to push a five-cube row into a six-slot rack and it does not fit.",
     f"Two kitchens: on the left {H} cooks one dish step by step tasting each time (eager), on the right {A} runs a fast automated assembly line of pots following a printed recipe diagram (graph). {D} compares timing with two stopwatches.",
     f"A retro tape recorder: green tape winds forward while values are recorded, then rewinds in orange; {D} presses the rewind button, {H} catches small orange arrows (gradients) popping out.",
     f"A fish on a scale and a ruler; a curved chalk line on a board follows the dots of many fish (length vs weight). {H} bends a flexible ruler to match the curve, while a stiff straight ruler held by {A} misses the small fish.",
     f"{H} snaps together three Lego-like layer blocks into a small tower and presses a single big start button; the tower lights up. {A} looks disappointed that it was that easy.",
     f"A tiny glowing file capsule is handed from the lab to the factory: {H} gives it to X1's silhouette, and on a laptop browser in the factory a simple sorter interface (blocks only) runs. {F} carries a small box of two numbers (mean, spread) shown as two dials."]],
4: ["Choosing the way down",
    [f"A hiker ({H}) on a foggy hill takes steps downhill following the steepness of the ground under her feet; footprints show step sizes. {A} jumps huge leaps and overshoots the valley.",
     f"{F} uses a giant rolling pin to reshape a long narrow valley model into a round bowl; a marble that zigzagged in the narrow valley now rolls straight to the center. {D} applauds.",
     f"A fish-tasting table: {H} tastes one fish at a time and adjusts quickly, {A} waits to taste the whole basket before deciding, {F} tastes small handfuls. Three small trails on the floor show their paths.",
     f"A downhill ski course: at the top big strides, near the bottom tiny careful steps. {H} turns down a big dial as she descends. Flags along the course get closer together.",
     f"A long chain of people passing a whisper: the message gets fainter and fainter until the last person ({A}) hears almost nothing. {F} measures the sound with a small meter that drops to near zero.",
     f"Starting blocks on a running track with different spring stiffness; {D} adjusts each block carefully so runners start balanced. {H} compares two kinds of blocks labeled only with colors.",
     f"{H} first reads a stack of picture books with no answer keys, summarizing each into a small card, then takes a short quiz with the cards in hand. {D} nods approvingly."]],
5: ["Memorize less, answer more",
    [f"Six toy cars with different engines race down a valley model on different paths: one swings wide with a flywheel, one adjusts its tires per direction. {H} films them, {A} bets on the fastest-looking one.",
     f"A wall of many small handwritten-style picture cards (shapes only, not readable digits) being sorted into three bins: practice, check, final exam. {F} locks the final-exam bin with a padlock.",
     f"Two lines on a giant wall chart: one keeps going down, the other goes down then bends upward. {D} points at the bend with a pointer; {A} is still celebrating the line that goes down.",
     f"A weight-lifting gym where giant dumbbells get a small fine tag (penalty) attached; {H} swaps them for lighter balanced weights. {F} sweeps tiny unused weights away to zero.",
     f"A neuron sculpture where half of the lamps are covered with little caps chosen by a spinning lottery wheel each round. {H} spins the wheel; the remaining lamps glow brighter.",
     f"A runner ({A}) on a treadmill watching a check monitor; when the curve on the monitor stops improving, {D} raises a blank stop paddle and {H} saves a snapshot photo of the best moment.",
     f"Several measuring cups of different sizes pour into identical standard cups at each floor of a small building; {H} labels each floor with a color, everything lines up level. {F} checks with a spirit level.",
     f"An exam hall where a sealed box of brand-new picture cards is opened only once. {H} grades with a big grid chart where most marks fall on the diagonal. {D} watches solemnly."]],
6: ["A filter that scans",
    [f"A picture on a lightboard is shifted one tile to the right, and {A}'s rigid sorter machine panics because every input wire is now in the wrong place. {F} giggles.",
     f"{F} slides a small 3×3 magnifying window across a big pixel picture; each stop lights one tile on a smaller board. {H} records the glowing tiles.",
     f"Picture frames with a padded border of blank tiles; {H} steps the window two tiles at a time like hopscotch. {D} measures the resulting smaller board with a ruler.",
     f"A deck of transparent colored filter glasses fanned out; each glass casts a different pattern onto its own board. {A} holds up many boards at once, {H} counts the few filter glasses needed.",
     f"A 4-tile block of different-brightness lamps squeezed by {A}'s press into one tile keeping the brightest light; next to it a gentle averaging press used by {D}.",
     f"A compact assembly line: scanning windows, then a squeezing press, repeated twice, then a final selector with ten lamps. {H} feeds pictures in, and even shifted pictures come out right.",
     f"{H} feeds the same picture card into the machine several times, slightly moved and tilted each time; a pile of shifted copies grows. {F} approves.",
     f"A gallery of small learned filter patterns (stripes, edges, dots) framed on a wall. {D} and {H} admire them like abstract art; {A} tries to hang one upside down."]],
7: ["The first CNN",
    [f"{H} gently enlarges a tiny 8×8 mosaic tile picture into a bigger 32×32 mosaic using a magic loupe; the image becomes smoother. {F} compares the two.",
     f"A tall glass tower built floor by floor: one wide floor, six thin floors, sixteen small floors, then three narrowing floors of lamps. {D} holds blueprints with only diagrams; {A} counts bricks on the biggest floor.",
     f"A retro 1990s computer and a modern laptop face off running the same task; both screens show similar progress bars. {D} smiles with nostalgia, {A} expected the modern one to win by far.",
     f"Three contestants on a quiz stage: a small simple robot, a medium robot and a tall tower robot; their scoreboards are nearly the same height. {H} reads the results calmly.",
     f"Two plants watered with a small bucket and a big bucket: the tall complex plant grows much more with more water than the small plant. {F} measures their growth with a ruler.",
     f"{H} looks through a series of glass panels in a tunnel; the picture becomes edges, then shapes, then glowing dots. {D} holds a flashlight behind them.",
     f"A sorting counter with a confidence gauge: confident items go straight into the bin automatically, uncertain ones are handed to X2's silhouette for a human check. {H} sets the gauge needle high."]],
9: ["Borrowing experience",
    [f"A museum hall with four model towers of very different heights and shapes; {A} measures the tallest one, {F} admires the slim, efficient one.",
     f"Two stacked small 3×3 windows cover the same area as one big 5×5 window; {H} demonstrates with transparent overlays, {D} nods.",
     f"A thick stack of colored glass layers is squeezed into one thin glass by a single narrow press, and a heavy calculator drawing on the wall gets much lighter. {F} pushes the press, {H} weighs the result.",
     f"A very tall building where glowing bridges skip every two floors; a messenger runs down using the bridges and reaches the ground fast. {A} gasps, {D} points proudly.",
     f"An old camera and a new camera photograph the same object; the new photo has different colors and lighting. {H} looks worried holding both photos.",
     f"{H} hands a thick photo album (old experience) to the new camera, and with just a few new photos it learns quickly. {F} counts only a few photos on the table.",
     f"The photo album is given to a completely different task (sorting tools instead of pictures) and the robot gets confused; a robot that learned from scratch does better. {D} raises an eyebrow."]],
10: ["Summarize and recall",
     [f"A bow-tie shaped machine squeezes a big picture card into two glowing beads and expands it back into a slightly blurry copy. {H} compares original and copy.",
      f"Four bow-tie machines with middle beads of 2, 4, 8 and 16 sizes shown as bead counts; the copies get sharper from left to right. {A} wants the biggest, {F} asks about cost.",
      f"A factory line where normal items pass the bow-tie machine with clean copies, but a scribbled defective item comes out badly copied and a red lamp lights. X2's silhouette inspects it.",
      f"{H} turns two knobs in the middle of the machine and new imaginary pictures appear on the right side, shifting smoothly from one style to another.",
      f"An art studio: {A} in a beret paints forgeries of a flower picture, {F} as a judge compares them with the real one through a loupe; round by round, the forgeries get better.",
      f"{H} stands between a portrait of herself and a forged copy, holding up a blank consent form, serious but calm. {D} listens carefully."]],
11: ["Remembering over time",
     [f"A row of identical memo boxes on a conveyor; each box receives today's note and yesterday's notebook, writes, and passes the notebook on. {H} watches the flow.",
      f"An airport departure board-like wall with a rising zig-zag line of passengers (no numbers). {D} draws a simple last-year line next to it with chalk.",
      f"{H} looks through a window frame showing only the last twelve months on the chart and predicts the next point with a ruler.",
      f"A memo machine that has never seen such high values tries to draw beyond its paper and falls flat; {A} is shocked, {F} shrugs.",
      f"{H} subtracts last year's same-month bars from this year's bars, leaving only small change blocks that are easy to stack. {D} approves.",
      f"A long line of messengers passing a message back in time; the red glowing message fades as it goes further back. {F} listens with an ear trumpet at the far end.",
      f"A golden pipe carries a notebook almost unchanged across many boxes, with three gates operated by {H}; two distant numbers glow at the beginning and end of the belt."]],
12: ["Listen, understand, then speak",
     [f"{H} switches from one toolbox to another (different framework) and finds the same tools inside; the same tape recorder for gradients. {D} smiles.",
      f"A round cart track with five stations; a small cart loops through them again and again: compute, measure, clear, rewind, adjust. {H} drives the cart.",
      f"A row of letter-tiles being turned into number-tiles by a counting machine, then padded with blank tiles to equal length. {F} checks the lengths.",
      f"A help desk sorting customer message envelopes into three bins (delivery, refund, quality) shown with icons only. {H} reads, X3's silhouette waits.",
      f"Number-shaped wooden blocks enter a booth and come out as speech bubbles of different length (empty). {D} explains the idea with two arrows.",
      f"A listener machine stuffs a whole long message into a single small capsule and a speaker machine tries to talk from it; the capsule is overflowing. {A} squeezes harder.",
      f"Spotlight beams from the speaker machine point back to specific blocks as it talks, one by one. {H} operates the spotlight with headphones on."]],
13: ["Paying attention",
     [f"Three word tiles on a stage each hold three cards (question, key, value) shown as colored shapes; arcs of light connect matching questions and keys. {D} conducts.",
      f"Word tiles wearing badges with wave patterns showing their positions; {F} swaps two tiles and the waves no longer match. {H} laughs.",
      f"Several spotlights operated by {H}, 시아 and 모아 each shine different arcs between the same tiles. {A} tries to operate all of them.",
      f"A layered cake being assembled: attention layer, add-and-normalize glaze, feed-forward layer, glaze again; a skip ribbon runs around each layer. {H} decorates it.",
      f"The same exam table as week 12 with the same number blocks; a new tall transformer robot and the old booth machine sit side by side for a fair comparison. {D} referees.",
      f"A speaking machine that reads everything at once with many spotlights, while a curtain hides the future words to its right. {F} holds the curtain.",
      f"Two number-block sequences that contain the same blocks in different order; a robot without position badges thinks they are the same and is confused. {H} hands it badges."]],
14: ["Predicting the next word",
     [f"A huge library of customer-chat scrolls; {H} covers the next word on a scroll with her finger and guesses it. {D} reads along.",
      f"A simple counting machine that only looks at the last letter and picks the most frequent next one from a tally board. {A} feeds it, {F} smirks.",
      f"A tall tower of stacked identical decoder blocks with one-way arrows going up; {H} pours a stream of text into the bottom. {D} watches the top light up.",
      f"A temperature dial on the talking monitor: low setting gives a calm, neat speech bubble; high setting gives a wild, scrambled speech bubble (empty shapes). {H} turns the dial low.",
      f"Five towers of different sizes with a measuring stick showing the error going down and flattening; {A} wants to build a giant tower, {F} points at a small library pile.",
      f"The talking monitor answers a question about a missing record with a confident face but an empty filing drawer behind it; {H} pulls the right record from another cabinet.",
      f"{A} hands out gold star stickers for every answer, including a messy one; {D} lifts a rug and finds dust hidden underneath. X3's silhouette looks puzzled."]],
}
EX = {
8: [("a", f"A sorting line where two monitors (teal frame and pink frame) receive fish data; one forgot to rescale the measurements and its predictions scatter wildly. X1's silhouette brings the request."),
    ("b", f"A bank counter where cheque-shaped papers (blank) are read by two monitors; one keeps training too long and its gauge drifts upward. X2's silhouette waits."),
    ("c", f"Customers' photos taken slightly off-center are read by two monitors; the one that practiced with shifted pictures reads them correctly. X3's silhouette holds a phone.")],
15: [("a", f"A warehouse with stacks of boxes growing over time; two monitors forecast the next two years. One secretly peeks at future calendar pages mixed into its practice. X1's silhouette checks a calendar."),
     ("b", f"A defect inspection line; one monitor sets its alarm line after peeking at the answer sheet, the other sets it in advance from normal items only. X2's silhouette inspects a scratched part."),
     ("c", f"A delivery-date chatbot counter; one monitor answers from memory with a confident face, the other opens the order cabinet first and shows a blank speech bubble with a small hourglass icon when a record is missing. X3's silhouette waits.")],
}
TITLE = {}
def main():
    import importlib, sys
    sys.path.insert(0, str(REPO / "src"))
    lines = ["", "## 4. 단계 그림 — `lv_wNN_sK.webp` (3:2, 1200×800, 180 KB 이하)", "",
             "주마다 단계 하나에 한 장씩, 시험 주(8·15주)는 의뢰마다 한 장씩입니다(모두 97장). 받은 그림을 파일 이름대로 `assets/img/`에 넣으면 그 단계 제목 바로 아래에 들어갑니다.",
             "", "- 표지를 받은 대화에서 이어서 보내면 그림체가 맞습니다. 한 주(6~8장)씩 끊어 보내고, 한 메시지에 한 장씩 요청합니다.",
             "- 단계 그림은 **3:2 가로**입니다(표지·주차 그림은 16:9).", ""]
    for w in sorted(set(S) | set(EX)):
        m = importlib.import_module(f"page_w{w:02d}")
        if w in EX:
            lines += [f"### {w}주 — 시험 의뢰", ""]
            for (k, desc), T in zip(EX[w], m.TASKS):
                lines += [f"**{T['title']}** — `lv_w{w:02d}_t{k}.webp`", "```text",
                          f"[{w}주 의뢰 {k.upper()}] 표지와 같은 그림체와 규칙으로, 3:2 가로 한 장.", desc, "```", ""]
            continue
        Ls = m.W["levels"] if hasattr(m, "W") else m.LEVELS
        lines += [f"### {w}주", ""]
        for L, desc in zip(Ls, S[w][1]):
            n = L["n"]
            lines += [f"**{n}단계 {L['title']}** — `lv_w{w:02d}_s{n}.webp`", "```text",
                      f"[{w}주 {n}단계] 표지와 같은 그림체와 규칙으로, 3:2 가로 한 장.", desc, "```", ""]
        assert len(Ls) == len(S[w][1]), (w, len(Ls), len(S[w][1]))
    doc = REPO / "CHATGPT_IMAGE_PROMPTS.md"; t = doc.read_text(encoding="utf-8")
    i = t.find("\n## 4. 단계 그림")
    if i >= 0: t = t[:i]
    doc.write_text(t.rstrip() + "\n" + "\n".join(lines), encoding="utf-8")
    print("단계 그림 요청문", sum(len(v[1]) for v in S.values()) + sum(len(v) for v in EX.values()), "장")
if __name__ == "__main__": main()
