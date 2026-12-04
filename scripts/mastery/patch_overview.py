#!/usr/bin/env python3
"""Apply the approved, narrowly scoped two-track hub additions to website/index.html.

This helper exists so the change can be applied to the exact current index.html
without reformatting or rewriting unrelated Project TUMAINI markup. It is
idempotent and fails closed if the expected anchors are not present.
"""
from __future__ import annotations

from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
INDEX = ROOT / "website" / "index.html"

NAV_INSERT = '''        <a class="mastery-nav-item" href="mastery/" aria-label="Open MEAL Mastery track"><span class="nav-icon">10</span><span>Mastery Track</span></a>'''

HUB_INSERT = '''          <section class="track-hub" id="overview" aria-labelledby="track-hub-title">
            <div class="track-hub-header">
              <div><span class="eyebrow">TWO-TRACK LEARNING HUB</span><h2 id="track-hub-title">Choose your MEAL learning track</h2></div>
            </div>
            <div class="track-switch-grid">
              <a class="track-switch-card" href="#page-programme" data-page-link="programme">
                <span class="track-switch-meta">TRACK A / PROJECT TUMAINI</span>
                <strong>Humanitarian MEAL Boot Camp</strong>
                <p>Continue the existing 15-module, 60-lesson humanitarian response curriculum, its portfolio projects and its browser-based practice lab.</p>
              </a>
              <a class="track-switch-card" href="mastery/">
                <span class="track-switch-meta">TRACK B / MMT SIMULATION</span>
                <strong>MEAL Mastery: From Basics to Masters</strong>
                <p>Study 24 chapters across six levels, five competency gates and a full MEAL system capstone. Planned workload: approximately 280 hours.</p>
              </a>
            </div>
            <details class="track-crosswalk-wrap">
              <summary>View the TUMAINI to MEAL Mastery chapter crosswalk</summary>
              <div style="overflow-x:auto">
                <table class="mastery-crosswalk"><thead><tr><th>Mastery chapter</th><th>Existing TUMAINI reference</th></tr></thead><tbody>
                  <tr><td>c01-c02</td><td>M01</td></tr><tr><td>c03-c04</td><td>M02</td></tr><tr><td>c05-c06</td><td>M05</td></tr><tr><td>c07-c08</td><td>M03</td></tr><tr><td>c09</td><td>M07</td></tr><tr><td>c10</td><td>M04 + M08</td></tr><tr><td>c11-c12</td><td>M09</td></tr><tr><td>c13</td><td>M06 + M08</td></tr><tr><td>c14</td><td>M10</td></tr><tr><td>c15</td><td>M12</td></tr><tr><td>c16-c17</td><td>M13</td></tr><tr><td>c18</td><td>M12</td></tr><tr><td>c19</td><td>M11 + M04</td></tr><tr><td>c20</td><td>M13</td></tr><tr><td>c21</td><td>M14</td></tr><tr><td>c22</td><td>M15.4</td></tr><tr><td>c23</td><td>M15</td></tr><tr><td>c24</td><td>P07</td></tr>
                </tbody></table>
              </div>
            </details>
          </section>
'''


def main() -> None:
    if not INDEX.exists():
        raise SystemExit("Expected website/index.html was not found.")
    source = INDEX.read_text(encoding="utf-8")
    if 'id="overview"' in source and "Mastery Track" in source:
        print("Two-track hub already present. No changes made.")
        return
    if 'id="overview"' in source or "Mastery Track" in source:
        raise SystemExit("Partial Mastery hub detected. Inspect website/index.html manually; refusing to duplicate markup.")
    head_anchor = '  <link rel="stylesheet" href="assets/css/styles.css">'
    nav_anchor = '        <button class="nav-item" data-page="resources"><span class="nav-icon">09</span><span>Resource library</span></button>'
    overview_anchor = '        <section class="page-section active" id="page-overview" aria-labelledby="overview-title">'
    if source.count(head_anchor) != 1 or source.count(nav_anchor) != 1 or source.count(overview_anchor) != 1:
        raise SystemExit("Current index does not match the expected anchors. No changes made.")
    source = source.replace(head_anchor, head_anchor + '\n  <link rel="stylesheet" href="assets/mastery.css">')
    source = source.replace(nav_anchor, nav_anchor + '\n' + NAV_INSERT)
    source = source.replace(overview_anchor, overview_anchor + '\n' + HUB_INSERT.rstrip())
    INDEX.write_text(source, encoding="utf-8", newline="\n")
    print("Applied the two-track hub, crosswalk, Mastery navigation item and additive stylesheet link.")


if __name__ == "__main__":
    main()
