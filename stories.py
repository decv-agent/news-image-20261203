# stories.py — verified story set for Thursday 3 December 2026.
# Every fact checked against two wire sources (see ../RESEARCH_A.md,
# ../RESEARCH_B.md, ../RESEARCH_C.md). Dating discipline: stories that
# happened 1-2 Dec carry their date in the line and are listed in
# DATE CHECK; Thursday's own developments lead. Leaders' errors are
# deliberately not repeated: no 2025 Sri Lanka toll, no "224 dead"
# as confirmed, Nepal total is 5,366 not 3,915, Kyiv's 24/25 toll
# was Wednesday's — Thursday brought a fresh Obolon strike.

KICKER = ("Kyiv hit again as it buries Wednesday's 24 · Kim ends Beijing "
          "visit · 224 feared dead off Mauritania · Clipper flies by "
          "Earth tonight")

STATS = [
    ("4–5", "killed Thu in Kyiv's\nObolon strike"),
    ("224", "feared dead off\nMauritania (4 confirmed)"),
    ("+3.6°C", "El Niño peak forecast\nstrongest since 1950"),
    ("5,366", "Nepal flood toll\nafter 3,915 declared dead"),
    ("850", "seats in India's\nnew Lok Sabha"),
    ("20:14", "UTC — Europa Clipper\nflies by Earth"),
]

TIMELINE = [
    ("01:59", "Houthi debris hurts 4, Riyadh"),
    ("02:21", "M5.3 off Mackay"),
    ("MORNING", "Kyiv strike; Nepal 3,915 declared"),
    ("MIDDAY", "Kim ends visit; India 177–65"),
    ("15:00", "Huang faces Senate"),
    ("20:14", "Clipper flyby"),
]

HEROES = [
    dict(n=1, place="KYIV", region="EUROPE", field="War", cert="CONFIRMED",
         scene="kyiv", banner="4–5 DEAD THU",
         headline="Kyiv hit again: missile kills 4–5 at Obolon mall",
         dek="Thursday's Oasis-mall strike kills 4 (Reuters) to 5 "
             "(CNN-AP), 7+ wounded. Wed: 24–25 dead; German embassy "
             "and Opera hit.",
         why="WHY IT MATTERS: a second day of strikes on the capital.",
         src="REUTERS · BBC · AFP"),
    dict(n=2, place="BEIJING", region="EAST ASIA", field="Diplomacy",
         cert="CONFIRMED", scene="kim", banner="FIRST SINCE 1982",
         headline="Kim ends Beijing visit, heads home by train",
         dek="North Korea's first state visit to China in 44 years "
             "closes Thursday: summit Tue, tea with Xi Wed, Tianjin "
             "Thu. Beijing: 'already ended'.",
         why="WHY IT MATTERS: Beijing–Pyongyang axis tightens.",
         src="XINHUA · YONHAP · REUTERS"),
    dict(n=3, place="OFF MAURITANIA", region="AFRICA", field="Migration",
         cert="REPORTED", scene="boat", banner="224 FEARED · 4 CONFIRMED",
         headline="224 feared dead off Mauritania; toll disputed",
         dek="176 survivors reached Nouadhibou; only 4 deaths are "
             "recorded, but 224 are missing after food ran out at "
             "sea — among the year's deadliest crossings.",
         why="WHY IT MATTERS: the Atlantic route's deadliest year.",
         src="IOM · BBC · AFP"),
]

MEDIUMS = [
    dict(n=4, place="GLOBAL", region="GLOBAL", field="Climate",
         cert="OFFICIAL", scene="climate", banner="STRONGEST SINCE 1950",
         headline="WMO: strongest El Niño since 1950",
         dek="Thu outlook peaks +3.6°C into 2027; Nov provisionally "
             "first month above 2°C (Wed).",
         src="WMO · REUTERS · COPERNICUS"),
    dict(n=5, place="SEOUL", region="EAST ASIA", field="Justice",
         cert="OFFICIAL", scene="court", banner="9 YEARS IN ALL",
         headline="Kim Keon Hee's 5-year term upheld",
         dek="Supreme Court finalises 5 years for gifts for favours; "
             "9 years in all with an earlier term.",
         src="SUPREME COURT · REUTERS · AP"),
    dict(n=6, place="KATHMANDU", region="SOUTH ASIA", field="Disaster",
         cert="OFFICIAL", scene="flood", banner="TOLL 5,366",
         headline="Nepal declares 3,915 missing dead",
         dek="Thu declaration lifts the flood toll to 5,366; 1,370 "
             "still missing, 623 newly named are foreigners.",
         src="GOVT · AFP · CNN"),
    dict(n=7, place="WASHINGTON", region="N. AMERICA", field="Tech",
         cert="CONFIRMED", scene="chip", banner="SENATE, THU 15:00 UTC",
         headline="Huang faces Senate on China chips",
         dek="After 12 closed hours Tue, Nvidia's chief testifies "
             "Thu: 'computers are smuggled with our chips.'",
         src="REUTERS · BBC · NPR"),
    dict(n=8, place="NEW DELHI", region="SOUTH ASIA", field="Politics",
         cert="OFFICIAL", scene="parliament", banner="177–65",
         headline="India votes for an 850-seat Lok Sabha",
         dek="Rajya Sabha passes expansion 177–65 Thu; a third of "
             "seats reserved for women.",
         src="RAJYA SABHA · REUTERS"),
    dict(n=9, place="GAZA", region="MIDDLE EAST", field="War",
         cert="CONFIRMED", scene="tents", banner="500 TROOPS · 60 DAYS",
         headline="500 troops to Rafah within 60 days",
         dek="Gen. Jeffers sets the first deployment Thu; Wed storm "
             "flooded 20,000 tents, a 5-year-old drowned.",
         src="REUTERS · AP · AFP"),
    dict(n=10, place="SPACE", region="SPACE", field="Science",
         cert="FORECAST", scene="clipper", banner="20:14 UTC TONIGHT",
         headline="Europa Clipper flies by Earth tonight",
         dek="20:14 UTC, ~3,200 km west of Africa — a slingshot "
             "toward Jupiter, due Apr 2030.",
         src="NASA · JPL"),
    dict(n=11, place="MACKAY", region="OCEANIA", field="Disaster",
         cert="CONFIRMED", scene="quake", banner="M5.3 · 02:21 UTC",
         headline="Quake shakes Mackay, Queensland",
         dek="M5.3 (M4.9 USGS) offshore 12:21 local, 5 km deep; "
             "homes cracked, no tsunami.",
         src="ABC · GEOSCIENCE AUSTRALIA"),
    dict(n=12, place="STRAIT OF HORMUZ", region="MIDDLE EAST", field="War",
         cert="CLAIM", scene="missile", banner="IRGC CLAIM",
         headline="Iran says tanker hit a mine off Hormuz",
         dek="Guards claim a mine strike and a downed US drone Thu; "
             "Brent near $95. Unconfirmed.",
         src="IRGC VIA REUTERS"),
    dict(n=13, place="CALIFORNIA", region="N. AMERICA", field="Weather",
         cert="CONFIRMED", scene="storm", banner="1–2 DEC · 3 DEAD",
         headline="California storm eases; 3 dead (1–2 Dec)",
         dek="10.37 in on Thousand Oaks; rain ended Wed. Thu count: "
             "3 dead, floods, mudslides.",
         src="AP · AFP · NWS"),
]

PINS = [
    (1, 30.5, 50.4), (2, 116.4, 39.9), (3, -17.0, 21.0), (5, 127.0, 37.6),
    (6, 85.3, 27.7), (7, -77.0, 38.9), (8, 77.2, 28.6), (9, 34.4, 31.4),
    (11, 149.2, -21.1), (12, 56.3, 26.6), (13, -118.5, 34.2),
    (10, -20.0, 5.0),
]

MAP_NOTE = "Pin 10 flies by Earth tonight. Pin 4 is global."

BRIEFS = [
    (14, "Beirut (1 Dec): UN finds grounds Israel committed war crimes "
         "and possible crimes against humanity; Hezbollah war crimes "
         "too — OHCHR · AP"),
    (15, "West Bank (2 Dec): Pope Leo XIV calls settler church fires "
         "'racist and anti-Christian'; settlers return Thu, 13 held, "
         "all freed — CNN · Reuters"),
    (16, "Chess: Sindarov leads Gukesh 4.5–2.5; Game 8 played Thu "
         "15:00 CET — FIDE · Chess.com"),
    (17, "Riyadh 01:59: Houthi missile debris injures 4 — SPA · Reuters"),
    (18, "Football (Wed): Haaland's 178th City goal passes Brook's 177 "
         "in a 2–0 win over Leeds — PA · Man City"),
    (19, "Football (Wed): Arsenal 1–1 Brentford; Newcastle 2–1 Man Utd "
         "— PA · Reuters"),
    (20, "Cricket (Wed): Punjab 326/7 in a world-record 582-run "
         "aggregate — ICC · ESPNcricinfo"),
    (21, "Washington (Wed): Senate unanimously passes Epstein Act II "
         "— AP · Reuters"),
    (22, "Washington (Wed): Supreme Court sceptical of state "
         "assault-rifle bans — BBC · AP"),
    (23, "Kuala Lumpur: Muhyiddin acquitted on Thursday — Bernama · AFP"),
    (24, "Markets (Wed): Dow 51,257, +0.63%; gold above $3,700 Thu "
         "— Reuters · CNBC"),
    (25, "Markets: Bitcoin plunges 10–14% to ~$52–53k, a 2-year low, "
         "on a US quantum-encryption warning — Reuters"),
    (26, "Washington: jobless claims 181k, lowest since 1969 — Reuters"),
    (27, "Jerusalem: Bennett's partners defect to Eisenkot; blocs "
         "48 vs Netanyahu's 46 — wire reports"),
    (28, "Cricket: Scorchers win WBBL Super Over thriller in Perth "
         "— CA · ESPNcricinfo"),
    (29, "Cape Town (2 Dec): police confirm 122 bodies in a funeral-"
         "fraud probe; finds began 20 Nov — BBC · SAPS"),
    (30, "Niger State: bandits kill 40+, hundreds missing — wires"),
    (31, "South Kivu (30 Nov): rebels advance; Sange held — Reuters"),
    (32, "London (2 Dec): Parliament bans camera wearables — BBC"),
    (33, "Warsaw: Tusk accuses predecessors over Pegasus — AP"),
    (34, "US air (2 Dec): FAA fault contested; $50.1bn — AP"),
    (35, "Syria eligible for US arms aid — Reuters"),
    (36, "Damascus (2 Dec): general sent to France, Sarin — AFP"),
    (37, "UN marks Day of Persons with Disabilities — UN"),
]

DATE_CHECK = (
    "✗ Sri Lanka '355 dead' is Cyclone Ditwah, Nov–Dec 2025 (final toll "
    "680) — not 2026 news. ✗ Kyiv's 24–25 toll was Wed 2 Dec; Thu's "
    "Obolon strike is story 1. ✗ Kim arrived Beijing 1 Dec — Thu, the "
    "visit ends. ✗ UN Lebanon report 1 Dec; Pope 2 Dec; California "
    "storm 1–2 Dec; Haaland Wed night. ✗ Buffett (96) and Caine (93) "
    "died 1 Dec. ✗ Spain voted 29 Nov. ✗ Alaska 7.5 quake 29–30 Nov. "
    "✗ November's 2.05°C is provisional (Copernicus, Wed), not final."
)
