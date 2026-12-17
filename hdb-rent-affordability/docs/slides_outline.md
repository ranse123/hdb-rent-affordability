# Slide outline

About 12 slides for a 7-8 minute talk plus the live demo. Charts are in `figures/`.

---

### 1. Title
**Rent Check SG: Can a young renter afford to live here?**
Team name, members, datathon name, date.

### 2. Problem understanding
- Rents rose sharply after COVID. **58,698** HDB flats were being rented out as at 31 Mar 2026.
- URA private rents: **+1.9% in 2025**, **+1.3% in Q3 2026**.
- Our angle: not "how much did rent go up" but **"who can still afford it?"**
- Target user: a **25-29 year old** starting out, who needs to rent.
- Question: *Where can they rent without spending more than 30% of take-home pay?*

### 3. Dataset selection
Table with three groups:
- **Rent:** HDB rental approvals 2021+ (block level), HDB median rent by town 2005+, URA condo rents by project (2025 Q4), URA rental index
- **Income:** MOM wages 2025 Table 3 (by age, our main input), Table 4 (percentiles), SingStat income bands by age 2010-2025
- **Location:** LTA MRT exits, NUS HDB3D block coordinates, HDB property info

Why: official sources, age-specific income, block-level rents.

### 4. Data exploration and cleaning
- MOM Excel was formatted for printing: rebuilt headers, tagged job groups, `s` → missing
- HDB median file: `na` / `-` → missing, **not filled in**
- Removed **0.27%** extreme rents (3×IQR per flat type and year); kept duplicates (probably different units)
- Standardised flat types across datasets (`4-ROOM` vs `4-RM`)
- Geocoding: **88%** exact block match, rest from nearest block on the same street
- Visual: small flow diagram raw → clean → analysis → dashboard

### 5. Our affordability measure
- Gross → take-home (×0.8 CPF) → 30% = rent budget
- Median 25-29 wage **$4,030 → $3,224 → $967/month**
- Room rent = flat rent ÷ bedrooms (no official data)
- Cross-check: SingStat median for 25-29 is $4,250, close to MOM

### 6. Finding 1: Rents jumped and stayed high
- Chart: `01_rent_trend_by_flat_type.png`
- Median HDB rent $2,100 (2021) → $3,200 (2025), **+52%**; plateaued since 2024 but not falling

### 7. Finding 2: Even a room is over budget everywhere
- Chart: `04_room_affordability_by_town.png`
- Room = **33% (Bukit Panjang) to 50% (Central)** of take-home; **0 of 27 towns** under 30%
- Whole 3-room alone: 78% to over 100%; shared by two: 39-51% each

### 8. Finding 3: Only a minority can afford it
- Chart: `05_share_can_afford_room.png`
- **16-46%** of 25-29s earn enough for a room within the 30% rule
- Job examples: software developer ($6,400) can afford 26 towns; nurse ($4,340) 0; shop assistant ($2,657) 0

### 9. Finding 4: Rent has outrun young pay
- Chart: `06_rent_vs_income_index.png`
- 2010-2025: HDB rent **+79%**, private **+54%**, income 25-29 **+55%**
- Room-to-pay ratio: ~24% (2017-20) → ~33-34% (2023-25)

### 10. Finding 5: MRT and private
- Charts: `07_mrt_premium.png`, `08_private_vs_hdb.png`
- < 400 m from MRT = **+6.3%** rent (same town, flat type, quarter), about $78/month on a room
- OCR condo room ≈ $1,500 (47%), 1-bed ≈ $2,300 (71%)

### 11. Recommendations
- **Renters:** look north/west (Bukit Panjang, CCK, Woodlands, Sembawang, Punggol, Sengkang); 400-800 m from MRT saves ~3%
- **Policy:** more rental options for young singles; publish official room rent statistics
- **Employers:** housing allowance or flexible work for staff in lower-paid roles

### 12. LIVE DEMO (compulsory)
Run `streamlit run app.py` before going on stage. Suggested 2-minute demo script:
1. Default view: median 25-29 income → **0 / 27 towns** within budget for a room
2. Switch income to **"A specific job" → Software developer**: almost every town turns blue
3. Switch to **Shop sales assistant**: everything orange again → the gap depends on the job
4. Change arrangement to **"Share a whole flat with 1 person"**, flat type 3-room
5. **Map tab**: pick a town, tick "Only rooms within budget"
6. **Trends tab**: rent vs income chart
7. **Private condos tab**: move the unit size slider

Backup: screenshots of each tab in case the Wi-Fi or laptop fails.

### 13. Limitations and future work
**Limitations:** estimated room rent; HDB data is whole-flat only; MOM medians not weighted by headcount; straight-line MRT distance; 2019 block coordinates; assumed condo sizes.

**Future work:**
- Real commute time with OneMap routing
- Supply pipeline (BTO and condo completions)
- Real room rent data
- Live API refresh instead of cached CSVs
- Full URA condo rent history

### 14. Thank you / Q&A
GitHub or Drive link + QR code.
