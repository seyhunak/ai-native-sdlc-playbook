// Builds AI-native-SDLC-playbook.pptx. Run from the repo root: node src/deck/build.js
const pptxgen = require('pptxgenjs'), JSZip = require('jszip'), fs = require('fs');
const OUT = 'AI-native-SDLC-playbook.pptx';
const THEME = { name: 'AI-native SDLC', dk1: '141A26', lt1: 'FFFFFF', dk2: '566072', lt2: 'F2F4F8',
  accent1: '1F55D6', accent2: 'E8590C', accent3: '2F3A4F', accent4: 'A3ADBD', accent5: 'E6EDFC', accent6: 'FDEADF', hlink: '1F55D6', folHlink: '566072' };
const p = new pptxgen(); p.layout = 'LAYOUT_WIDE'; p.title = 'The AI-native SDLC playbook'; p.theme = { headFontFace: 'Arial', bodyFontFace: 'Arial' };
const C = p.SchemeColor, INK = C.text1, MUT = C.text2, BG = C.background1, SOFT = C.background2;
const AG = C.accent1, HU = C.accent2, SL = C.accent3, GR = C.accent4, AGS = C.accent5, HUS = C.accent6, S = p.shapes;

p.defineSlideMaster({ title: 'Cover', background: { color: AG }, objects: [
  { placeholder: { options: { name: 'title', type: 'title', x: .7, y: 1.5, w: 6.3, h: 2.6, fontSize: 48, bold: true, color: BG, align: 'left', valign: 'bottom', margin: 0 }, text: '' } },
  { placeholder: { options: { name: 'body', type: 'body', x: .7, y: 4.4, w: 5.4, h: 1.2, fontSize: 20, color: BG, align: 'left', valign: 'top', margin: 0 }, text: '' } }] });
p.defineSlideMaster({ title: 'Content', background: { color: BG }, slideNumber: { x: 12.13, y: 6.98, w: .6, h: .3, fontSize: 11, color: MUT, align: 'right' }, objects: [
  { placeholder: { options: { name: 'title', type: 'title', x: .6, y: .45, w: 12.13, h: 1, fontSize: 30, bold: true, color: INK, align: 'left', valign: 'top', margin: 0 }, text: '' } },
  { text: { text: 'The AI-native SDLC playbook', options: { x: .6, y: 6.98, w: 5, h: .3, fontSize: 11, color: MUT, margin: 0 } } }] });
p.defineSlideMaster({ title: 'Closing', background: { color: AG }, objects: [
  { placeholder: { options: { name: 'title', type: 'title', x: .7, y: .7, w: 11.9, h: 1.1, fontSize: 36, bold: true, color: BG, align: 'left', valign: 'top', margin: 0 }, text: '' } }] });

let sec = ''; const section = t => { sec = t; p.addSection({ title: t }); };
const slide = (title, notes, m = 'Content') => { const s = p.addSlide({ masterName: m, sectionTitle: sec }); s.addText(title, { placeholder: 'title' }); s.addNotes(notes); return s; };
const T = (s, t, x, y, w, h, o = {}) => s.addText(t, { isTextBox: true, x, y, w, h, fontSize: 16, color: INK, margin: 0, valign: 'top', align: 'left', ...o });
const box = (s, t, x, y, w, h, fill, line, o = {}) => s.addText(t, { shape: S.ROUNDED_RECTANGLE, rectRadius: .06, x, y, w, h, fill: { color: fill }, line: { color: line, width: 1.25 }, fontSize: 13, color: INK, align: 'center', valign: 'middle', margin: 4, ...o });
const seg = (s, x1, y1, x2, y2, arrow = true, color = MUT) => { // straight connector with the arrow at (x2, y2)
  const back = x2 < x1 || y2 < y1;
  s.addShape(S.LINE, { x: Math.min(x1, x2), y: Math.min(y1, y2), w: Math.abs(x2 - x1), h: Math.abs(y2 - y1), line: { color, width: 1.5, ...(arrow ? (back ? { beginArrowType: 'triangle' } : { endArrowType: 'triangle' }) : {}) } }); };
const gate = (s, t, cx, cy, r = .27) => { s.addShape(S.DIAMOND, { x: cx - r, y: cy - r, w: 2 * r, h: 2 * r, fill: { color: HU }, line: { color: HU, width: .5 } }); T(s, t, cx - .4, cy - .15, .8, .3, { fontSize: 12, bold: true, color: BG, align: 'center', valign: 'middle' }); };
const src = (s, t) => T(s, t, .6, 6.5, 12.1, .36, { fontSize: 11, color: MUT, valign: 'bottom' });
const table = (s, rows, x, y, w, colW, o = {}) => {
  const { rowH = .5, fs: f = 14, right = false } = o, n = { type: 'none' };
  s.addTable(rows.map((r, i) => r.map((c, j) => { const cell = typeof c === 'object' ? c : { text: c };
    return { text: cell.text, options: { bold: i === 0 || j === 0, fontSize: f, color: INK, valign: 'middle', align: right && j ? 'right' : 'left', margin: [3, 8, 3, 0].map(v => v / 72),
      border: [n, n, { type: 'solid', pt: i === 0 ? 1.5 : .75, color: i === 0 ? THEME.dk1 : 'D5DAE3' }, n], ...cell.options } }; })), { x, y, w, colW, rowH }); };
const axis = { catAxisLabelFontFace: '+mn-lt', valAxisLabelFontFace: '+mn-lt', dataLabelFontFace: '+mn-lt', legendFontFace: '+mn-lt', catAxisLabelFontSize: 14, valAxisLabelFontSize: 12, dataLabelFontSize: 13,
  catAxisLabelColor: INK, valAxisLabelColor: MUT, dataLabelColor: INK, legendColor: INK, legendFontSize: 13, catGridLine: { style: 'none' }, valGridLine: { color: 'E3E7EE', size: .75 }, valAxisLineShow: false };
const arrows = [['Intent', 1], ['Spec', 1], ['Plan', 1], ['Build', 0], ['Verify', 1], ['Release', 1], ['Operate', 1]];

// ---------------------------------------------------------------- cover
section('Summary');
{ const s = slide('The AI-native SDLC playbook', 'SDLC stands for software development lifecycle. The companion PDF has the full tables, templates and sources. Orange marks a decision a person holds. Blue or white marks work an agent runs.', 'Cover');
  s.addText('How to run software delivery when agents do most of the execution and people own the decisions', { placeholder: 'body' });
  const cx = 9.85, cy = 3.75, R = 2.35; s.addShape(S.OVAL, { x: cx - R, y: cy - R, w: 2 * R, h: 2 * R, fill: { color: AG }, line: { color: BG, width: 18 } });
  arrows.forEach(([n, h], i) => { const a = -Math.PI / 2 + i * 2 * Math.PI / 7, x = cx + R * Math.cos(a), y = cy + R * Math.sin(a), r = h ? .4 : .27;
    s.addShape(h ? S.DIAMOND : S.OVAL, { x: x - r, y: y - r, w: 2 * r, h: 2 * r, fill: { color: h ? HU : AG }, line: { color: h ? AG : BG, width: 5 } });
    T(s, n, cx + (R - .85) * Math.cos(a) - .6, cy + (R - .72) * Math.sin(a) - .18, 1.2, .36, { fontSize: 16, bold: true, color: BG, align: 'center', valign: 'middle' }); });
  T(s, 'December 2026', .7, 6.65, 4, .3, { fontSize: 14, color: BG }); }

{ const s = slide('Code is cheap to write now, but still expensive to check', 'The whole playbook follows from this. AI-assisted teams keep the old process and type less. AI-native teams redesign the process around verification. These five rules summarize the approach.');
  [['Scale verification before generation', 'If reviewers are full, more code only lengthens the queue'], ['Start with testable criteria', 'An agent cannot reliably meet a goal nobody could test'], ['Treat context like code', 'Rules and decisions live in the repo and have owners'], ['Match human attention to risk', 'Docs fixes and payments changes need different paths'], ['Measure what survives', 'Count changes that reach production and stay there']]
    .forEach(([a, b], i) => { const y = 1.65 + i * .97; s.addShape(S.OVAL, { x: .6, y, w: .62, h: .62, fill: { color: AG }, line: { color: AG, width: .5 } }); T(s, String(i + 1), .6, y, .62, .62, { fontSize: 18, bold: true, color: BG, align: 'center', valign: 'middle' });
      T(s, a, 1.5, y, 5, .62, { fontSize: 20, bold: true, valign: 'middle' }); T(s, b, 6.6, y, 6.1, .62, { fontSize: 17, color: MUT, valign: 'middle' }); }); }

// ---------------------------------------------------------------- evidence
section('Evidence');
{ const s = slide('Single changes got safer, but the system carries more load', 'Faros AI sells engineering analytics. Each edition covers about 22,000 developers in 4,000 teams. The spring edition compares low with high AI adoption. The September edition looks at deepening use among high adopters. They measure different transitions, so do not present this as a trend. All findings are correlations. Time in QA was also up 300.6 percent in the September edition.');
  const l = ['PRs merged without review', 'Average PR size', 'Monthly incidents', 'Incidents per PR'];
  s.addChart(p.charts.BAR, [{ name: 'Spring 2026: moving to high AI use', labels: l, values: [31.3, 51, 57.9, 242.7] }, { name: 'September 2026: deepening use', labels: l, values: [76.3, 71.8, 125.4, 14.5] }],
    { x: .5, y: 1.5, w: 7.9, h: 4.9, barDir: 'bar', barGapWidthPct: 45, ...axis, chartColors: [GR, SL], catAxisOrientation: 'maxMin', valAxisHidden: true, valGridLine: { style: 'none' }, valAxisMaxVal: 280, valAxisMinVal: 0, showValue: true, dataLabelPosition: 'outEnd', dataLabelFormatCode: '+0"%"', showLegend: true, legendPos: 't', altText: 'Bar chart comparing two editions of Faros AI research' });
  [['125%', 'more incidents each month, though less risk per change than in spring'], ['76%', 'more pull requests (PRs) merged without review'], ['301%', 'more time spent in QA']].forEach(([a, b], i) => { T(s, a, 8.9, 1.6 + i * 1.6, 3.8, .7, { fontSize: 38, bold: true }); T(s, b, 8.9, 2.32 + i * 1.6, 3.8, .6, { fontSize: 16, color: MUT }); });
  src(s, 'Source: Faros AI, spring and September 2026 (vendor telemetry). Two snapshots of different transitions, not a trend. Callouts are from September.'); }

{ const s = slide('Measured speed-ups vary, and feelings are a poor guide', 'METR 2025 was a randomized trial with 16 experienced open-source developers and 246 tasks. The developers believed AI had made them 20 percent faster. The late-2025 follow-up points toward a speed-up, but both ranges include zero. METR calls the later data weak evidence, because many developers declined to work without AI, and says the true speed-up could be much higher.');
  [['+19%', 'Slower', 'Early 2025', '16 developers\nRange: +2% to +39%'], ['−18%', 'Faster, but uncertain', 'Late 2025, returning', '10 developers\nRange: −38% to +9%'], ['−4%', 'Faster, but uncertain', 'Late 2025, new recruits', '47 developers\nRange: −15% to +9%']]
    .forEach(([n, d, h, t], i) => { const x = .6 + i * 4.14; s.addShape(S.ROUNDED_RECTANGLE, { rectRadius: .08, x, y: 2.1, w: 3.85, h: 3, fill: { color: SOFT }, line: { color: SOFT, width: .5 } });
      T(s, h, x + .3, 2.3, 3.3, .35, { bold: true }); T(s, n, x + .3, 2.75, 3.3, .95, { fontSize: 54, bold: true }); T(s, d, x + .3, 3.75, 3.3, .35, { fontSize: 16, bold: true }); T(s, t, x + .3, 4.2, 3.3, .7, { fontSize: 14, color: MUT }); });
  T(s, 'Change in task completion time when AI is allowed', .6, 1.55, 12, .35, { fontSize: 16, color: MUT });
  T(s, 'In the first study, developers thought they were 20% faster. Baseline your own numbers.', .6, 5.45, 12.1, .5, { fontSize: 20, bold: true });
  src(s, 'Source: METR, July 2025 and February 2026. METR calls the later data weak evidence and says the true speed-up could be much higher.'); }

{ const s = slide('AI-generated code still fails the same security checks', 'Veracode sells code security tools. Tests cover 80 tasks across four languages and four weakness types, with no security instructions in the prompt. Overall, 55 percent passed in spring 2026 and 56 percent in summer, against 55 percent in the first report. The lesson is to scan automatically rather than wait for a better model.');
  const opt = (x, w, t) => ({ x, y: 1.6, w, h: 3.6, barDir: 'bar', barGapWidthPct: 60, ...axis, chartColors: [SL], catAxisOrientation: 'maxMin', valAxisHidden: true, valGridLine: { style: 'none' }, valAxisMinVal: 0, valAxisMaxVal: 100, showValue: true, dataLabelPosition: 'outEnd', dataLabelFormatCode: '0"%"', showLegend: false, showTitle: true, title: t, titleFontFace: '+mn-lt', titleFontSize: 16, titleColor: INK, altText: 'Security pass rate ' + t });
  s.addChart(p.charts.BAR, [{ name: 'Pass rate', labels: ['Weak cryptography', 'SQL injection', 'Cross-site scripting', 'Log injection'], values: [86, 82, 15, 13] }], opt(.5, 6.4, 'Pass rate by weakness'));
  s.addChart(p.charts.BAR, [{ name: 'Pass rate', labels: ['Python', 'C#', 'JavaScript', 'Java'], values: [62, 58, 57, 29] }], opt(7.1, 5.6, 'Pass rate by language'));
  T(s, 'The overall pass rate was 55% in the first report and 56% in the latest. Scan every change instead of waiting for a better model.', .6, 5.45, 12.1, .75, { fontSize: 20, bold: true });
  src(s, 'Source: Veracode, spring 2026 (charts) and July 2026 (latest overall rate). Vendor test with no security instructions given to the models.'); }

// ---------------------------------------------------------------- operating model
section('Operating model');
{ const s = slide('Work flows through agents and stops at four human gates', 'Walk left to right. G1: criteria approved. G2: plan approved, for tiers 2 and 3. G3: change accepted. G4: release approved. For low-risk work some gates run automatically. A gate is only useful if someone could realistically say no.');
  s.addShape(S.ROUNDED_RECTANGLE, { rectRadius: .06, x: .6, y: 2.05, w: 12.13, h: 1.3, fill: { color: HUS }, line: { color: HUS, width: .5 } }); s.addShape(S.ROUNDED_RECTANGLE, { rectRadius: .06, x: .6, y: 4.35, w: 12.13, h: 1.3, fill: { color: AGS }, line: { color: AGS, width: .5 } });
  T(s, 'People', .75, 2.5, .95, .4, { bold: true, fontSize: 15, valign: 'middle' }); T(s, 'Agents', .75, 4.8, .95, .4, { bold: true, fontSize: 15, valign: 'middle' });
  const pe = ['Set goal and limits', 'Approve criteria', 'Approve plan if risk is high', '', 'Review by risk tier', 'Own go or no-go', 'Own incidents'], ag = ['Gather evidence', 'Draft spec, ask questions', 'Split into small tasks', 'Write code and tests', 'Run checks, show evidence', 'Stage rollout', 'Triage, draft fixes'], g = { 1: 'G1', 2: 'G2', 4: 'G3', 5: 'G4' }, X = i => 1.75 + i * 1.57, W = 1.3;
  arrows.forEach(([n], i) => { const m = X(i) + W / 2; T(s, n, X(i), 1.6, W, .35, { bold: true, align: 'center' });
    if (i < 6) seg(s, X(i) + W, 5, X(i + 1), 5);
    if (i === 0) seg(s, m, 3.25, m, 4.45); else if (pe[i]) seg(s, m, 4.45, m, 3.25);
    if (pe[i]) box(s, pe[i], X(i), 2.15, W, 1.1, BG, HU); box(s, ag[i], X(i), 4.45, W, 1.1, BG, AG); if (g[i]) gate(s, g[i], m, 3.85); });
  const a = X(6) + W / 2, b = X(0) + W / 2; seg(s, a, 5.55, a, 6.1, false); seg(s, a, 6.1, b, 6.1, false); seg(s, b, 6.1, b, 5.55);
  T(s, 'Incidents become tests. Lessons update the context.', 4.4, 5.9, 5.0, .4, { fontSize: 14, bold: true, align: 'center', valign: 'middle', fill: { color: BG } }); }

{ const s = slide('AI-native changes the process, not just the typing speed', 'Use this slide to test whether the team is AI-assisted or AI-native. Most teams are a mix. Small batches, separate author and checker, and limits on work in progress matter in every row.');
  table(s, [['', 'AI-assisted', 'AI-native'], ['Unit of work', 'A ticket a developer interprets', 'A spec a machine can check'], ['Main job', 'Write code, with suggestions', 'Frame work, direct agents, judge results'], ['Parallelism', 'One branch per person', 'Several agent tasks, capped by review capacity'], ['Tests', 'Often written after the code', 'Written from the criteria'], ['Review', 'Similar scrutiny for every change', 'Automated first, then people by risk'], ['Knowledge', 'In heads and wikis', 'Versioned in the repo'], ['Incidents', 'Fixed, then documented', 'Fixed, then turned into a test or rule']], .6, 1.55, 12.13, [2.2, 4.5, 5.43], { rowH: .6, fs: 16 }); }

// ---------------------------------------------------------------- practice
section('Working practice');
{ const s = slide('Write criteria a machine can check', 'A vague ticket used to cost a conversation. With agents it can cost a finished, plausible and wrong implementation. Gate G1 test: ask someone who did not write the spec to describe a result that meets every criterion but would still be wrong. p95 means 95 percent of requests are at least this fast.');
  T(s, 'Weak', .6, 1.5, 3.6, .35, { bold: true, color: MUT }); T(s, 'Testable', 4.9, 1.5, 7, .35, { bold: true, color: MUT });
  [['“Handle errors properly”', 'If the provider times out, show a retry option and keep the form contents'], ['“Make search fast”', 'Results return in under 300 ms at p95 with 1 million records'], ['“Should be secure”', 'A user requesting another account’s invoice receives a 404'], ['“Clean up this module”', 'Behavior unchanged, all tests pass, no public signature changes']]
    .forEach(([a, b], i) => { const y = 1.95 + i * .88; box(s, a, .6, y, 3.6, .7, SOFT, SOFT, { fontSize: 16, align: 'left', margin: 9 }); seg(s, 4.3, y + .35, 4.8, y + .35); box(s, b, 4.9, y, 7.83, .7, AGS, AGS, { fontSize: 16, align: 'left', margin: 9 }); });
  T(s, 'Every spec also needs', .6, 5.65, 3.6, .4, { bold: true, fontSize: 18 }); T(s, 'Goal, limits, what is out of scope, risk tier, a named owner and a way to roll back', 4.9, 5.65, 7.8, .7, { fontSize: 18 }); }

{ const s = slide('Write down what agents would otherwise guess', 'Put each fact in the narrowest layer where it is true. More context is not always better: long or stale instructions dilute the ones that matter. When an agent makes the same mistake twice, add a lint rule or test. If neither can catch it, add one line of context.');
  [['Task', 'Spec, relevant files, failing test', AG, BG], ['Component', 'Local conventions, data model, traps', SL, BG], ['Repo', 'Commands, architecture map, decisions', GR, INK], ['Organization', 'Security rules, approved tools, risk tiers', SOFT, INK]]
    .forEach(([a, b, f, c], i) => { const x = 1.65 - i * .35, w = 4.6 + i * .7; box(s, [{ text: a, options: { bold: true, fontSize: 17, breakLine: true } }, { text: b, options: { fontSize: 14 } }], x, 1.7 + i * 1.12, w, 1.02, f, f, { color: c }); });
  T(s, 'Changes often', .6, 1.7, 1, .6, { fontSize: 12, color: MUT }); T(s, 'Changes rarely', .6, 6.2, 3, .3, { fontSize: 12, color: MUT });
  T(s, 'In the instructions file', 8.1, 1.7, 4.6, .4, { fontSize: 18, bold: true });
  T(s, ['Commands to run, exactly as typed', 'Rules a newcomer would break', 'Pointers to decisions and good examples', 'A definition of done that can be checked'].map((t, i) => ({ text: t, options: { bullet: true, breakLine: i < 3, paraSpaceAfter: 6 } })), 8.1, 2.15, 4.6, 1.75);
  T(s, 'Leave out', 8.1, 4.15, 4.6, .4, { fontSize: 18, bold: true });
  T(s, ['Anything a linter or test can enforce', 'General advice such as “write clean code”', 'Secrets and customer data'].map((t, i) => ({ text: t, options: { bullet: true, breakLine: i < 2, paraSpaceAfter: 6 } })), 8.1, 4.6, 4.6, 1.4); }

{ const s = slide('Let agents correct themselves, then check independently', 'An agent with a fast, honest test suite can correct itself. The review agent should start in a fresh context with the spec and diff, not the author reasoning. Guard the tests: derive them from criteria, confirm they fail first, and treat any loosened test as at least tier 1.');
  const X = [.6, 3.1, 5.6, 8.1, 10.6], W = 2.13; ['Read spec and context', 'Plan a small change', 'Edit code and tests', 'Run checks', 'Independent agent review'].forEach((t, i) => { if (i < 4) seg(s, X[i] + W, 2.55, X[i + 1], 2.55); box(s, t, X[i], 2.15, W, .8, AGS, AG, { fontSize: 15, bold: true }); });
  seg(s, 9.17, 2.15, 9.17, 1.75, false); seg(s, 9.17, 1.75, 6.67, 1.75, false); seg(s, 6.67, 1.75, 6.67, 2.15); T(s, 'Checks fail: fix and retry', 6.6, 1.4, 2.7, .3, { fontSize: 13, bold: true, align: 'center' });
  seg(s, 9.17, 2.95, 9.17, 3.6, false); seg(s, 9.17, 3.6, 7.73, 3.6); box(s, 'After 3 failed tries, stop and ask a person', 4.6, 3.25, 3.13, .7, HUS, HU, { fontSize: 14 });
  seg(s, 11.67, 2.95, 11.67, 3.35); gate(s, 'G3', 11.67, 3.62); T(s, 'Accept by tier', 9.55, 3.47, 1.7, .3, { fontSize: 13, bold: true, align: 'right' });
  T(s, 'Run the cheapest checks first', .6, 4.4, 8, .4, { fontSize: 18, bold: true });
  ['Types, lint, build', 'Unit and criteria tests', 'Security scans', 'Integration tests', 'Agent review', 'Human review', 'Staged rollout'].forEach((t, i) => { const f = i === 5; s.addText(t, { shape: S.PENTAGON, x: .6 + i * 1.745, y: 4.95, w: 1.66, h: 1.05, fill: { color: f ? HUS : SOFT }, line: { color: f ? HU : SOFT, width: 1 }, fontSize: 14, color: INK, align: 'left', valign: 'middle', margin: [4, 14, 4, 8] }); }); }

{ const s = slide('Review slows sharply as reviewers fill up', 'This is a model, not measured data. It uses the standard single-queue formula, one divided by one minus utilization, with random arrivals and varying review times. Example: reviewers at 80 percent, volume up 15 percent, utilization becomes 92 percent, and turnaround goes from 5 to 12.5 times the hands-on review time.');
  const u = Array.from({ length: 14 }, (_, i) => 30 + i * 5);
  s.addChart(p.charts.LINE, [{ name: 'Turnaround', labels: u.map(v => v + '%'), values: u.map(v => +(1 / (1 - v / 100)).toFixed(2)) }], { x: .5, y: 1.45, w: 7.4, h: 4.9, ...axis, catAxisLabelFontSize: 12, chartColors: [SL], lineSize: 3, lineDataSymbol: 'none', showLegend: false, valAxisMinVal: 0, valAxisMaxVal: 20, valAxisMajorUnit: 5, valAxisLabelFormatCode: '0"×"', showCatAxisTitle: true, catAxisTitle: 'Share of review capacity in use', catAxisTitleFontSize: 13, catAxisTitleFontFace: '+mn-lt', catAxisTitleColor: INK, showValAxisTitle: true, valAxisTitle: 'Turnaround ÷ hands-on review time', valAxisTitleFontSize: 13, valAxisTitleFontFace: '+mn-lt', valAxisTitleColor: INK, altText: 'Line chart: turnaround multiplies as review capacity fills' });
  T(s, '5× → 12.5×', 8.4, 1.55, 4.3, .75, { fontSize: 38, bold: true }); T(s, 'turnaround when volume rises 15% and reviewers go from 80% to 92% busy', 8.4, 2.35, 4.3, .75, { color: MUT });
  T(s, 'Create capacity', 8.4, 3.45, 4.3, .4, { fontSize: 18, bold: true });
  T(s, ['Shrink each change', 'Reject failing changes before review', 'Run an agent review first', 'Attach evidence to every criterion', 'Route by risk tier', 'Cap work in progress'].map((t, i) => ({ text: t, options: { bullet: true, breakLine: i < 5, paraSpaceAfter: 5 } })), 8.4, 3.9, 4.3, 2.4);
  src(s, 'Illustrative queueing model, 1 ÷ (1 − utilization). Not measured data.'); }

// ---------------------------------------------------------------- control
section('Risk and control');
{ const s = slide('Set the risk tier at the first “yes”', 'Decide the tier before the work starts, from what could go wrong. Enforce it in the pipeline by mapping file paths and change types to a minimum tier. An agent or author may raise a tier. Only the component owner may lower one.');
  const q = ['Does it touch sign-in, payments, personal data, secrets, or data that cannot be restored?', 'Does it change a public contract, a database schema or shared infrastructure?', 'Could a user or another team notice a change in behavior, or does it alter a test?'], t = ['Tier 3: critical', 'Tier 2: elevated', 'Tier 1: standard'], f = [INK, SL, GR];
  q.forEach((a, i) => { const y = 1.6 + i * 1.3; seg(s, 7.9, y + .45, 9.1, y + .45); T(s, 'Yes', 8, y + .1, .9, .3, { fontSize: 14, bold: true, align: 'center' }); if (i < 2) seg(s, 4.25, y + .9, 4.25, y + 1.3); T(s, 'No', 4.4, y + .95, .6, .3, { fontSize: 14, bold: true });
    box(s, a, .6, y, 7.3, .9, SOFT, GR, { fontSize: 16, align: 'left', margin: 10 }); box(s, t[i], 9.1, y, 3.63, .9, f[i], f[i], { fontSize: 20, bold: true, color: i < 2 ? BG : INK }); });
  seg(s, 4.25, 5.1, 4.25, 5.95, false); seg(s, 4.25, 5.95, 9.1, 5.95); box(s, 'Tier 0: routine', 9.1, 5.5, 3.63, .9, BG, GR, { fontSize: 20, bold: true }); }

{ const s = slide('Higher risk brings more people and slower release', 'Sample about 10 percent of tier 0 merges each week. Consider moving a type of change down one tier after 50 consecutive changes with no rollback and no serious finding, and back up after one incident. These thresholds are starting points, not industry standards. Legal or regulatory duties override any tier.');
  table(s, [['', 'Tier 0: routine', 'Tier 1: standard', 'Tier 2: elevated', 'Tier 3: critical'], ['Examples', 'Typos, comments, internal docs', 'Small feature, bug fix, changed tests', 'New API version, schema change', 'Access control, billing, data deletion'], ['Plan (G2)', 'No approval', 'No approval', 'Tech lead', 'Tech lead and domain owner'], ['Review (G3)', 'Sampled after merge', 'One engineer', 'Component owner', 'Two people, one from security or the domain'], ['Release (G4)', 'Automatic', 'Automatic, with alerts', 'Staged, automatic rollback', 'Staged, a person approves each stage'], ['Agent’s limit', 'May merge once checks pass', 'Opens the pull request', 'Opens the pull request', 'Drafts only, restricted environment']], .6, 1.55, 12.13, [1.73, 2.4, 2.5, 2.6, 2.9], { rowH: .8, fs: 15 }); }

{ const s = slide('Limit what agents can reach, not only what they are told', 'Agents read issues, web pages, dependencies and logs, and any of these can contain text written to steer them. Written rules help, but technical limits must hold when rules fail. Before the pilot, have legal and security confirm where prompts and code go, retention, training use, ownership and licensing.');
  [['Allowed in a sandbox', AG, AGS, ['Read the repo, without secrets', 'Edit files on an isolated branch', 'Run build and test commands', 'Merge tier 0 once checks pass']], ['Ask a person first', HU, HUS, ['Add a dependency', 'Reach a new network address', 'Delete or publish anything', 'Use a short-lived credential']], ['Not allowed', SL, SOFT, ['Edit the main branch directly', 'Use production credentials', 'Change production directly', 'Bypass branch protection']]]
    .forEach(([h, c, f, l], i) => { const x = .6 + i * 4.14; s.addShape(S.ROUNDED_RECTANGLE, { rectRadius: .08, x, y: 1.6, w: 3.85, h: 2.9, fill: { color: f }, line: { color: f, width: .5 } }); s.addShape(S.OVAL, { x: x + .3, y: 1.9, w: .28, h: .28, fill: { color: c }, line: { color: c, width: .5 } }); T(s, h, x + .75, 1.84, 2.9, .4, { fontSize: 18, bold: true, valign: 'middle' });
      T(s, l.map((t, j) => ({ text: t, options: { breakLine: j < 3, paraSpaceAfter: 9 } })), x + .3, 2.5, 3.35, 2.1); });
  T(s, 'Record on every merge', .6, 5.2, 4, .4, { fontSize: 18, bold: true }); T(s, 'The agent, the spec, the checks that ran and the person who approved. Tier 0 merges name the owner of the automatic rule.', 4.74, 5.2, 7.99, .8, { fontSize: 18 }); }

{ const s = slide('Agents do the work, and one named person decides', 'Agents cannot be accountable. The G3 row shows tier 1. In tier 2 the component owner decides, and tier 3 adds a second reviewer from security or the domain. Protect the ability to judge: have juniors explain agent-written changes, rotate people through incidents, and keep some work hands-on.');
  const cell = { D: { text: 'Decides', options: { bold: true, color: BG, fill: { color: HU }, align: 'center' } }, C: { text: 'Consulted', options: { color: MUT, align: 'center' } }, R: { text: 'Does', options: { align: 'center' } }, A: { text: 'Does', options: { bold: true, color: BG, fill: { color: AG }, align: 'center' } }, '-': { text: '', options: {} } };
  const h = t => ({ text: t, options: { align: 'center' } });
  table(s, [['', h('Product lead'), h('Tech lead'), h('Engineer'), h('Platform'), h('Security'), h('Agents')], ...[['Set goal and scope', 'DC---A'], ['Approve criteria (G1)', 'DCC--A'], ['Approve plan (G2)', '-DC-CA'], ['Accept change (G3)', '-CD-CA'], ['Approve release (G4)', 'CDRC-A'], ['Run sandboxes and CI', '-C-DC-'], ['Set tier, access policy', '-C-RD-'], ['Handle incidents', 'CDRCCA']].map(([a, b]) => [a, ...[...b].map(k => ({ text: cell[k].text, options: { ...cell[k].options } }))])], .6, 1.55, 12.13, [3.13, 1.5, 1.5, 1.5, 1.5, 1.5, 1.5], { rowH: .53, fs: 15 }); }

// ---------------------------------------------------------------- rollout
section('Measure and roll out');
{ const s = slide('Count the changes that survive, not the changes produced', 'The figures are invented to show the calculation. Before: 100 merged, 92 surviving, 900 hours at 90 dollars. After: 160 merged, 128 surviving, 960 hours at 90 dollars plus 6,400 dollars of agent spend. Avoid share of code written by AI, lines of code, pull requests per person, and any metric that ranks individuals.');
  table(s, [['Illustrative month', 'Before', 'After', 'Change'], ['Changes merged', '100', '160', '+60%'], ['In place after 30 days', '92', '128', '+39%'], ['People’s time', '$81,000', '$86,400', '+7%'], ['Agent spend', '$0', '$6,400', 'New cost'], ['Cost per surviving change', '$880', '$725', '−18%'].map(t => ({ text: t, options: { bold: true } }))], .6, 1.6, 7.3, [3.1, 1.4, 1.4, 1.4], { rowH: .68, fs: 16, right: true });
  T(s, 'Track together', 8.5, 1.7, 4.2, .4, { fontSize: 18, bold: true });
  T(s, ['Lead time, from spec to production', 'Review turnaround, 90th percentile', 'Change failure rate', 'Unreviewed merges above tier 0', 'Rework within 30 days', 'Total incident load', 'Cost per surviving change'].map((t, i) => ({ text: t, options: { bullet: true, breakLine: i < 6, paraSpaceAfter: 8 } })), 8.5, 2.2, 4.2, 3.6);
  src(s, 'Invented figures that show the calculation, not results from a real team.'); }

{ const s = slide('Prove it on one repo in 90 days, then expand', 'D1: baseline recorded, agents can build and test unaided, permissions tested. D2: every task has criteria, review turnaround no worse, scans and agent review on every change. D3: lead time better, failure rate and incident load no worse, no unreviewed changes above tier 0. If a decision point fails, fix that first instead of adding agents.');
  const gx = 4.7, gw = 8.03 / 13; for (let w = 0; w < 13; w++) { if (w % 2 === 0) s.addShape(S.RECTANGLE, { x: gx + w * gw, y: 1.85, w: gw, h: 3.35, fill: { color: SOFT }, line: { color: SOFT, width: .25 } }); T(s, String(w + 1), gx + w * gw, 1.5, gw, .3, { fontSize: 12, color: MUT, align: 'center' }); }
  T(s, 'Week', 3.7, 1.5, .85, .3, { fontSize: 12, color: MUT, align: 'right' });
  [['Baseline metrics, pick the repo', 1, 2], ['Instructions, sandbox, permissions', 2, 4], ['Testable criteria on every task', 3, 13], ['Security scans and agent review', 5, 8], ['Risk tiers enforced', 6, 9], ['Tier 0 automatic merges, sampled', 9, 13], ['Second repo prepared', 11, 13]].forEach(([n, a, b], i) => { const y = 1.95 + i * .46; T(s, n, .6, y, 4, .32, { fontSize: 14, valign: 'middle' }); s.addShape(S.ROUNDED_RECTANGLE, { rectRadius: .05, x: gx + (a - 1) * gw + .03, y: y + .02, w: (b - a + 1) * gw - .06, h: .28, fill: { color: SL }, line: { color: SL, width: .25 } }); });
  [[4, 'D1'], [8, 'D2'], [13, 'D3']].forEach(([w, l]) => { const x = gx + w * gw - (w === 13 ? .27 : 0); seg(s, x, 1.85, x, 5.2, false, HU); gate(s, l, x, 5.4); });
  T(s, 'Decision points', .6, 5.23, 3, .34, { fontSize: 14, bold: true, valign: 'middle' });
  [['D1', 'Agents build and test unaided'], ['D2', 'Review is no slower than baseline'], ['D3', 'Faster, with no more incidents']].forEach(([a, b], i) => T(s, [{ text: a + '  ', options: { bold: true } }, { text: b }], .6 + i * 4.14, 6.05, 3.95, .4, { fontSize: 15 })); }

{ const s = slide('Three things to do this week', 'Close by asking for names against each action. The PDF has the spec template, instructions file example, full tier table, troubleshooting guide and maturity self-assessment.', 'Closing');
  [['Record a baseline', 'Lead time, review turnaround, change failure rate and incidents for one repo'], ['Write one testable spec', 'Take the next real task and give it criteria, limits, a tier and an owner'], ['Agree the tier 3 list', 'Name the changes that agents may only draft, and who approves them']]
    .forEach(([a, b], i) => { const x = .7 + i * 4.1; s.addShape(S.ROUNDED_RECTANGLE, { rectRadius: .08, x, y: 2.2, w: 3.75, h: 3.2, fill: { color: BG }, line: { color: BG, width: .5 } }); s.addShape(S.DIAMOND, { x: x + .3, y: 2.5, w: .64, h: .64, fill: { color: HU }, line: { color: HU, width: .5 } }); T(s, String(i + 1), x + .3, 2.5, .64, .64, { bold: true, color: BG, align: 'center', valign: 'middle' }); T(s, a, x + .3, 3.35, 3.2, .4, { fontSize: 20, bold: true }); T(s, b, x + .3, 3.85, 3.2, 1.3, { fontSize: 16, color: MUT }); });
  T(s, 'Full playbook, templates and sources: AI-native-SDLC-playbook.pdf', .7, 6.2, 11.9, .4, { fontSize: 16, color: BG }); }

section('Sources');
{ const s = slide('Sources', 'Web sources were read in December 2026. The Stack Overflow survey is cited in the PDF, not in this deck.');
  const L = [['Faros AI, The Acceleration Whiplash, 2026', 'https://www.faros.ai/research/ai-acceleration-whiplash'], ['Faros AI, The Speed Trap: 8 takeaways, September 2026', 'https://www.faros.ai/blog/ai-speed-trap-takeaways'], ['METR, early-2025 randomized trial', 'https://metr.org/blog/2025-07-10-early-2025-ai-experienced-os-dev-study/'], ['METR, February 2026 update', 'https://metr.org/blog/2026-02-24-uplift-update/'], ['Veracode, Spring 2026 GenAI code security update', 'https://www.veracode.com/blog/spring-2026-genai-code-security/'], ['Veracode, 2026 GenAI Code Security Report, July 2026', 'https://www.veracode.com/blog/2026-genai-code-security-report-ai-risk']];
  L.forEach(([a, u], i) => T(s, [{ text: a, options: { bold: true, breakLine: true } }, { text: u.replace(/https:\/\/(www\.)?/, ''), options: { hyperlink: { url: u }, fontSize: 14 } }], .6, 1.4 + i * .68, 12.1, .58, { fontSize: 15 }));
  T(s, [{ text: 'Faros AI and Veracode sell products related to their findings. The operating model, tiers, thresholds and rollout plan are this playbook’s recommendations, not findings from these sources.', options: { breakLine: true } }, { text: 'This is an independent project, not affiliated with, sponsored by or endorsed by any organization named in it.', options: { bold: true } }], .6, 5.7, 12.1, 1, { fontSize: 14, color: MUT, paraSpaceAfter: 4 }); }

async function workbook(chartXml) {
  const pts = (x, tag) => [...((x.match(new RegExp(`<c:${tag}>[\\s\\S]*?</c:${tag}>`)) || [''])[0]).matchAll(/<c:pt idx="\d+">\s*<c:v>([^<]*)<\/c:v>/g)].map(m => m[1]);
  const series = chartXml.match(/<c:ser>[\s\S]*?<\/c:ser>/g), cats = pts(series[0], 'cat'), vals = series.map(x => pts(x, 'val'));
  const str = (ref, t) => `<c r="${ref}" t="inlineStr"><is><t>${t}</t></is></c>`, col = i => String.fromCharCode(66 + i);
  const rows = [str('A1', 'Category') + series.map((x, i) => str(col(i) + 1, pts(x, 'tx')[0])).join(''), ...cats.map((c, r) => str('A' + (r + 2), c) + vals.map((v, i) => `<c r="${col(i)}${r + 2}"><v>${v[r]}</v></c>`).join(''))];
  const H = '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>', M = 'http://schemas.openxmlformats.org/spreadsheetml/2006/main', R = 'http://schemas.openxmlformats.org/officeDocument/2006/relationships', PR = 'http://schemas.openxmlformats.org/package/2006', CT = 'application/vnd.openxmlformats-officedocument.spreadsheetml', o = { createFolders: false }, w = new JSZip();
  w.file('[Content_Types].xml', `${H}<Types xmlns="${PR}/content-types"><Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/><Default Extension="xml" ContentType="application/xml"/><Override PartName="/xl/workbook.xml" ContentType="${CT}.sheet.main+xml"/><Override PartName="/xl/worksheets/sheet1.xml" ContentType="${CT}.worksheet+xml"/><Override PartName="/xl/styles.xml" ContentType="${CT}.styles+xml"/></Types>`, o);
  w.file('_rels/.rels', `${H}<Relationships xmlns="${PR}/relationships"><Relationship Id="rId1" Type="${R}/officeDocument" Target="xl/workbook.xml"/></Relationships>`, o);
  w.file('xl/workbook.xml', `${H}<workbook xmlns="${M}" xmlns:r="${R}"><sheets><sheet name="Sheet1" sheetId="1" r:id="rId1"/></sheets></workbook>`, o);
  w.file('xl/_rels/workbook.xml.rels', `${H}<Relationships xmlns="${PR}/relationships"><Relationship Id="rId1" Type="${R}/worksheet" Target="worksheets/sheet1.xml"/><Relationship Id="rId2" Type="${R}/styles" Target="styles.xml"/></Relationships>`, o);
  w.file('xl/styles.xml', `${H}<styleSheet xmlns="${M}"><fonts count="1"><font><sz val="11"/><name val="Arial"/></font></fonts><fills count="2"><fill><patternFill patternType="none"/></fill><fill><patternFill patternType="gray125"/></fill></fills><borders count="1"><border/></borders><cellStyleXfs count="1"><xf/></cellStyleXfs><cellXfs count="1"><xf xfId="0"/></cellXfs></styleSheet>`, o);
  w.file('xl/worksheets/sheet1.xml', `${H}<worksheet xmlns="${M}"><sheetData>${rows.map((r, i) => `<row r="${i + 1}">${r}</row>`).join('')}</sheetData></worksheet>`, o);
  return w.generateAsync({ type: 'nodebuffer', compression: 'DEFLATE' });
}

(async () => {
  await p.writeFile({ fileName: OUT });
  const z = await JSZip.loadAsync(fs.readFileSync(OUT)); // pptxgenjs cannot write theme colors, so set them here
  for (const f of Object.keys(z.files).filter(f => /^ppt\/theme\/theme\d+\.xml$/.test(f))) {
    let x = await z.file(f).async('string'); const { name, ...cols } = THEME;
    x = x.replace(/<a:clrScheme[\s\S]*?<\/a:clrScheme>/, `<a:clrScheme name="${name}">` + ['dk1', 'lt1', 'dk2', 'lt2', 'accent1', 'accent2', 'accent3', 'accent4', 'accent5', 'accent6', 'hlink', 'folHlink'].map(k => `<a:${k}><a:srgbClr val="${cols[k]}"/></a:${k}>`).join('') + '</a:clrScheme>');
    z.file(f, x); }
  const dropFolders = zip => Object.keys(zip.files).filter(f => zip.files[f].dir).forEach(f => { delete zip.files[f]; });
  // pptxgenjs points bar and line charts at a third axis that it never declares
  for (const f of Object.keys(z.files).filter(f => /^ppt\/charts\/chart\d+\.xml$/.test(f))) {
    const x = await z.file(f).async('string'), known = new Set([...x.matchAll(/<c:(?:cat|val|ser|date)Ax>\s*<c:axId val="(\d+)"/g)].map(m => m[1]));
    // Keynote rejects the workbook pptxgenjs embeds and then draws no chart, so write a minimal one from the same data
    const rel = await z.file(f.replace('charts/', 'charts/_rels/') + '.rels').async('string');
    z.file('ppt/embeddings/' + rel.match(/embeddings\/([^"]+\.xlsx)/)[1], await workbook(x));
    z.file(f, x.replace(/<c:axId val="(\d+)"\/>/g, (m, id) => known.has(id) ? m : '')); }
  dropFolders(z);
  fs.writeFileSync(OUT, await z.generateAsync({ type: 'nodebuffer', compression: 'DEFLATE' })); console.log('wrote', OUT);
})();
