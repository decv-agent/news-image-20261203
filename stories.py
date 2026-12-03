# stories.py — verified story set for Thursday 3 December 2026 (v3).
# v3 late sweep (4 Dec): Clipper outcome, chess Game 8, Huang hearing,
# Thu market close, Kyiv Thu toll 5 / Wed at least 24, Haiti Carrefour,
# Sudan famine (Wed), EU Russian visas. Each checked against two
# wires. Leaders' errors not repeated: no 2025 Sri Lanka toll, no
# "224 dead" as confirmed, Nepal total 5,366 not 3,915.

KICKER = ("Ukraine counts 24 dead, Kyiv hit again Thu · Kim ends Beijing "
          "visit · November past 2°C · Clipper slingshots past Earth")

STATS = [
    ("24+5", "dead Wed+Thu\nin Ukraine"),
    ("224", "feared dead off\nMauritania"),
    ("2.05°C", "November above\npre-industrial"),
    ("19m", "acutely hungry\nin Sudan"),
    ("850", "seats in India's\nnew Lok Sabha"),
    ("−11%", "Bitcoin Thu to\n~$53k, 2-yr low"),
]

TIMELINE = [
    ("01:59", "Houthi debris hurts 4, Riyadh"),
    ("02:21", "M5.3 off Mackay"),
    ("MORNING", "Kyiv mall hit; Nepal declares"),
    ("MIDDAY", "Kim ends visit; India 177–65"),
    ("15:00", "Huang grilled"),
    ("20:14", "Clipper slingshots"),
]

HEROES = [
    dict(n=1, place="KYIV", region="EUROPE", field="War", cert="CONFIRMED",
         scene="kyiv", banner="24 WED · 5 THU",
         headline="Ukraine counts 24 dead; Kyiv hit again",
         dek="Wed strikes kill at least 24 (BBC 25), 90+ hurt. Thu: "
             "Oasis mall struck, 5 dead in Kyiv.",
         why="WHY IT MATTERS: a third straight day of strikes.",
         src="REUTERS · AP · BBC"),
    dict(n=2, place="BEIJING", region="EAST ASIA", field="Diplomacy",
         cert="CONFIRMED", scene="kim", banner="FIRST SINCE 1982",
         headline="Kim ends Beijing visit, heads home by train",
         dek="North Korea's first state visit to China in 44 years "
             "closes Thursday: summit Tue, tea with Xi Wed, Tianjin "
             "Thu. Beijing: 'already ended'.",
         why="WHY IT MATTERS: Beijing–Pyongyang axis tightens.",
         src="XINHUA · YONHAP · REUTERS"),
    dict(n=3, place="GLOBAL", region="GLOBAL", field="Climate",
         cert="OFFICIAL", scene="climate", banner="+2.05°C · NOV",
         headline="November past 2°C; El Niño strongest since 1950",
         dek="Copernicus (provisional): November 2.05°C above 1850–1900. "
             "WMO Thu: El Niño peaks +3.6°C into 2027.",
         why="WHY IT MATTERS: a month, not the Paris long-term average.",
         src="COPERNICUS · WMO · BBC"),
]

MEDIUMS = [
    dict(n=4, place="OFF MAURITANIA", region="AFRICA", field="Migration",
         cert="REPORTED", scene="boat", banner="224 FEARED · 4 RECORDED",
         headline="224 feared dead off Mauritania",
         dek="395 aboard (Bargny); 176 reached Nouadhibou (IOM). "
             "Food ran out at sea; toll disputed.",
         src="IOM · BBC · AFP"),
    dict(n=5, place="KATHMANDU", region="SOUTH ASIA", field="Disaster",
         cert="OFFICIAL", scene="flood", banner="TOLL 5,366",
         headline="Nepal declares 3,915 missing dead",
         dek="Thu declaration lifts toll to 5,366; 1,370 still "
             "missing, 623 foreigners.",
         src="GOVT · AFP · CNN"),
    dict(n=6, place="WASHINGTON", region="N. AMERICA", field="Tech",
         cert="CONFIRMED", scene="chip", banner="3-HOUR GRILLING",
         headline="Senators grill Huang; he admits smuggling",
         dek="Thu: 'computers are smuggled with our chips.' Denies "
             "lying; board probe floated.",
         src="REUTERS · AP"),
    dict(n=7, place="NEW DELHI", region="SOUTH ASIA", field="Politics",
         cert="OFFICIAL", scene="parliament", banner="177–65",
         headline="India votes for an 850-seat Lok Sabha",
         dek="Rajya Sabha passes expansion 177–65 Thu; third of "
             "seats for women.",
         src="RAJYA SABHA · REUTERS"),
    dict(n=8, place="GAZA", region="MIDDLE EAST", field="War",
         cert="CONFIRMED", scene="tents", banner="20,000 TENTS · 500 TROOPS",
         headline="Storm floods Gaza tents; troops due",
         dek="20,000+ tents flooded; boy, 5, drowned. 500 troops "
             "to Rafah in 60 days.",
         src="REUTERS · AP · AFP"),
    dict(n=9, place="CARREFOUR", region="LATIN AM.", field="Security",
         cert="CONFIRMED", scene="haiti", banner="CARREFOUR TAKEN",
         headline="Salvadoran troops seize Haiti gang ground",
         dek="Sea assault secures power plant, Coast Guard HQ Thu; "
             "2,500 troops deployed.",
         src="REUTERS · AP"),
    dict(n=10, place="SUDAN", region="AFRICA", field="Hunger",
         cert="OFFICIAL", scene="sudan", banner="19M HUNGRY (WED)",
         headline="UN: famine signs 'flashing red'",
         dek="Wed: 19m+ acutely hungry in Sudan; $2.8bn appeal. "
             "Somalia, S. Sudan at risk.",
         src="UN · AP"),
    dict(n=11, place="SPACE", region="SPACE", field="Science",
         cert="CONFIRMED", scene="clipper", banner="20:14 UTC · DONE",
         headline="Clipper slingshots past Earth to Jupiter",
         dek="Thu 20:14 UTC, 3,200 km west of Africa. Jupiter "
             "orbit due Apr 2030.",
         src="NASA · AP"),
    dict(n=12, place="SEOUL", region="EAST ASIA", field="Justice",
         cert="OFFICIAL", scene="court", banner="9 YEARS IN ALL",
         headline="Kim Keon Hee's 5-year term upheld",
         dek="Supreme Court finalises 5 years for gifts for favours; "
             "9 years in all.",
         src="SUPREME COURT · REUTERS · AP"),
    dict(n=13, place="MACKAY", region="OCEANIA", field="Disaster",
         cert="CONFIRMED", scene="quake", banner="M5.3 · 02:21 UTC",
         headline="Quake shakes Mackay, Queensland",
         dek="M5.3 (M4.9 USGS) offshore 12:21 local, 5 km deep; "
             "homes cracked, no tsunami.",
         src="ABC · GEOSCIENCE AUSTRALIA"),
]

PINS = [
    (1, 30.5, 50.4), (2, 116.4, 39.9), (4, -17.0, 21.0), (5, 85.3, 27.7),
    (6, -77.0, 38.9), (7, 77.2, 28.6), (8, 34.4, 31.4), (9, -72.4, 18.5),
    (10, 30.0, 15.0), (12, 127.0, 37.6), (13, 149.2, -21.1),
    (11, -20.0, 5.0),
]

MAP_NOTE = "Pin 11 slingshot past Earth Thu. Pin 3 is global."

BRIEFS = [
    (14, "Riyadh 01:59: Houthi missile debris injures 4 — SPA · Reuters"),
    (15, "Hormuz Thu: IRGC claims tanker hit a mine, US drone downed; "
         "Brent ~$95. Unconfirmed — Reuters"),
    (16, "Brussels Thu: EU tightens Russian visas 'to the minimum' "
         "— Reuters"),
    (17, "Chess Thu: Game 8 drawn in 41 moves; Sindarov leads Gukesh "
         "5–3, six games left — Chess.com · FIDE"),
    (18, "Washington Thu: jobless claims 181k, lowest since 1969 "
         "— Reuters · AP"),
    (19, "Markets Thu close: Dow −272, S&P −0.3%, Nasdaq +0.1%; "
         "Nvidia −2% — wires"),
    (20, "Beirut (1 Dec): UN finds grounds Israel committed war crimes; "
         "Hezbollah war crimes too — OHCHR · AP"),
    (21, "West Bank (2 Dec): Pope Leo XIV calls settler church fires "
         "'racist and anti-Christian' — CNN · Reuters"),
    (22, "Washington (Wed): Senate unanimously passes Epstein Act II "
         "— AP · Reuters"),
    (23, "Washington (Wed): Supreme Court sceptical of state "
         "assault-rifle bans — Reuters · AP"),
    (24, "Kuala Lumpur Thu: Muhyiddin acquitted — Bernama · AFP"),
    (25, "California (1–2 Dec): storm eases; 3 dead, 10.37 in on "
         "Thousand Oaks — AP · NWS"),
    (26, "Football (Wed): Haaland's 178th City goal passes Brook's 177 "
         "in a 2–0 win over Leeds — PA"),
    (27, "Cricket (Wed): Punjab 326/7 in a world-record 582-run "
         "aggregate — ICC · ESPNcricinfo"),
    (28, "Jerusalem: Eisenkot bloc 48 seats vs Netanyahu's 46 — wires"),
    (29, "Niger State: bandits kill 40+, hundreds missing — Reuters"),
    (30, "Cape Town (2 Dec): police confirm 122 bodies in a funeral-"
         "fraud probe — BBC · SAPS"),
    (31, "Hasina: no 16 Dec flight; will return 'by any means' "
         "— Reuters · AP"),
    (32, "South Kivu: rebels hold Sange; 6,000 fled — Reuters"),
    (33, "London (2 Dec): Parliament bans camera wearables — BBC"),
    (34, "Warsaw: Tusk accuses predecessors over Pegasus — AP"),
    (35, "Syria eligible for US arms aid — Reuters"),
    (36, "US air (2 Dec): FAA fault contested; $50.1bn — AP"),
    (37, "UN marks Day of Persons with Disabilities Thu — UN"),
]

DATE_CHECK = (
    "✗ Sri Lanka '355 dead' is Cyclone Ditwah, Nov–Dec 2025 (final toll "
    "680) — not 2026 news. ✗ Ukraine's 24–25 toll was Wed 2 Dec, "
    "counted Thu; Thu's own toll is 5 (story 1). ✗ Kim arrived Beijing "
    "1 Dec — Thu, the visit ends. ✗ Famine warning Wed 2 Dec (story "
    "10). ✗ UN Lebanon 1 Dec; Pope 2 Dec; California 1–2 Dec; Haaland "
    "Wed. ✗ Buffett (96) and Caine (93) died 1 Dec. ✗ November's "
    "2.05°C is provisional (Copernicus)."
)
