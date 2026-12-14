# ChatSyncs Flow Improvement Log & Style Preferences

> **Auto-Maintained Living Document**  
> Every time the user tests a flow and shares improvements, append them here with status (`Proposed`, `Approved`, `Implemented`). All future flows and edits MUST follow the **Design & Copy Preferences** below.

---

## 1. User Working Style & Design Preferences (Permanent Rules)
1. **Simple, Everyday English:** Avoid technical/marketing jargon (e.g., use *"Leather Seat Covers"* instead of *"Cabin Upholstery Protection"*, *"self-healing film"* instead of *"High-Elastomer TPU"*).
2. **Visuals Over Text Walls:** When a node has dense specs or pricing tiers (like `N3431` PPF details or `N371` seat covers), replace long bullet lists with a **clean table/product image** + a short 2–3 line WhatsApp caption.
3. **No ASCII Box Borders or Divider Lines:** Never use `╔═══╗` or `───────────────` divider lines in WhatsApp messages — they look robotic and non-human on mobile screens.
4. **Carry Context Everywhere:** Once the user enters `{{car_model}}` (e.g., `Ford Mustang`), carry that exact name into every downstream question (`N213`, `N34xx`, `N483`) instead of generic labels like *"your luxury SUV"*.
5. **Smart Model Classification + 1-Retry Guard:** Auto-map valid car names (including Sports/Performance cars like Ford Mustang) to their pricing tier without asking redundant segment questions. If input is invalid/vague (`black car`, `tr`, `bw`), ask **once** for a proper car model; if still invalid, fall back to segment buttons.
6. **Zero-Clutter Confirmation Cards:** Do not echo the customer's own phone number, internal passcodes (`SD-KGH-1215`), raw long calendar URLs, or redundant *"reply with your car model/reg"* prompts on the final booking confirmation.
7. **Clean Unbranded Images & Independent Studio Identity:** Never put `"Sri Dazzling Detailers"` text inside generated images, and **never** reference `CarzSpa` anywhere in the project (Sri Dazzling Detailers is an independent studio).

---

## 2. Test Run #1 Feedback (`2026-12-08`)

### Path A: `N1 → N3 → N21 → N20 → N213` (Vehicle Capture & Age)
| ID | Node(s) | Feedback | Proposed Solution | Status |
|---|---|---|---|---|
| **IMP-01** | `N21` → `N20` | Typing `Ford Mustang` still asks `N20` segment (`Hatch/Sedan`, `Mid-SUV`, `Luxury/Full SUV`), and has no Sports/Coupe option. | Added `Open AI` node (`N215`) between `N21` and `N20` to auto-classify valid car models (`Ford Mustang` → `Sports / Luxury SUV`, skipping `N20`) and ask once on invalid inputs (`black car`, `tr`) before falling back to `N20` (`Sports / Luxury SUV` button). | `Implemented` |
| **IMP-02** | `N213` (and `N211`/`N212`) | Says *"Is your luxury SUV brand new..."* instead of carrying `Ford Mustang`. | Updated `N211`–`N213` to carry `{{car_model}}`: *"Is your {{car_model}} brand new from the showroom, or has it been driven for 6+ months?"* | `Implemented` |

### Path B: `N3431 → N371` (PPF Table Image & Seat Covers)
| ID | Node(s) | Feedback | Proposed Solution | Status |
|---|---|---|---|---|
| **IMP-03** | `N3411`–`N3432` (All PPF segments) | `🛡️ TPU PPF` had too much text; looks clumsy. Needs a clean table image + concise text across all segments. | Generated `chatsyncs/media/tpu_ppf_luxury_sports_table.svg`, set `headerType: "image"`, and applied **Option A** concise copy across all 6 PPF nodes (`N3411`–`N3432`). | `Implemented` |
| **IMP-04** | `N371` | 1) Simplify English for *"🛋️ CABIN UPHOLSTERY PROTECTION"*. 2) Add an image for the seat covers recommendation. | Generated `chatsyncs/media/custom_seat_covers_card.svg`, set `headerType: "image"`, Header `Custom Seat Covers`, and applied **Option A** simple English copy. | `Implemented` |

### Path C: `N40` (Booking CTAs)
| ID | Node(s) | Feedback | Proposed Solution | Status |
|---|---|---|---|---|
| **IMP-05** | `N40` | Optimize appointment booking CTAs / suggestions. | Applied **Option A**: `[Tomorrow]`, `[This Weekend]`, `[Pick Another Day]`. | `Implemented` |

### Path D: `N483` (and `N481–N486` Reservation Confirmation Card)
| ID | Node(s) | Feedback | Proposed Solution | Status |
|---|---|---|---|---|
| **IMP-06** | `N481–N486` | 1) Remove `╔═══╗` ASCII box. 2) Remove customer phone contact line. 3) Remove `*Studio Passcode:* 🎫 *SD-KGH-1215*`. 4) Clean/shorten Add to Calendar link without junk text. 5) Remove *"Please reply with your car model/reg..."*. | Applied **Option A (Minimalist Premium)** across `N481`–`N486` with `{{car_model}}`, clean Google Maps & Calendar links, and zero clutter. | `Implemented` |

---

## 3. Test Run #2 Feedback (`2026-12-09`)

### Path: `N1 → N3 → N21 → N215 → N20 → N212 → N3421 → N3020 → N82 → N83`
| ID | Node(s) | Feedback | Solution Applied | Status |
|---|---|---|---|---|
| **IMP-07** | `N3020`, `N372` | Remove `───────────────` divider lines — doesn't look like a human chatting. | Removed all `───` divider lines across the flow (`N3020`, `N372`) and rewrote with natural chat copy. | `Implemented` |
| **IMP-08** | `N3020`, `N82` | Show comparison of PPF vs Ceramic (`N3020`) and 9H vs 10H (`N82`) in image table format. | Set `headerType: "image"` on `N3020` and `N82`; generated photorealistic `ceramic_graphene_tiers.jpg` for `N82` (`N3020` uses simulator comparison card; AI image hit 5h quota). | `Implemented` |
| **IMP-09** | `N83`, `N89` | Upsell description (`Interior Steam Spa +₹2,499`) didn't match CTA (`Yes, Add Front PPF`). | Updated `N89` button to `Add Steam (+₹2,499)` (19 chars) bound to `Steam Detailing Spa (+₹2,499)` (`79552`). | `Implemented` |
| **IMP-10** | `N3411`–`N3432`, `N371` | SVG image colors looked unrealistic — generate realistic studio images instead. | Replaced SVGs with photorealistic `chatsyncs/media/tpu_ppf_table.jpg` and `chatsyncs/media/custom_seat_covers.jpg` and wired them into the simulator. | `Implemented` |
| **IMP-11** | Project-wide + Images | Do not include `Sri Dazzling Detailers` name in images, and remove all `CarzSpa` references across the project. | Removed `CarzSpa` from 40 active files (`chatsyncs/`, `docs/`, `prototypes/`, `README.md`). Locked Design System in `chatsyncs/media/DESIGN_SYSTEM.md` & `media_manifest.json`. Regenerating unbranded images pending 5h `image-generator` quota reset (~17:55 IST). | `Text Done / Images Pending Quota` |
| **IMP-12** | All nodes & `eval_production_strict.py` | Make validation tight for production, enforce KB pricing, align all CTAs/headers, wire `N93` upsell (Option 1), and enable images on all upsells/comparisons. | Fixed `N3` duplicate text, `N83` header & `₹1,999` KB price, `N3022`/`N61`/`N950`/`N55`/`N56` CustomField hydration, retired `N90`–`N92` (wired `N228` $\rightarrow$ `N93` $\rightarrow$ `N40`), set `headerType="image"` on all 16 suggestion/upsell/comparison nodes, and built `chatsyncs/scripts/eval_production_strict.py` (checks 687+ booking paths). | `Implemented` |
