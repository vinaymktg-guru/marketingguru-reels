# Weekly build for the two other brands (Mera Bachcha India, Bharat AI)

Vinay approved the plan on 14 Nov 2026. Same engine as the Marketing Guru reels: add `"brand": "mb"` or `"brand": "ba"`
to a lesson JSON and build.py switches colours, logo, handle, labels and default voice.

| | Mera Bachcha India (`mb`) | Bharat AI (`ba`) |
|---|---|---|
| Metricool blogId | 8084158 | 8084230 |
| Networks | Instagram @merabachcha_india + Facebook | Instagram @bharat_ai3110 + Facebook |
| Post time (IST) | 11:30 | 19:00 |
| Reel voice | hf_alpha (Hindi female), speed 1.08 | hm_omega (Hindi male), speed 1.12 |
| Labels | AAJ KI BAAT / AKSAR GALTI / YEH KAREIN / KYUN ZAROORI HAI | AI TIP / PURANA TAREEKA / YEH PROMPT LIKHO / FAYDA |
| Slug prefix | `mb-NNN-…` | `ba-NNN-…` |

## Week pattern (Mon to Sat, Sunday rest)
Mera Bachcha: Mon reel parenting habit · Tue poster health checklist · Wed reel growth milestone · Thu carousel myth vs fact · Fri reel health awareness · Sat poster mother's wellbeing.
Bharat AI: Mon reel AI for sales · Tue carousel 5 prompts · Wed reel AI for marketing · Thu reel tool in 30 sec · Fri carousel before vs after AI · Sat reel sales + AI.

## Reels (3 a week for mb, 4 for ba)
1. `bash setup.sh`. Number reels from the highest existing `lessons/mb-*.json` / `lessons/ba-*.json` (start at 001).
2. Write the lesson JSON like lessons/001-just-checking-in.json plus `"brand"`. On-screen text Hinglish in Roman script (max ~14 words a scene),
   `vo` in Devanagari, `"lang": "hi"`. Target 22 to 30 seconds. Keys caption, first_comment as in the reference (no yt_ keys: these brands have no YouTube).
   For `ba` the "fix" scene shows the exact prompt to type (short), "mistake" shows the slow old way.
3. `python3 build.py lessons/<file>.json --preview`, look at reels/<slug>_preview.png (no overflow, nothing cut), then build fully.
4. Commit and push; use COMMIT-PINNED raw URLs (https://raw.githubusercontent.com/vinaymktg-guru/marketingguru-reels/<sha>/reels/<slug>.mp4 and _cover.jpg); check HTTP 200.
5. createScheduledPost: providers instagram + facebook, instagramData {"type":"REEL","showReelOnFeed":true,"isAiGenerated":true}, facebookData {"type":"REEL"}, media = mp4 URL, videoThumbnailUrl = cover URL, autoPublish true.

## Posters and carousels (Canva)
1080x1440. Poster = 1 page, carousel = 5 slides. Same look every time for each brand.
- mb: deep plum #400A2C background, pink #FF96C4 accents, white text, friendly rounded bold headlines, simple flat illustrations (toys, books, clock, plate, a parent with a school-age child seen from behind). Footer "@merabachcha_india". Top-left wordmark "MERA BACHCHA INDIA".
- ba: navy #091830 background, saffron #FF8A1F accents with a little green #1FA971, white text, bold condensed caps headlines, prompts shown inside a rounded "chat box". Footer "@bharat_ai3110". Top-left wordmark "BHARAT AI".
- ba logo: every ba post/carousel uses the new logo top-left (Canva asset MAHbO23fsAQ = assets/ba_header_transparent.png), not typed "Bharat AI" text.
Check every page in the thumbnail (text exact, nothing overflows, straight quotes), export png, schedule as instagramData {"type":"POST"} + facebookData {"type":"POST"}.

## Captions
Hinglish. Hook line, 1 to 2 lines of value, a save line and a share line, exactly 5 hashtags.
mb always starts #MeraBachchaIndia (mix #ParentingTipsHindi #BachchonKiParvarish #ParentingIndia #MomLife); ends health posts with "Apne doctor se salah zaroor lein."
ba always starts #BharatAI (mix #AITipsHindi #ChatGPTHindi #SalesTips #AIForBusiness). firstCommentText = one question.

## Rules
mb (STRICT, IMS Act and safety): never infant formula, feeding bottles, baby food, breastfeeding or feeding advice, supplements, medicines, any company or product; no babies under 2 in pictures and no mother-with-infant imagery; health topics only as general awareness that matches public guidance from WHO, IAP or the Ministry of Health (check with WebSearch, name the source in the email); no diagnosis, dose or treatment; no fear hooks; no real child or parent names.
ba: check every tool name, feature and price on the tool's official page before writing it; no "free forever" or earnings claims; prompts must be ones you have reasoned through as sensible; AI content labelled.
Both: no politics, no religion, never name British Life Sciences or its products, no invented statistics, no real customer/doctor/colleague names.

## Bharat AI carousels: CINEMATIC style (from 22 Nov 2026, Vinay: "I like this kind of Carousel for Bharat AI")
Replaces the navy chat-box look for ba carousels. Full-bleed cinematic AI picture, same hero every time, two-line headline at the bottom.
- Hero: field salesman, early 30s, short black hair, neat beard, white shirt rolled sleeves, dark trousers, brown leather satchel, vintage black motorcycle,
  plus a small glowing saffron-orange orb of light beside him (the orb = AI). Reference image Canva asset MAHblMTeBq4: pass it in imageReferences on every
  generate-image call (PORTRAIT_3_4) and write "Same man, same white shirt..., same orb". Painterly, golden hour, brown/amber, subject in upper two thirds,
  lower third dark. Always add "No temples, no religious buildings or symbols. No text, no letters, no logos."
- Template: copy-design DAHblDlwzPw (6 slides; add slides with merge-designs insert_pages, ONE operation per call). Each page = image rect (update_fill),
  white line (condensed font, 88 px; 72 if over 24 characters), saffron #FF8A1F line (88 px for a slogan, 58 px for a 2-line prompt, top 1135-1140),
  small "@bharat_ai3110" line, "Visual AI se bana hai", logo top-left. Element ids differ on every page and in every copy: read design_content first.
- Slide plan: cover, one idea per slide (white = label or "Pehle: ...", saffron = the prompt to copy), last slide "Follow @bharat_ai3110".
  Tue = 5 prompts (7 slides), Fri = before vs after AI (6 slides). Caption line: "Is post ke visuals AI se bane hain."
- Check every thumbnail for religious buildings/symbols in the background and regenerate if any (the first hilltop image MAHblNayL1I has a spire: do not use).

## Bharat AI carousels: Vinay's feedback of 8 Dec 2026 (chat)
- Script: Hindi words in Devanagari, English words in English ("रोज़ एक AI टिप", "अभी Budget नहीं"). Prompts to copy stay in English. He said this "will connect better".
  Applied to the 8-Dec and 11-Dec carousels and their captions. Devanagari lines need font_weight bold (the condensed font has no Hindi glyphs, Canva falls back).
- Tip number must stand apart from the heading: not "1. heading". Use a saffron pill "TIP 1 / 5" above the heading (cinematic slides) or a big saffron numeral (minimal slides).
- Patterns may be mixed ("you can do like this also + mix of all pattern"). He shared reference carousels: dark text-only slides with a big accent numeral, bold left-aligned heading,
  small footer (name left, page count "2/6" right); picture cover with a big title; cover with the number in the accent colour and a highlight pill on the key phrase.
  Use these as LAYOUT ideas only, in Bharat AI colours, logo and hero: never copy another creator's name, photo, wording or branding.
  Sample: Canva DAHdGKeS0Cc "BA SAMPLE – Minimal numbered carousel" = cinematic cover + navy #091830 text slides (numeral 200 px saffron at top 440, heading 80 px at 690,
  prompt 64 px saffron at 815, footer 30 px #9AA7BD at 1320, all left 90, width 900) + cinematic last slide. Text slides need no AI picture, so they avoid the Canva image cooldown.
  Not yet confirmed by Vinay as approved for posting; ask in the weekly email which pattern he prefers.
- Pictures (Vinay, 8 Dec 2026): "Pic are necessary many times. First page is mandatory." The COVER always carries a picture. Inner slides: sometimes text-only,
  sometimes the picture on every slide as a dimmed/blurred background. Canva edit tools cannot blur, so dim it: full-page image at the back + full-page navy #091830
  rectangle at opacity 0.8 above it, then the text (sample DAHdGKeS0Cc slide 3). Any slide with a picture keeps the small "Visual AI से बना है" label.
- 8 Dec 2026: Vinay chose the "New Style" for the Fri 11-Dec post: cinematic cover + numbered inner slides with the picture dimmed behind the text on every slide + cinematic last slide.
  Design DAHdGKeS0Cc (renamed "BA 11-Dec-2026 – Carousel – Naye lead ... (new style)") is now the posted version and the template to copy for this style; old DAHc4AS8LJg is unused.
  Metricool draft uuid 690689217131004153 carries it (still a draft).
- Reels too (Vinay chose this on 8 Dec 2026): ba on-screen text = Hindi in Devanagari + English words in English, same as carousels; captions and first comments too.
  build.py now draws any Devanagari word in Poppins Bold (dfont) and the ba labels are Devanagari. Write lesson "text" fields that way from now on; "vo" stays Devanagari.
