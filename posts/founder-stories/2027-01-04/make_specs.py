#!/usr/bin/env python3
"""Week 4-10 Jan 2027 Founder Stories specs. Photos are read from PHOTOS (not committed)."""
import json, os, sys

PHOTOS = sys.argv[1] if len(sys.argv) > 1 else "photos"
WEEK = "posts/founder-stories/2027-01-04"

CTA = "Ye post us dost ko bhejo jise aaj iski zaroorat hai."

posts = [
    dict(slug="bezos", focus=0.12, tag="QUOTE",
         headline=[["\"We are willing to be", "band"], ["misunderstood for long", "band"], ["periods of time.\"", "plain"]],
         who="Jeff Bezos,", role="Founder of Amazon",
         slides=[
             dict(kicker="Kahani", title="Log **shak** karenge. Bezos ruke nahi.",
                  body="2011 ki Amazon shareholder meeting mein Bezos ne kaha: kuch **naya** karoge, to log lambe samay tak galat samjhenge.\nUnke liye yeh daam tha naya banane ka."),
             dict(kicker="Salesman ke liye sabak", title="Pehli **'NO'** final nahi hoti",
                  body="Naya product ho ya naya tareeka, client pehle shak karega.\nApni baat par tike raho, **follow-up** karte raho. Bharosa time se banta hai."),
         ],
         cta="Ye post us dost ko bhejo jo kuch naya shuru kar raha hai.",
         question="Aapko kab sabne galat samjha tha? Comment mein likho.",
         source="Source: Jeff Bezos, Amazon shareholder meeting 2011 (GeekWire, TechRadar)",
         credit="Photo: U.S. Dept. of War / PO1 Alexander Kubitza, public domain"),
    dict(slug="kiran", focus=0.18, tag="NUMBER",
         headline=[["₹10,000", "band"], ["aur ek garage se", "band"], ["shuru hua Biocon", "plain"]],
         who="Kiran Mazumdar-Shaw,", role="Founder of Biocon",
         slides=[
             dict(kicker="Kahani", title="**1978**, Bengaluru, ek garage",
                  body="Kiraye ke ghar ka garage aur sirf **₹10,000**. Yahin se Kiran Mazumdar-Shaw ne Biocon shuru kiya.\nAaj Biocon India ki sabse badi **biotech** companies mein se ek hai."),
             dict(kicker="Salesman ke liye sabak", title="Chhota start, **bada sapna**",
                  body="Bada office ya bada budget zaroori nahi.\nPehla client, pehla order, wahi asli shuruaat hai. **Aaj** shuru karo."),
         ],
         cta=CTA,
         question="Aapka pehla kaam kitne paise se shuru hua tha?",
         source="Source: WIPO Magazine; Wikipedia (Biocon, Kiran Mazumdar-Shaw)",
         credit="Photo: Wikimedia Commons (Kiran Mazumdar-Shaw, 2014)"),
    dict(slug="buffett", focus=0.10, tag="QUOTE",
         headline=[["\"Price is what you pay;", "band"], ["value is what", "band"], ["you get.\"", "plain"]],
         who="Warren Buffett,", role="Chairman, Berkshire Hathaway",
         slides=[
             dict(kicker="Kahani", title="Sasta nahi, **sahi** khareedo",
                  body="2008 ke shareholder letter mein Buffett ne likha: price woh hai jo aap dete ho, **value** woh hai jo aapko milti hai.\nYeh baat unhone socks aur stocks, dono par lagayi."),
             dict(kicker="Salesman ke liye sabak", title="Price pe mat lado, **value** dikhao",
                  body="Client bole 'mehenga hai', to pehle discount mat do.\nPucho: isse aapka **kya bachega**, kya badhega? Value samajh aayi, to price chhota lagta hai."),
         ],
         cta=CTA,
         question="Aapne kabhi mehenga kharida jo baad mein sasta pada?",
         source="Source: Warren Buffett, Berkshire Hathaway 2008 shareholder letter (CS Monitor)",
         credit="Photo: Wikimedia Commons, SelectUSA 2015, U.S. govt, public domain"),
    dict(slug="jobs", focus=0.08, tag="THEN vs NOW",
         headline=[["Garage mein 2 log.", "band"], ["10 saal baad:", "band"], ["$2 billion company.", "plain"]],
         who="Steve Jobs,", role="Co-founder of Apple",
         slides=[
             dict(kicker="Then vs Now", title="**20** saal ki umar, ek garage",
                  body="Stanford 2005 mein Jobs ne bataya: Woz aur maine Apple mere parents ke **garage** mein shuru kiya, jab main 20 saal ka tha.\n10 saal mein Apple **$2 billion** ki company ban gayi, 4,000 se zyada log."),
             dict(kicker="Salesman ke liye sabak", title="**Stay hungry.** Stay foolish.",
                  body="Speech ki aakhri line yahi thi.\nHar din kuch naya seekho, aur sawaal poochne se mat sharmao. **Bhookh** hi growth hai."),
         ],
         cta=CTA,
         question="Aapka 'garage' kya tha, jahan se aapne shuru kiya?",
         source="Source: Steve Jobs, Stanford commencement speech, 12 June 2005 (Stanford News)",
         credit="Photo: Matthew Yohe, Wikimedia Commons, CC BY-SA 3.0"),
    dict(slug="mariwala", focus=0.05, tag="STORY",
         headline=[["Jo company khareedna", "band"], ["chahti thi, usi se", "band"], ["brand khareed liya", "plain"]],
         who="Harsh Mariwala,", role="Founder of Marico",
         slides=[
             dict(kicker="Kahani", title="HUL vs **Marico**",
                  body="1990s ke end mein Hindustan Unilever Marico ko **khareedna** chahti thi. Harsh Mariwala ne mana kar diya.\n2006 mein Marico ne HUL se hi **Nihar** brand ₹216 crore mein khareed liya."),
             dict(kicker="Salesman ke liye sabak", title="Bade competitor se **daro mat**",
                  body="Saamne bada player ho, phir bhi apni taakat pe kaam karo.\nMarico ne Parachute ko tin ki jagah **plastic** mein bechna shuru kiya. Chhota idea, bada fark."),
         ],
         cta=CTA,
         question="Aapke market mein sabse bada competitor kaun hai?",
         source="Source: Business Today (Mar 2025); Business Standard (8 Mar 2006)",
         credit="Photo: Marico"),
    dict(slug="nadar", focus=0.10, tag="NUMBER",
         headline=[["₹2,708 crore daan.", "band"], ["Yaani roz lagbhag", "band"], ["₹7.4 crore.", "plain"]],
         who="Shiv Nadar,", role="Founder of HCL",
         slides=[
             dict(kicker="Kahani", title="India ke **No. 1** daani",
                  body="EdelGive Hurun India Philanthropy List 2025 mein Shiv Nadar aur family **sabse upar** rahe.\nFY25 mein **₹2,708 crore** ka daan, yaani roz lagbhag ₹7.4 crore."),
             dict(kicker="Salesman ke liye sabak", title="Jo **dete** hain, wahi yaad rehte hain",
                  body="Badi kamai ka matlab hai badi zimmedari.\nHar client ko sirf deal nahi, **madad** do. Log product bhool jaate hain, madad nahi."),
         ],
         cta=CTA,
         question="Agar aap ek cause ko daan dete, to kaun sa?",
         source="Source: EdelGive Hurun India Philanthropy List 2025 (YourStory, Business Today)",
         credit="Photo: Wikimedia Commons (Shiv Nadar)"),
    dict(slug="murthy", focus=0.05, tag="LESSON",
         headline=[["Patni ki bachat ke", "band"], ["₹10,000 se", "band"], ["shuru hui Infosys", "plain"]],
         who="N. R. Narayana Murthy,", role="Co-founder of Infosys",
         slides=[
             dict(kicker="Kahani", title="**1981** ka bharosa",
                  body="Sudha Murty ki bachat thi ₹10,250. Unhone **₹10,000** Narayana Murthy ko diye aur ₹250 apne paas rakhe.\nWoh kehti hain yeh **risk** tha, kyunki unka pichla venture Softronics fail ho chuka tha."),
             dict(kicker="Salesman ke liye sabak", title="Ek **fail** ke baad bhi try karo",
                  body="Pehli koshish fail hui, phir bhi Murthy ruke nahi.\nKal ki 'NO' aaj ka sabak hai. Aur jo aap pe **bharosa** kare, use kabhi mat bhoolo."),
         ],
         cta=CTA,
         question="Aapke career mein sabse pehle kisne aap pe bharosa kiya?",
         source="Source: Sudha Murty to Business Standard (Mar 2024); Business Today",
         credit="Photo: Wikimedia Commons (Narayana Murthy, CIF)"),
]

for i, p in enumerate(posts):
    spec = dict(photo=os.path.join(PHOTOS, p["slug"] + ".jpg"), photo_focus=p["focus"], tag=p["tag"],
                headline=p["headline"], who=p["who"], role=p["role"], slides=p["slides"], cta=p["cta"],
                question=p["question"], source=p["source"], credit=p["credit"],
                out=f"{WEEK}/{i+1:02d}_{p['slug']}.jpg")
    path = f"{WEEK}/{i+1:02d}_{p['slug']}.json"
    json.dump(spec, open(path, "w"), ensure_ascii=False, indent=1)
    print(path)
