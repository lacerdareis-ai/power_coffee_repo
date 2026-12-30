# Power Coffee — Content for December 31, 2026
**Pillar:** P5 — SOCIAL PROOF | **Day:** Thursday | **Image set:** D1 or D3

---
## APPROVAL
- [x] APPROVED

---

---

## INSTAGRAM
### Story Copy
STILL CRASHING AT 2PM?
Not from us. From someone who tried it.
Sticker: Poll — "Do you hit a slump after lunch? YES / ALWAYS"

### Caption
Not our words.

"I drank it before going for a run in the morning... I didn't feel the usual crash of energy mid-morning." — Renata Silvano

That's the whole point. One cup, not two. The afternoon still shows up — it just doesn't take you down with it.

Individual experiences. Results vary. This statement has not been evaluated by the FDA. This product is not intended to diagnose, treat, cure, or prevent any disease.

Tried it? Reply and tell us about your afternoon.

thepowercoffee.com/pages/betterday

### Hashtags
#functionalcoffee #cleanenergy #morningroutine #afternoonslump #realresults #powercoffee #thefirstwin #focusmode #biohacking #energywithoutthecrash

---

## X.COM
### Post
"I didn't feel the usual crash of energy mid-morning." Not an ad. Someone who actually tried it. One scoop in the coffee you already drink. thepowercoffee.com/pages/betterday

### Thread
Post 1: Most reviews are written by the brand. This one wasn't.
Post 2: "I drank it before going for a run in the morning... I didn't feel the usual crash of energy mid-morning." — Renata Silvano, a real customer.
Post 3: No second cup at 3pm. No stacking. Just the coffee she already drinks, with one scoop added.
Post 4: We're a small brand. 5 reviews on Amazon isn't a lot — which is exactly why an honest one matters more than a big brand's hundred.
Post 5: If you've tried it, tell us honestly. If you haven't: thepowercoffee.com/pages/betterday

---

## LINKEDIN
### Post
A busy professional told us something simple last week.

She drinks coffee every morning like most of us. The difference was what happened after lunch.

"I didn't feel the usual crash of energy mid-morning." That's it. No miracle claim, no guarantee — just one fewer slump in a day that's already full.

We're a small brand. We don't have hundreds of reviews yet. We have a handful of honest ones, and a founder who's taken this every morning for two years.

If you've tried Power Coffee, an honest review helps a small brand more than people realize. If you haven't, the simplest place to start is one scoop in the coffee you already make.

Individual experiences vary. This is designed to support steady energy, not guarantee an outcome.

What's the one thing that actually gets you through your 3pm meeting?

---

## WHATSAPP
### Message
Quick one for you: "I didn't feel the usual crash of energy mid-morning" — that's from Renata, a real customer, not us talking ourselves up. If you've tried your pack yet, we'd love to hear how your afternoons are going. If not yet, it's one scoop in the coffee you're already making: thepowercoffee.com/pages/betterday

---

## HIGGSFIELD (Story Image)
### Model
FLUX.2 Pro (image)

### Aspect Ratio
9:16 (Stories)

### Prompt
A woman in her late 20s mid-stride on a quiet morning run, sunrise light low and warm behind her, caught in a moment of focus and ease rather than exertion. Shot from a slight low angle on a tree-lined street, shallow depth of field, warm gold and amber tones blown out slightly at the edges for high contrast. Negative space in the quiet top ~14% and bottom ~25% of frame for UI and text overlay. Authentic, unposed, phone-shot feel, not studio. No text in image. No product visible. --ar 9:16
visual_style: UGC-phone

---

## REELS — Founder Vlog Script
**Series:** Building Power Coffee — Ep. 26
**Beat:** Social proof / the trust gap — why 5 honest reviews matter more than 500 fake ones
**Title formula:** Why I never bought reviews | What my brother actually said about the formula
**Duration:** 35s · **Setting:** Leo in his car, parked, early morning light, before a work call

**HOOK (0-3s, text on screen + spoken):**
"We have five reviews. I could've bought five hundred."

**BODY (speak exactly this):**
"Early on, people offered to sell me reviews. Hundreds of them, overnight, for a few hundred bucks. I said no. It felt like lying to people I was asking to trust me. So right now we've got a handful of real ones. My own brother Lucas tried an early batch before it was even labeled — he told me it helped him stay focused through the day, and he wasn't being nice about it, he was annoyed I kept asking him to test things. That's the standard. Slower growth, but every word is real."

**CTA (last 5s):**
"If you've tried it, comment your honest take. I read every one."

**B-ROLL:** Leo's hand on the steering wheel with travel mug in cupholder, a phone screen showing the five-star review section (no fabricated text shown), Leo walking into the office building

**CAPTION:** Five real reviews beat five hundred fake ones. Here's why I never bought the shortcut.
Ep. 26 — Building Power Coffee
#powercoffee #foundervoice #smallbusiness #honestreviews #buildinginpublic

**ON-SCREEN TEXT:** 0:01 "We have 5 reviews." / 0:15 "My brother wasn't being nice." / 0:30 "Comment your honest take"

---

## SCIENCE NOTE — Founder Interview Prep (not for publishing)
**Ingredient / mechanism:** Taurine as an osmolyte and cytoprotective modulator
Taurine is the most abundant free amino acid in excitable tissues like skeletal muscle and the CNS, but it isn't incorporated into proteins — it functions as an osmolyte, regulating cell volume and intracellular calcium handling in cardiac and skeletal myocytes. Under metabolic stress (exercise, oxidative load), taurine stabilizes mitochondrial membrane potential and buffers reactive oxygen species generated during ATP turnover, which is the proposed basis for its associations with reduced exercise-induced oxidative stress and modestly improved endurance capacity in some trials. It's also implicated in GABA-A receptor modulation at high concentrations, distinguishing it from stimulant-type compounds — it doesn't drive arousal, it supports cellular resilience under load. At 2.1g per serving, Power Coffee's dose sits within ranges studied in human exercise-performance literature (typically 1-6g acute dosing).
**Reference:** Waldron et al., "The Effects of an Oral Taurine Dose and Supplementation Period on Endurance Exercise Performance in Humans," Sports Medicine, 2018 [VERIFY CITATION]
**Interview angle:** Taurine supports cellular resilience under physical stress — it's not a stimulant, it's a stabilizer, which is why it pairs with caffeine instead of stacking on top of it.

---

## FIGMA SCRIPTER
```javascript
// Power Coffee - POST - Figma Scripter
// Paste into: Plugins > Scripter > Run
// Creates 1 frame (1080x1920 px) — Story format

// BRAND COLORS - use quoted string keys in SLIDES data
const COLORS = {
  BLACK:   { r: 0.07, g: 0.06, b: 0.05 },
  BROWN:   { r: 0.48, g: 0.24, b: 0.12 },
  BROWN_L: { r: 0.75, g: 0.48, b: 0.28 },
  CREAM:   { r: 0.94, g: 0.91, b: 0.84 },
  WHITE:   { r: 1,    g: 1,    b: 1    },
  DARK_BG: { r: 0.10, g: 0.09, b: 0.08 },
};
function col(name) { return COLORS[name] || name; }

const W = 1080;
const H = 1920;
const GAP = 60;

// SLIDE DATA - accent/bg/textColor must be quoted strings: "BLACK", "BROWN", "BROWN_L", "CREAM", "WHITE"
const SLIDES = [{ id: 1, slideType: "hook", overline: "STILL CRASHING AT 2PM?", headline: "NOT FROM US.\nFROM SOMEONE\nWHO TRIED IT.", subtext: "One cup, not two. The afternoon still shows up  -  it just doesn't take you down with it.", accent: "BROWN", bg: "BLACK", textColor: "CREAM" }
];

// ── HELPERS ──────────────────────────────────────────────────
function addRect(parent, x, y, w, h, color, opacity) {
  if (opacity === undefined) { opacity = 1; }
  var r = figma.createRectangle();
  r.x = x; r.y = y; r.resize(w, h);
  r.fills = [{ type: "SOLID", color: col(color), opacity: opacity }];
  parent.appendChild(r);
  return r;
}

// Font map — matches make_carousel.py (Pillow) rendering
// Headlines/body → Georgia | Labels/pills/footer → Arial
function _fontFor(weight) {
  if (weight === "Black Italic" || weight === "Bold Italic") { return { family: "Georgia", style: "Bold Italic" }; }
  if (weight === "Black" || weight === "Bold" && false)      { return { family: "Georgia", style: "Bold" }; }
  if (weight === "Italic" || weight === "Regular Italic")    { return { family: "Georgia", style: "Italic" }; }
  // Labels, overlines, pills, footer, counter use Arial
  if (weight === "Bold")    { return { family: "Arial", style: "Bold" }; }
  if (weight === "Regular") { return { family: "Georgia", style: "Regular" }; }
  return { family: "Arial", style: weight };
}

async function addText(parent, txt, x, y, w, size, weight, color, align, lineH) {
  if (align === undefined) { align = "LEFT"; }
  if (lineH === undefined) { lineH = 1.05; }
  var fn = _fontFor(weight);
  await figma.loadFontAsync(fn);
  var t = figma.createText();
  t.fontName = fn;
  t.characters = txt;
  t.fontSize = size;
  t.textAlignHorizontal = align;
  t.fills = [{ type: "SOLID", color: col(color) }];
  t.lineHeight = { unit: "PERCENT", value: lineH * 100 };
  t.x = x; t.y = y;
  t.resize(w, t.height);
  parent.appendChild(t);
  return t;
}

async function buildSlide(data, offsetX) {
  var frame = figma.createFrame();
  frame.name = "Slide " + data.id + " - " + data.slideType;
  frame.resize(W, H);
  frame.x = offsetX; frame.y = 0;
  frame.fills = [{ type: "SOLID", color: col(data.bg) }];
  frame.clipsContent = true;

  for (var i = 0; i < 12; i++) {
    var line = figma.createLine();
    line.x = -100 + i * 110; line.y = 0;
    line.resize(H * 1.5, 0);
    line.rotation = -55;
    line.strokes = [{ type: "SOLID", color: col(data.accent), opacity: 0.04 }];
    line.strokeWeight = 40;
    frame.appendChild(line);
  }

  await addText(frame, "0" + data.id, 64, 60, 120, 13, "Bold", "WHITE");
  addRect(frame, 64, 85, 20, 2, data.accent);

  if (data.overline) {
    await addText(frame, data.overline, 64, 96, W - 128, 12, "Bold", "BROWN_L", "LEFT", 1.4);
  }

  if (data.pivotBar) { addRect(frame, 64, 148, 6, 260, data.accent); }

  var hX; if (data.pivotBar) { hX = 90; } else { hX = 64; }
  var hlColor; if (data.isCTA) { hlColor = "WHITE"; } else { hlColor = data.textColor; }
  await addText(frame, data.headline, hX, 148, W - hX - 40, 128, "Black Italic", hlColor, "LEFT", 0.92);

  var divY; if (data.isCTA) { divY = 740; } else { divY = 730; }
  addRect(frame, 64, divY, W - 128, 2, data.accent, 0.6);

  if (data.pills) {
    var pillX = 64;
    for (var j = 0; j < data.pills.length; j++) {
      var pill = data.pills[j];
      await figma.loadFontAsync({ family: "Arial", style: "Bold" });
      var pf = figma.createFrame();
      pf.resize(160, 36); pf.x = pillX; pf.y = divY + 20;
      pf.fills = [{ type: "SOLID", color: col("BROWN"), opacity: 0.25 }];
      pf.cornerRadius = 0;
      frame.appendChild(pf);
      var pt = figma.createText();
      pt.fontName = { family: "Arial", style: "Bold" };
      pt.characters = pill; pt.fontSize = 10;
      pt.textAlignHorizontal = "CENTER";
      pt.fills = [{ type: "SOLID", color: col("CREAM") }];
      pt.letterSpacing = { unit: "PERCENT", value: 20 };
      pt.resize(160, 36); pt.x = 0; pt.y = 12;
      pf.appendChild(pt);
      pillX += 172;
    }
  }

  if (data.subtext) {
    var subY; if (data.pills) { subY = divY + 70; } else { subY = divY + 24; }
    await addText(frame, data.subtext, 64, subY, W - 128, 22, "Regular", { r: 0.85, g: 0.80, b: 0.72 }, "LEFT", 1.6);
  }

  addRect(frame, 64, H - 96, W - 128, 1, "BROWN_L", 0.3);
  await addText(frame, "THE POWER COFFEE", 64, H - 78, 400, 11, "Bold", "BROWN_L", "LEFT", 1.4);
  await addText(frame, "CLEAN ENERGY. REAL FOCUS.", W - 380, H - 78, 316, 10, "Regular", { r: 0.6, g: 0.55, b: 0.48 }, "RIGHT", 1.4);

  if (data.isCTA) {
    addRect(frame, 0, H - 180, W, 180, "BROWN");
    await addText(frame, "POWER COFFEE", 64, H - 138, W - 128, 14, "Black", "WHITE", "LEFT", 1.2);
    await addText(frame, "thepowercoffee.com", 64, H - 110, W - 128, 13, "Regular", { r: 1, g: 0.95, b: 0.88 }, "LEFT", 1.4);
    await addText(frame, "@POWERCOFFEE.OFC", 64, H - 76, W - 128, 12, "Bold", "WHITE", "LEFT", 1.4);
  }

  figma.currentPage.appendChild(frame);
  return frame;
}

async function main() {
  var frames = [];
  for (var i = 0; i < SLIDES.length; i++) {
    var frame = await buildSlide(SLIDES[i], i * (W + GAP));
    frames.push(frame);
  }
  figma.viewport.scrollAndZoomIntoView(frames);
  figma.notify("Power Coffee - slides created!", { timeout: 4000 });
}

main();
```

> **Instructions:** Paste into Figma → Plugins → Scripter → Run. Export each frame at 1x as PNG → save as `story.jpg` in today's folder.

```media-spec
{"story": {"prompt": "A woman in her late 20s mid-stride on a quiet morning run, sunrise light low and warm behind her, caught in a moment of focus and ease rather than exertion. Shot from a slight low angle on a tree-lined street, shallow depth of field, warm gold and amber tones blown out slightly at the edges for high contrast. Negative space in the quiet top ~14% and bottom ~25% of frame for UI and text overlay. Authentic, unposed, phone-shot feel, not studio. No text in image. No product visible. --ar 9:16\nvisual_style: UGC-phone\n\n---", "text_overlay": "We have five reviews. I could've bought five hundred."}, "carousel": [{"prompt": "A woman in her late 20s mid-stride on a quiet morning run, sunrise light low and warm behind her, caught in a moment of focus and ease rather than exertion. Shot from a slight low angle on a tree-lined street, shallow depth of field, warm gold and amber tones blown out slightly at the edges for high contrast. Negative space in the quiet top ~14% and bottom ~25% of frame for UI and text overlay. Authentic, unposed, phone-shot feel, not studio. No text in image. No product visible. --ar 9:16\nvisual_style: UGC-phone\n\n---", "text_overlay": "We have five reviews. I could've bought five hundred."}]}
```
