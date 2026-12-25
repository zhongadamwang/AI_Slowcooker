/* Process Navigator figure set for this organization: an AI-assisted skill development team.
 *
 * Designed from the org model with edps-process-navigator (references/figure-set.md): the Developer and the
 * Project Owner are people; a parent skill group calling down is a small office; the AI Assistant and outside
 * APIs are a front desk with a chat screen; each skill is a worker in a hard hat at a workbench; each entity is
 * a filing cabinet with its item on top. Item icons fit the organization's artefacts: lists, reports, model
 * diagrams, pages, folders, skills, tickets and documents. Regenerate this file when the model gains
 * participants or entities the set does not cover (check_figures.py --orgmodel lists them).
 */
(function (root) {
  "use strict";

  function personBody(h, shirt) {
    const { C, rect, circle, path } = h;
    return rect(-12, -38, 9, 38, 4, C.dark) + rect(3, -38, 9, 38, 4, C.dark) +
      rect(-29, -70, 9, 32, 4.5, shirt) + rect(20, -70, 9, 32, 4.5, shirt) +
      circle(-24.5, -37, 4.5, C.skin) + circle(24.5, -37, 4.5, C.skin) +
      path("M-21 -32 Q-23 -76 0 -76 Q23 -76 21 -32 Z", shirt) +
      rect(-3, -76, 6, 10, 2, C.skin) +
      circle(0, -90, 15, C.skin) +
      circle(-5, -91, 1.8, C.dark) + circle(5, -91, 1.8, C.dark) +
      path("M-4 -84 Q0 -81 4 -84", "none", ` stroke="${C.dark}" stroke-width="1.8" stroke-linecap="round"`);
  }

  function gear(h, cx, cy, rad, fill, hole) {
    let teeth = "";
    for (let a = 0; a < 8; a++) teeth += h.rect(-2.2, -rad - 3.5, 4.4, 6, 1, fill, ` transform="rotate(${a * 45})"`);
    return h.group(`translate(${cx} ${cy})`, teeth + h.circle(0, 0, rad, fill) + h.circle(0, 0, rad / 2.4, hole));
  }

  const PAGE = h => h.path("M-9 -12 h12 l6 6 v18 h-18 Z", h.C.paper, h.stroke(2)) + h.path("M3 -12 v6 h6", "none", h.stroke(2));

  const set = {
    format: "navigator-figure-set",
    version: "1.0",
    name: "AI-assisted skill development",
    description: "People, a skill-group office, the AI Assistant's front desk, skill workers at workbenches, and filing cabinets for project and model artefacts.",
    figures: {
      person: h => personBody(h, h.C.actor) +
        h.path("M-15 -92 Q-15 -108 0 -108 Q15 -108 15 -92 Q8 -99 -15 -92 Z", h.C.dark),
      team(h) {
        const { C, rect, circle, path } = h;
        let body = rect(-40, -94, 80, 94, 6, C.team) + path("M-46 -92 L0 -122 L46 -92 Z", C.dark) +
          rect(-14, -116, 28, 10, 3, C.paper) + rect(-10, -112.5, 20, 3, 1.5, C.dark);
        [-22, 0, 22].forEach(x => {
          body += rect(x - 9, -82, 18, 22, 3, C.glass) + circle(x, -72, 5, C.skin) + rect(x - 6.5, -66, 13, 6, 2.5, C.dark);
        });
        return body + rect(-11, -36, 22, 36, 3, C.dark) + circle(6, -18, 1.8, C.team) + rect(-40, -48, 80, 5, 0, C.dark, ' opacity=".25"');
      },
      boundary(h) {
        const { C, rect, circle, path } = h;
        return rect(-28, -96, 56, 38, 6, C.dark) + rect(-24, -92, 48, 30, 4, C.glass) +
          path("M-12 -86 h22 a4 4 0 0 1 4 4 v8 a4 4 0 0 1 -4 4 h-12 l-7 6 v-6 h-3 a4 4 0 0 1 -4 -4 v-8 a4 4 0 0 1 4 -4 Z", C.desk) +
          circle(-5, -78, 1.6, C.paper) + circle(0, -78, 1.6, C.paper) + circle(5, -78, 1.6, C.paper) +
          rect(-4, -58, 8, 12, 0, C.dark) + rect(-14, -48, 28, 4, 2, C.dark) +
          rect(-46, -44, 92, 10, 4, C.dark) + rect(-42, -34, 84, 34, 3, C.desk) +
          rect(-30, -26, 24, 4, 2, C.paper, ' opacity=".6"');
      },
      control(h) {
        const { C, rect, path } = h;
        return personBody(h, C.worker) +
          path("M-17 -94 Q-16 -114 0 -114 Q16 -114 17 -94 Z", C.team) + rect(-22, -97, 44, 6, 3, C.team) +
          rect(-38, -42, 76, 9, 3, C.dark) + rect(-34, -33, 6, 33, 0, C.dark) + rect(28, -33, 6, 33, 0, C.dark) +
          gear(h, 0, -57, 7.5, C.paper, C.worker);
      },
      entity(h, icon) {
        const { C, rect, group } = h;
        let body = rect(-27, -80, 54, 80, 5, C.entity);
        [-75, -50, -25].forEach(y => {
          body += rect(-22, y, 44, 21, 3, C.paper, ' opacity=".35"') + rect(-7, y + 8.5, 14, 4, 2, C.dark);
        });
        return body + group("translate(12 -94)", icon);
      },
    },
    icons: {
      document: h => PAGE(h) + h.path("M-5 -1 h10 M-5 4 h10 M-5 -6 h5", "none", h.stroke(2)),
      report: h => PAGE(h) + h.rect(-5, 1, 3, 7, 0, h.C.dark) + h.rect(-1, -3, 3, 11, 0, h.C.dark) + h.rect(3, 3, 3, 5, 0, h.C.dark),
      list: h => PAGE(h) + h.path("M-6 -5 l1.5 1.5 l3 -3 M-6 1 l1.5 1.5 l3 -3 M-6 7 l1.5 1.5 l3 -3 M0 -4 h5 M0 2 h5 M0 8 h5", "none", h.stroke(1.6)),
      diagram: h => PAGE(h) + h.path("M-4 -3 L4 2 M-4 -3 L-4 7", "none", h.stroke(1.6)) +
        h.rect(-7, -6, 6, 6, 1, h.C.dark) + h.rect(1, -1, 6, 6, 1, h.C.dark) + h.rect(-7, 4, 6, 6, 1, h.C.dark),
      page: h => h.rect(-12, -10, 24, 20, 3, h.C.paper, h.stroke(2)) + h.path("M-12 -4 h24", "none", h.stroke(2)) +
        h.circle(-8, -7, 1.2, h.C.dark) + h.circle(-4.5, -7, 1.2, h.C.dark) + h.rect(-8, 0, 9, 6, 1, h.C.dark) +
        h.path("M4 1 h4 M4 5 h4", "none", h.stroke(1.6)),
      folder: h => h.path("M-12 -9 h8 l3 3 h13 v15 h-24 Z", h.C.paper, h.stroke(2)) + h.path("M-12 -3 h24", "none", h.stroke(2)),
      skill: h => h.path("M-5 -6 v-4 h10 v4", "none", h.stroke(2)) + h.rect(-12, -6, 24, 16, 3, h.C.paper, h.stroke(2)) +
        h.path("M-12 1 h24", "none", h.stroke(2)) + h.rect(-3, -1, 6, 5, 1, h.C.dark),
      ticket: h => h.path("M-12 -8 h24 v5 a3 3 0 0 0 0 6 v5 h-24 v-5 a3 3 0 0 0 0 -6 Z", h.C.paper, h.stroke(2)) +
        h.path("M4 -8 v16", "none", ` stroke="${h.C.dark}" stroke-width="1.6" stroke-dasharray="2 2"`) +
        h.path("M-7 -2 h7 M-7 2 h5", "none", h.stroke(1.6)),
    },
    defaultIcon: "document",
    // One icon for every entity in the org model's collaboration diagrams.
    entityIcons: {
      "AI Agent Skill": "skill",
      "Alignment Report": "report",
      "Boundary Validation Report": "report",
      "Change Record": "ticket",
      "Collaboration Diagram": "diagram",
      "Compliance Report": "report",
      "Design Document": "document",
      "Domain Alignment": "diagram",
      "Domain Concepts": "diagram",
      "Effort Estimate": "list",
      "Feedback Item": "ticket",
      "GitHub Issue": "ticket",
      "Hierarchy Index": "folder",
      "Hierarchy Metadata": "folder",
      "Hierarchy Validation Report": "report",
      "Impact Report": "report",
      "Integration Plan": "document",
      "Integration Test Report": "report",
      "Interaction Flow": "diagram",
      "Interactive Mockup": "page",
      "Layout Spec": "page",
      "Migration Report": "report",
      "Model Folder": "folder",
      "New Concept Proposal": "document",
      "Org Model": "diagram",
      "Org Model Map Page": "page",
      "Org Model Update Plan": "document",
      "Process Merge Plan": "document",
      "Project Analysis": "report",
      "Project Record": "folder",
      "Project Schedule": "list",
      "Project State": "folder",
      "Requirements Set": "list",
      "Sanitized Requirements": "list",
      "Scope Analysis": "report",
      "Screen Inventory": "list",
      "Skill Registry": "list",
      "Source Material": "document",
      "Status Report": "report",
      "Task Breakdown": "list",
      "Task File": "list",
      "UI Model": "diagram",
      "Use-Case Model": "diagram",
      "Use-Case Script": "document",
      "W5H Analysis": "report",
    },
    // For an entity added to the model before this set is regenerated.
    iconRules: [
      ["page", "\\b(page|mockup|layout)\\b"],
      ["report", "\\b(report|analysis)\\b"],
      ["list", "\\b(task|schedule|estimate|breakdown|inventory|registry|requirements)\\b"],
      ["ticket", "\\b(issue|ticket|feedback|change)\\b"],
      ["folder", "\\b(folder|record|state|metadata|index)\\b"],
      ["skill", "\\b(skill|tool)\\b"],
      ["diagram", "\\b(model|diagram|flow|concepts|alignment|map)\\b"],
    ],
  };

  if (typeof module !== "undefined" && module.exports) module.exports = set;
  else root.NavigatorFigureSet = set;
})(typeof window !== "undefined" ? window : globalThis);
