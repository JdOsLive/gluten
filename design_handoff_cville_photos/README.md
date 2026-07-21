# Handoff: Charlottesville Guide — photo sourcing

## Overview
`Charlottesville Guide.dc.html` is a finished print-ready guide for new UVA Batten MPP students: ~68 place cards in sections (Essentials, Farmers markets, Breakfast/coffee, Eat, Bars/breweries/wineries, Arts, Outdoors, History & day trips, Fitness/wellness). Every card has an empty `<image-slot>` photo placeholder. **Your only task: find one good photo per place, download it into `photos/`, and wire it into the HTML.** Do not redesign anything else.

## About the design file
The HTML is the final deliverable (it prints to PDF), not a prototype to port. It loads three sibling scripts (`support.js`, `doc-page.js`, `image-slot.js`) — keep them next to it and open the file over a local HTTP server (e.g. `python3 -m http.server`), not `file://`.

## Task
1. Create `photos/` next to the HTML.
2. For each slot in the table below, find a representative photo:
   - Best sources, in order: the business's own website (hero/press images), Wikimedia Commons (great for Monticello, Montpelier, Highland, Shenandoah, the Downtown Mall, JPJ, the Paramount, Carter Mountain), the business's public social media.
   - Prefer landscape images ≥ 900px wide; the slot displays at 3:2, cropped with object-fit: cover.
   - Record where each photo came from in `photos/CREDITS.md` (filename, source URL, license if known). Flag any that are copyrighted marketing images so the owner can decide whether to keep them (this is a personal, non-commercial guide).
3. Save each as `photos/<slot-id>.jpg` (or .png). Optionally recompress to ≤ 300 KB each — there are ~68, and the file gets bundled.
4. Wire them in. In `Charlottesville Guide.dc.html`, replace each
   `<image-slot id="XXX" radius="6" placeholder="..."></image-slot>`
   with
   `<img src="photos/XXX.jpg" alt="..." style="width:100%;height:100%;aspect-ratio:3/2;object-fit:cover;border-radius:6px;display:block">`
   (keep the surrounding `<div class="ph" ...>` wrapper unchanged; use the placeholder text as alt). A small script is fine.
5. If no decent photo exists for a place, LEAVE its `<image-slot>` untouched (the owner can drag a photo in by hand) and note it in CREDITS.md.

## Slot table
| slot id | place (search term) | address |
|---|---|---|
| `bodos` | Bodo's Bagels | 1609 University Ave, Charlottesville VA |
| `cakebloom` | Cake Bloom | 120 10th St NW, Charlottesville VA |
| `chaps` | Chaps Ice Cream | 223 E Main St, Charlottesville VA |
| `coucou` | Cou Cou Rachou | 917 Preston Ave Suite B, Charlottesville VA |
| `grit` | Grit Coffee | 19 Elliewood Ave, Charlottesville VA |
| `guajiros` | Guajiros Miami Eatery | 114 10th St NW, Charlottesville VA |
| `mariebette` | MarieBette Cafe & Bakery | 700 Rose Hill Dr, Charlottesville VA |
| `mudhouse` | Mudhouse Coffee | 213 W Main St, Charlottesville VA |
| `shenjoe` | Shenandoah Joe | 945 Preston Ave, Charlottesville VA |
| `citymarket` | Charlottesville City Market (farmers market) | Water St, Charlottesville VA |
| `ixmarket` | Farmers Market at IX Art Park | 522 2nd St SE, Charlottesville VA |
| `asados` | Al Carbon Charcoal Chicken | W Main St, Charlottesville VA |
| `asadowing` | Asado Wing + Taco Co. | 1327 W Main St, Charlottesville VA |
| `bizou` | Bizou restaurant | 119 W Main St, Charlottesville VA |
| `blackcow` | Black Cow Chophouse | 420 W Main St, Charlottesville VA |
| `dairymarket` | Dairy Market food hall | 946 Grady Ave, Charlottesville VA |
| `doma` | Doma Korean Kitchen | W Main St, Charlottesville VA |
| `fig` | Fig Bistro | W Main St, Charlottesville VA |
| `guadalajara` | Guadalajara Mexican restaurant | 805 E Market St, Charlottesville VA |
| `lazeez` | Lazeez Modern Indian Flair | 401 E Main St, Charlottesville VA |
| `luce` | Luce pasta takeout | 110 2nd St NW, Charlottesville VA |
| `marcoluca` | Marco & Luca dumplings | Downtown Mall, Charlottesville VA |
| `maru` | Maru Korean restaurant | 616 W Main St, Charlottesville VA |
| `monalisa` | Mona Lisa Pasta | 921 Millmont St, Charlottesville VA |
| `orzo` | Orzo Kitchen & Wine Bar | 416 W Main St, Charlottesville VA |
| `pinapo` | Pi-Napo Pizzeria | 2115 Jefferson Park Ave, Charlottesville VA |
| `roots` | Roots Natural Kitchen | 1329 W Main St, Charlottesville VA |
| `sticks` | Sticks Kebob Shop | 917 Preston Ave, Charlottesville VA |
| `takeitaway` | Take It Away Sandwich Shop | 115 Elliewood Ave, Charlottesville VA |
| `whiskeyjar` | The Whiskey Jar | 227 W Main St, Charlottesville VA |
| `whitespot` | The White Spot diner | 1407 University Ave, Charlottesville VA |
| `zocalo` | Zocalo restaurant | 118 W Main St, Charlottesville VA |
| `firefly` | Firefly Restaurant & Game Room | 1304 E Market St, Charlottesville VA |
| `kardinal` | Kardinal Hall beer garden | 722 Preston Ave, Charlottesville VA |
| `kingfamily` | King Family Vineyards | 6550 Roseland Farm, Crozet VA |
| `pippinhill` | Pippin Hill Farm & Vineyards | 5022 Plank Rd, North Garden VA |
| `potters` | Potter's Craft Cider | 1350 Arrowhead Valley Rd, Charlottesville VA |
| `southstreet` | South Street Brewery | 106 South St W, Charlottesville VA |
| `starrhill` | Starr Hill Brewery Dairy Market | 946 Grady Ave, Charlottesville VA |
| `threenotchd` | Three Notch'd Brewing | 520 2nd St SE, Charlottesville VA |
| `veritas` | Veritas Vineyard & Winery | 151 Veritas Ln, Afton VA |
| `ixartpark` | IX Art Park murals | 522 2nd St SE, Charlottesville VA |
| `jefferson` | The Jefferson Theater | 110 E Main St, Charlottesville VA |
| `jpj` | John Paul Jones Arena | 295 Massie Rd, Charlottesville VA |
| `paramount` | The Paramount Theater | 215 E Main St, Charlottesville VA |
| `ting` | Ting Pavilion | 700 E Main St, Charlottesville VA |
| `violetcrown` | Violet Crown Cinema | 200 W Main St, Charlottesville VA |
| `bluehole` | Blue Hole Sugar Hollow swimming hole | Sugar Hollow Rd, Crozet VA |
| `chrisgreene` | Chris Greene Lake beach | 4748 Chris Greene Lake Rd, Charlottesville VA |
| `historicwalk` | Charlottesville Downtown Mall / Court Square | Court Square, Charlottesville VA |
| `ohill` | Observatory Hill trails UVA | McCormick Rd, Charlottesville VA |
| `riverview` | Rivanna River / Riverview Park | 298 Riverside Ave, Charlottesville VA |
| `rivannatrail` | Rivanna Trail | Charlottesville VA |
| `saunders` | Saunders-Monticello Trail boardwalk | Kemper Park, Charlottesville VA |
| `carters` | Carter Mountain Orchard | 1435 Carters Mountain Trl, Charlottesville VA |
| `chiles` | Chiles Peach Orchard | 1351 Greenwood Rd, Crozet VA |
| `crozet` | Downtown Crozet Virginia | Crozet VA |
| `montpelier` | James Madison's Montpelier | 11350 Constitution Hwy, Montpelier Station VA |
| `highland` | James Monroe's Highland | 2050 James Monroe Pkwy, Charlottesville VA |
| `monticello` | Monticello (Thomas Jefferson house) | 931 Thomas Jefferson Pkwy, Charlottesville VA |
| `shenandoah` | Shenandoah National Park / Humpback Rocks | Rockfish Gap, Afton VA |
| `integralyoga` | Integral Yoga Natural Foods | 923 Preston Ave, Charlottesville VA |
| `ndstudio` | ND Hair Studio | 2106 Angus Rd, Charlottesville VA |
| `purvelo` | Purvelo cycle studio | 214 W Water St, Charlottesville VA |
| `salutethesun` | Salute the Sun Yoga | 2125 Ivy Square, Charlottesville VA |
| `solidcore` | [solidcore] pilates Stonefield | The Shops at Stonefield, Charlottesville VA |
| `studio108` | Studio 108 hair salon | 108 10th St NW, Charlottesville VA |
| `uvagyms` | UVA Aquatic & Fitness Center | 450 Whitehead Rd, Charlottesville VA |

## Checks when done
- Open the page over HTTP: no broken images, no leftover gray placeholders except ones you intentionally skipped.
- Print preview (Ctrl/Cmd-P): photos should appear on paper, cards shouldn't split across pages (they have break-inside:avoid).

## Files in this bundle
- `Charlottesville Guide.dc.html` — the guide (edit this)
- `support.js`, `doc-page.js`, `image-slot.js` — runtime, do not edit
