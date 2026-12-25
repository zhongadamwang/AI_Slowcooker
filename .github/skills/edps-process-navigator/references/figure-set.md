# Figure Set — Contract and How to Design One

A figure set holds one organization's figures and item icons. It is designed for that organization from its own context and model, kept with its org model, and built into the navigator page. Everything else the page draws (the badges an item travels in, message tokens, the **new** badge, the step-inside sign, colour tokens) comes from `assets/figure-core.js` and is the same for every organization.

Until an organization has its own set, the page uses the neutral default, [`assets/default-figure-set.js`](../assets/default-figure-set.js).

## Where It Lives

`OrgDocument/orgModel/navigator-figure-set.js`, beside `hierarchy-index.json`. It is a single file rather than a folder, because the orgModel's folders are model folders.

## The File

A JavaScript file that works in a browser and under Node.js:

```js
(function (root) {
  "use strict";
  const set = {
    format: "navigator-figure-set",
    version: "1.0",
    name: "Parcel delivery",                       // shown on the figure sheet
    description: "Couriers, a depot, a loading dock, sorters and parcels.",
    figures: {
      person:   h => "...",                        // an actor who is a person
      team:     h => "...",                        // an actor that is the parent process calling down
      boundary: h => "...",                        // where requests enter: a desk, a counter, a device
      control:  h => "...",                        // a worker doing one job
      entity:   (h, icon) => "..." ,               // what is read and written; draw `icon` on or above it
    },
    icons: {                                       // item icons, named by the set
      parcel: h => "...",
      form:   h => "...",
    },
    defaultIcon: "form",                           // for an entity no entry or rule matches
    entityIcons: { "Shipment": "parcel", "Delivery Note": "form" },   // one entry per entity in the model
    iconRules: [["parcel", "\\b(parcel|package|shipment)\\b"]],     // optional: entities added later
    tokens: { light: { entity: "#9AD3F5" }, dark: {} },              // optional colour overrides
  };
  if (typeof module !== "undefined" && module.exports) module.exports = set;
  else root.NavigatorFigureSet = set;
})(typeof window !== "undefined" ? window : globalThis);
```

Every drawing function receives `h`, the helpers from the core, and returns SVG markup as a string:

| Helper | Draws |
|---|---|
| `h.rect(x, y, w, h, rx, fill, extra)` | A rectangle; `extra` is more attribute text, such as `' opacity=".4"'` |
| `h.circle(cx, cy, r, fill, extra)` | A circle |
| `h.path(d, fill, extra)` | A path |
| `h.stroke(width, colour)` | Attribute text for a rounded outline, dark by default |
| `h.group(transform, body)` | A group |
| `h.text(x, y, size, fill, body)` | Centred bold text |
| `h.C.<token>` | A colour: `actor`, `team`, `desk`, `worker`, `entity`, `skin`, `dark`, `glass`, `paper`, `panel`, `ink`, `input`, `deliv`, `onDeliv` |

## Rules

`scripts/check_figures.py` checks all of these:

1. **All five figures**: `person`, `team`, `boundary`, `control`, `entity`.
2. **Colours from tokens only**: write `h.C.<token>`, never a colour value. The page's light and dark themes then both apply; `tokens` changes a token's value for this organization.
3. **Figures stand on the floor**: drawn upward from (0, 0), within x −48 to 48 and y −130 to 0.
4. **Icons fit a 24-unit square** around (0, 0), and no two icons look the same.
5. **Every `entityIcons` entry and rule names an icon the set draws.**
6. **Every entity in the model is listed** in `entityIcons` (with `--strict`; without it, unlisted entities are warnings).

## How to Design a Set for an Organization

1. **Read the organization.** Read `OrgDocument/orgModel/hierarchy-index.json`, each process's `main.md` and `collaboration.md` (participants and their stereotypes), the `domain-model.md` files ("What it is" for each class) and the organization's own `domain-model.md`. Note what the organization does, who its people are, what its boundaries are (counters, portals, devices, APIs), what its controls do, and what its entities are.
2. **Choose one setting** that fits the work: a workshop, a depot, a clinic, an office. Let the figures belong to it: a counter or a loading dock as the boundary, a worker at the station that fits the job as the control, a cabinet, a shelf or a crate as the entity. Keep the style flat and seen from the side, with bold shapes that read on a projector.
3. **Choose 4 to 10 item icons** for the kinds of things the entities are: forms, parcels, reports, plans, records. List every entity of the model in `entityIcons`, and add `iconRules` for entities likely to be added later.
4. **Write the file** to `OrgDocument/orgModel/navigator-figure-set.js` and check it:

   ```bash
   python3 .github/skills/edps-process-navigator/scripts/check_figures.py \
       OrgDocument/orgModel/navigator-figure-set.js --orgmodel OrgDocument/orgModel --strict
   ```

5. **Show the owner the figure sheet** and change the set until they accept it:

   ```bash
   python3 .github/skills/edps-process-navigator/scripts/build_figure_sheet.py \
       --figures OrgDocument/orgModel/navigator-figure-set.js --orgmodel OrgDocument/orgModel --out "<folder>/figure-sheet.html"
   ```

## When the Model Changes

Run `check_figures.py --orgmodel` after the model gains participants or entities. Each entity it reports as "not listed" gets an `entityIcons` entry, and a new kind of thing gets a new icon. If the organization's work has changed a lot, design the set again.
