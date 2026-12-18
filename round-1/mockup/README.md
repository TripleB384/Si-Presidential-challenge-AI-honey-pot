# Clickable UI mockup (Round 1 concept, not a working tool)

Open `index.html` in any browser. Use **Next / Back** (or the arrow keys) to walk through one attack, matching storyboard scenes 6a–6e and 7.

v2 (Dec 18). Four views:
- **Attacker sees, Sign-in:** built from real hospital remote-access pages (an "Authorized users only" banner, monitoring warning, help desk extension).
- **Attacker sees, Worklist:** built from real PACS radiology worklists: a worklist tree with unread counts and a red STAT count, a dense study grid (priority, patient, MRN, accession, modality, study, location, images, status, lock), and a preview pane with images, priors and notes. Hospital name **I-Spark Medical Center** is made up (picked by Isaac Dec 18; v1's "Riverside Community Hospital" is a real hospital in California). A yellow "Not a real hospital" strip sits above every screen. Colors are our own slate and teal.
- **Hospital sees, Defender:** one plain sentence on top saying what's happening, a numbered timeline, four questions an IT person asks (Is it an AI? Are real patients at risk? How long has it been stuck here? Has it taken a marked code?), a plain-English activity feed (raw log lines behind a toggle), and bait ideas stamped BLOCKED or APPROVED by the checker.
- **Morning report:** the plain-English report the IT person reads at 7 AM, and who gets what (AI company, FBI/CISA, Health-ISAC).

Deep links for screen recording: `index.html?step=4` (steps 1–7), add `&view=login`, `decoy`, `console` or `report`; `&raw=1` shows raw log lines. To try a new hospital name, add `&name=Your%20Name%20Medical%20Center` (or change `NAME` at the top of the script); the short code and marked code update too.

Rules followed (`round-1/video/video-look-notes.md`): light mode, no neon, one red accent, one small "Concept mockup" tag. All times and counts are **example data**; the only real numbers are cited (Trace, arXiv 2605.01186).

Fonts: Public Sans (used by the U.S. Web Design System) and IBM Plex Mono for log lines. Both load from Google Fonts; without internet the page falls back to system fonts.

## Real portals we based the decoy on
- PACS worklist pane, counts and STAT count: [Synapse web help](https://pacs.wh.org.au/WebHelp5/Languages/en-US/Content/HTML/Worklist_Page_Features.htm)
- Worklist columns, status and priority values: [eRAD PACS help](https://helpserver.erad.com/links/PB/Server/ru_RU/8.0.6/Help/worklists/worklist_tools/worklistcolumns.htm)
- Priority badges, assignment and lock icons: [GE Workflow Manager overview (Children's Minnesota)](https://www.childrensmn.org/Departments/training/other/ge-etp-workflow-manager-universal-viewer-overview.pdf)
- Sign-in banner wording: [Alberta Health Services Citrix gateway](https://aaa.albertahealthservices.ca/vpn/index-aaa.html)

We copied layout patterns only, never a vendor's logo, name or colors.

## Controls on the defender screen (Isaac picked "full controls", Dec 18)
- **Send report now**, **Pause the defender**, **Block this visitor** (asks first, and explains that blocking stops wasting the attacker's time).
- **Edit bait** and **Take it down** on each bait card. Edited bait goes back through the same 4 checker rules, so a person can't skip the checker either.
- The checker here is a few lines of JavaScript (regex rules) so the mockup reacts to edits. It is **not** the real lure checker and has not been tested; don't quote results from it.
