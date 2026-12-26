# Founder Stories – 11:00 AM single-image posts (@marketingguru_vp, IG + FB)

A separate series, started 26 Dec 2026, inspired by startup_aura / startupbydoc (1M+ pages):
a real founder photo on top, a bold headline in gold bands below, VP logo, handle.
Our edge over those pages: every quote and number is traced to its original source.

## Weekly cycle (one email a week)
- Vinay drops one licensed photo per founder into Drive folder
  "Founder Stories - Photos (MG 11 AM)" (id 1s4xa_cMRnyrZN-GY5aum5m2F3yPF8QlU),
  file name = the slug from the photo list, e.g. `bezos.jpg`.
  Photo sources he may use: the company's official press/media kit, or Wikimedia Commons
  (note author + licence for the credit line). No screenshots of news sites, no Getty/agency photos.
- Saturday build (scheduled task) builds next Mon–Sun as Metricool DRAFTS at 11:00 IST and sends
  ONE email: the 7 previews + sources, and the photo list for the week after.
- Vinay replies APPROVED / APPROVED except <days> / STOP <day> / a change. The hourly checker applies it.
- A founder whose photo is missing that week: skip the day (leave the slot empty) and move him to the next list.

## Weekly mix (7 posts)
Mon quote · Tue "number" card · Wed quote · Thu then-vs-now · Fri quote · Sat number card · Sun lesson-from-a-founder.
Indian founders at least 4 of 7. Text in Hinglish (headline) with an English quote kept word-for-word when it is a quote.

## Rules
- A QUOTE is used only if it can be traced to its original: the founder's own letter, book, talk video or a named
  interview. Two reliable sources, one of them the original if it exists. Keep the exact words; a Hinglish
  translation goes in the caption, not inside quote marks. Many viral quotes are fake or twisted
  (e.g. the "education will no longer hold importance" Musk card) – never use those.
- A NUMBER is used only if two reliable sources agree (e.g. EdelGive Hurun list + a major newspaper); state the year.
- Positive or neutral. No politicians in the photo or the story, no religion, no court cases, no stock tips,
  no pharma/medical claims, no company logos added by us, nothing about Vinay's employer.
- Credit line on every card (photo source + licence). Sources listed in the weekly email.
- Caption: 3–5 lines Hinglish, one question to drive comments, source line, 5 hashtags max.

## Build
`python3 tools/founder_card.py posts/founder-stories/<monday-date>/<slug>.json` → `<slug>.jpg` (1080x1350).
Spec fields are in the script docstring. Commit on branch `founder-stories`, push, use the commit-pinned raw URL
`https://raw.githubusercontent.com/vinaymktg-guru/marketingguru-reels/<sha>/posts/founder-stories/...jpg`.
Original photos are NOT committed (only the finished cards); keep them in Drive.
