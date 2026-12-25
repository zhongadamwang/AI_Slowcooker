/* Process Navigator — neutral default figure set.
 *
 * Plain figures with no organization's context, used until an organization has designed its own set
 * (references/figure-set.md). Item icons follow a few common words in an entity's name.
 */
(function (root) {
  "use strict";

  function person(h, shirt) {
    const { C, rect, circle, path } = h;
    return rect(-12, -38, 9, 38, 4, C.dark) + rect(3, -38, 9, 38, 4, C.dark) +
      rect(-28, -70, 9, 30, 4.5, shirt) + rect(19, -70, 9, 30, 4.5, shirt) +
      path("M-20 -32 Q-22 -76 0 -76 Q22 -76 20 -32 Z", shirt) +
      circle(0, -90, 15, C.skin);
  }

  const PAGE = h => h.path("M-9 -12 h12 l6 6 v18 h-18 Z", h.C.paper, h.stroke(2)) + h.path("M3 -12 v6 h6", "none", h.stroke(2));

  const set = {
    format: "navigator-figure-set",
    version: "1.0",
    name: "Neutral default",
    description: "Plain figures with no organization's context: a person, a building, a counter, a worker at a table, and a box.",
    figures: {
      person: h => person(h, h.C.actor),
      team(h) {
        const { C, rect, path } = h;
        let body = rect(-40, -90, 80, 90, 4, C.team) + path("M-46 -88 L0 -116 L46 -88 Z", C.dark);
        [-22, 0, 22].forEach(x => { body += rect(x - 8, -76, 16, 18, 2, C.glass); });
        return body + rect(-10, -34, 20, 34, 2, C.dark);
      },
      boundary(h) {
        const { C, rect, circle, path } = h;
        return rect(-46, -44, 92, 10, 4, C.dark) + rect(-42, -34, 84, 34, 3, C.desk) +
          path("M-10 -44 a10 10 0 0 1 20 0 Z", C.paper, h.stroke(2)) + circle(0, -56, 2.5, C.dark);
      },
      control(h) {
        const { C, rect, circle } = h;
        return person(h, C.worker) + rect(-38, -42, 76, 9, 3, C.dark) + rect(-34, -33, 6, 33, 0, C.dark) +
          rect(28, -33, 6, 33, 0, C.dark) + circle(0, -57, 7, C.paper) + circle(0, -57, 3, C.worker);
      },
      entity(h, icon) {
        const { C, rect, group } = h;
        return rect(-27, -70, 54, 70, 5, C.entity) + rect(-20, -44, 40, 14, 3, C.paper, ' opacity=".45"') +
          group("translate(0 -84)", icon);
      },
    },
    icons: {
      document: h => PAGE(h) + h.path("M-5 -1 h10 M-5 4 h10 M-5 -6 h5", "none", h.stroke(2)),
      list: h => PAGE(h) + h.path("M-6 -5 h2 M-6 1 h2 M-6 7 h2 M0 -5 h5 M0 1 h5 M0 7 h5", "none", h.stroke(1.8)),
      report: h => PAGE(h) + h.rect(-5, 1, 3, 7, 0, h.C.dark) + h.rect(-1, -3, 3, 11, 0, h.C.dark) + h.rect(3, 3, 3, 5, 0, h.C.dark),
      folder: h => h.path("M-12 -9 h8 l3 3 h13 v15 h-24 Z", h.C.paper, h.stroke(2)) + h.path("M-12 -3 h24", "none", h.stroke(2)),
    },
    defaultIcon: "document",
    entityIcons: {},
    iconRules: [
      ["report", "\\b(report|analysis|summary)\\b"],
      ["list", "\\b(list|schedule|register|registry|inventory|plan)\\b"],
      ["folder", "\\b(record|folder|archive|file)\\b"],
    ],
  };

  if (typeof module !== "undefined" && module.exports) module.exports = set;
  else root.NavigatorFigureSet = set;
})(typeof window !== "undefined" ? window : globalThis);
