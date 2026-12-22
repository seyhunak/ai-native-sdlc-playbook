"""Builds build/playbook.html, which render.js prints to PDF. Run from the repo root."""
import html, math, os
INK,MUT,LINE,SOFT='#141a26','#566072','#d5dae3','#f2f4f8'
AG,HU='#1f55d6','#e8590c'; AGS,HUS='#e6edfc','#fdeadf'; S1,S2='#a3adbd','#2f3a4f'

def fo(x,y,w,h,t,cls=''):
    return f'<foreignObject x="{x}" y="{y}" width="{w}" height="{h}"><div xmlns="http://www.w3.org/1999/xhtml" class="fo {cls}" style="height:{h}px"><span>{t}</span></div></foreignObject>'
def box(x,y,w,h,t,fill,stroke,cls=''):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="5" fill="{fill}" stroke="{stroke}" stroke-width="1.2"/>'+fo(x+5,y+2,w-10,h-4,t,cls)
def tx(x,y,t,a='start',s=11.5,f=INK,w=400): return f'<text x="{x}" y="{y}" text-anchor="{a}" font-size="{s}" fill="{f}" font-weight="{w}">{t}</text>'
def ln(x1,y1,x2,y2,c=MUT,w=1.4): return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{c}" stroke-width="{w}" marker-end="url(#a)"/>'
def path(d,c=MUT,w=1.4): return f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}" marker-end="url(#a)"/>'
def dia(x,y,r,f=HU,t=''): return f'<path d="M{x} {y-r}L{x+r} {y}L{x} {y+r}L{x-r} {y}Z" fill="{f}"/>'+(tx(x,y+4,t,'middle',11,'#fff',700) if t else '')
DEFS=f'<defs><marker id="a" viewBox="0 0 8 8" refX="7" refY="4" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L8 4L0 8Z" fill="{MUT}"/></marker></defs>'
def svg(h,c,label,w=674): return f'<svg viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-label="{html.escape(label)}">{DEFS}{c}</svg>'
def fig(title,s,cap=''): return f'<figure><figcaption class="ft">{title}</figcaption>{s}'+(f'<div class="cap">{cap}</div>' if cap else '')+'</figure>'
def bar(x,y,w,h,f):
    r=min(4,w/2); return f'<path d="M{x} {y}H{x+w-r}Q{x+w} {y} {x+w} {y+r}V{y+h-r}Q{x+w} {y+h} {x+w-r} {y+h}H{x}Z" fill="{f}"/>'
def table(head,rows,widths,cls=''):
    c=''.join(f'<col style="width:{w}%">' for w in widths)
    o=f'<table class="{cls}"><colgroup>{c}</colgroup><thead><tr>'+''.join(f'<th scope="col">{h}</th>' for h in head)+'</tr></thead><tbody>'
    for r in rows: o+=f'<tr><th scope="row">{r[0]}</th>'+''.join(f'<td>{v}</td>' for v in r[1:])+'</tr>'
    return o+'</tbody></table>'
P=[]
def page(body,sec=''):
    n=len(P)+1
    P.append(f'<section class="page"><div class="body">{body}</div><footer><span>AI-native SDLC playbook</span><span>{sec}</span><span>{n}</span></footer></section>')
def h1(i,t): return f'<h1 id="s{i}">{i}. {t}</h1>'
KEY=f'<div class="key"><span><i style="background:{HU}"></i>People decide</span><span><i style="background:{AG}"></i>Agents execute</span></div>'

# ---------- 1 cover
cx,cy,R=397,735,232
names=['Intent','Spec','Plan','Build','Verify','Release','Operate']; hum={0,1,2,4,5,6}
c=f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="none" stroke="#fff" stroke-width="26"/>'
for i,n in enumerate(names):
    a=-math.pi/2+i*2*math.pi/7; x,y=cx+R*math.cos(a),cy+R*math.sin(a)
    if i in hum: c+=f'<path d="M{x} {y-34}L{x+34} {y}L{x} {y+34}L{x-34} {y}Z" fill="{HU}" stroke="{AG}" stroke-width="7"/>'
    else: c+=f'<circle cx="{x}" cy="{y}" r="22" fill="{AG}" stroke="#fff" stroke-width="7"/>'
    lx,ly=cx+(R-58)*math.cos(a),cy+(R-58)*math.sin(a)
    anc='middle' if abs(math.cos(a))<.3 else ('end' if math.cos(a)>0 else 'start')
    c+=f'<text x="{lx}" y="{ly+7}" text-anchor="{anc}" font-size="21" font-weight="600" fill="#fff" style="font-family:Archivo">{n}</text>'
P.append(f'''<section class="page cover"><svg viewBox="0 0 794 1123" width="794" height="1123" aria-hidden="true">{c}</svg>
<div class="ct"><h1>The AI-native SDLC playbook</h1><p>How to run software delivery when agents do most of the execution and people own the decisions</p></div>
<div class="cb"><span><i class="d"></i>People hold a decision</span><span><i class="o"></i>Agents run the step</span><span class="r">December 2026</span></div></section>''')

# ---------- 2 summary
toc=[('1','What the evidence says',3),('2','The operating model',5),('3','Specs that agents can act on',7),('4','Context as infrastructure',8),('5','Build and verify',9),('6','Review capacity',10),('7','Risk tiers',11),('8','Permissions and security',12),('9','Roles and decision rights',13),('10','Metrics',14),('11','The first 90 days',15),('12','Diagnose and assess',16)]
page(f'''<h1 class="plain">The short version</h1>
<p class="lead">Agents have made code cheap to write. They have not made it cheap to know whether the code is right. An AI-native software development lifecycle (SDLC) is built around that second problem.</p>
<p>AI-assisted teams keep their existing process and type less. AI-native teams redesign the process: agents carry out most of the work between decision points, and people concentrate on intent, limits and judgment. This playbook explains how to make that change without trading speed for incidents.</p>
<h2>Five rules</h2>
<ol class="rules">
<li><b>Scale verification before generation.</b> If checks and reviewers are already full, more code only lengthens the queue.</li>
<li><b>Start every change with testable criteria.</b> An agent cannot reliably meet a goal that nobody could test.</li>
<li><b>Treat context like code.</b> Conventions, decisions and constraints live in the repo, have owners and are reviewed.</li>
<li><b>Match human attention to risk.</b> A docs fix and a payments change should not wait in the same line.</li>
<li><b>Measure what survives.</b> Count changes that reach production and stay there, not lines or pull requests produced.</li></ol>
<div class="two"><div><h2>Who this is for</h2><p>Engineering leaders, tech leads and platform teams with at least one repo in production. Sections 1 and 2 make the case. Sections 3 to 8 are working practice. Sections 9 to 12 cover rollout.</p><h2>How to read the diagrams</h2>{KEY}<p>The two colors mean the same thing throughout. Orange is a decision a named person holds. Blue is work an agent performs.</p></div>
<nav><h2>Contents</h2>'''+''.join(f'<a href="#s{a}"><span>{a}. {b}</span><span>{p}</span></a>' for a,b,p in toc)+'''<a href="#src"><span>Checklist and sources</span><span>17</span></a></nav></div>''','Summary')

# ---------- 3 evidence
rows=[('PRs merged without review',31.3,76.3),('Average PR size',51,71.8),('Monthly incidents',57.9,125.4),('Incidents per PR',242.7,14.5)]
x0,sc=190,1.72; g=''
for v in (0,50,100,150,200,250): g+=f'<line x1="{x0+v*sc}" y1="26" x2="{x0+v*sc}" y2="238" stroke="{LINE}" stroke-width="1"/>'+tx(x0+v*sc,254,f'+{v}%' if v else '0','middle',11,MUT)
for i,(n,a,b) in enumerate(rows):
    y=36+i*51; g+=tx(x0-12,y+22,n,'end',12.5,INK,600)+bar(x0,y,a*sc,16,S1)+bar(x0,y+18,b*sc,16,S2)+tx(x0+a*sc+6,y+12.5,f'+{a:g}%')+tx(x0+b*sc+6,y+30.5,f'+{b:g}%',w=700)
g+=f'<rect x="{x0}" y="4" width="11" height="11" rx="2" fill="{S1}"/>'+tx(x0+17,14,'Spring 2026: moving from low to high AI use')+f'<rect x="{x0+262}" y="4" width="11" height="11" rx="2" fill="{S2}"/>'+tx(x0+279,14,'September 2026: deepening use')
page(h1(1,'What the evidence says')+f'''
<p class="lead">AI use is close to universal. The gains are real but uneven, and the strain shows up downstream of the code.</p>
<p>In Google’s 2025 DORA survey of nearly 5,000 technology professionals, 90% used AI at work, and AI adoption was linked to higher delivery throughput.<sup>1</sup> In Stack Overflow’s 2026 survey of 30,903 people, 66% used coding assistants or agents and 17% used no AI tools.<sup>2</sup> Whether to adopt is mostly settled. How to absorb the output is not.</p>
<h2>Single changes got safer, but the system carries more load</h2>
<p>Faros AI, which sells engineering analytics, published two telemetry studies in 2026, each covering about 22,000 developers in 4,000 teams.<sup>3,4</sup> Read together, they show the problem moving. Pull requests are shortened to PRs in the chart.</p>
{fig('Change associated with higher AI use, two editions of the same research',svg(262,g,'Grouped bars. PRs merged without review rose 31.3 then 76.3 percent; PR size 51 then 71.8; monthly incidents 57.9 then 125.4; incidents per PR 242.7 then 14.5.'),'Source: Faros AI.<sup>3,4</sup> The editions measure different transitions, so read them as two snapshots, not a trend line. The findings are correlations.')}
<p>The increase in incidents per PR fell from 243% to 15%. Yet monthly incidents were up 125%, because far more changes were moving through. The increase in unreviewed merges more than doubled between editions, and time in QA was up 301%.<sup>4</sup></p>
<div class="call"><b>What this means for you.</b> The scarce resource is now verification: tests, review, QA and operations. The rest of this playbook is about expanding it and spending it well.</div>''','What the evidence says')

# ---------- 4 evidence 2
sc=4.6; X=lambda v:446+v*sc; m=''
for v in (-40,-20,0,20,40): m+=f'<line x1="{X(v)}" y1="24" x2="{X(v)}" y2="146" stroke="{MUT if v==0 else LINE}" stroke-width="1"/>'+tx(X(v),163,f'{v:+d}%'.replace('-','−') if v else 'No change','middle',11,MUT)
m+=tx(X(-3),14,'← Faster with AI','end',11.5,INK,600)+tx(X(3),14,'Slower with AI →','start',11.5,INK,600)
for i,(n,s,e,l,hh) in enumerate([('Early 2025 study','16 developers',19,2,39),('Late 2025, returning','10 developers',-18,-38,9),('Late 2025, newly recruited','47 developers',-4,-15,9)]):
    y=46+i*40; m+=tx(0,y,n,s=12.5,w=600)+tx(0,y+15,s,s=11,f=MUT)+f'<line x1="{X(l)}" y1="{y+2}" x2="{X(hh)}" y2="{y+2}" stroke="{S1}" stroke-width="5" stroke-linecap="round"/><circle cx="{X(e)}" cy="{y+2}" r="6" fill="{S2}" stroke="#fff" stroke-width="2"/>'+tx(X(e),y-9,f'{e:+d}%'.replace('-','−'),'middle',12,INK,700)
def hb(rows,ox,lab,wid):
    o=f'<line x1="{ox+lab}" y1="24" x2="{ox+lab}" y2="142" stroke="{MUT}" stroke-width="1"/>'; k=wid/100
    for i,(n,v) in enumerate(rows): y=30+i*28; o+=tx(ox+lab-9,y+14,n,'end',12)+bar(ox+lab,y,v*k,19,S2)+tx(ox+lab+v*k+6,y+14,f'{v}%',w=700)
    return o
v=tx(0,13,'By type of weakness',s=12.5,w=600)+hb([('Weak cryptography',86),('SQL injection',82),('Cross-site scripting',15),('Log injection',13)],0,122,170)+tx(362,13,'By language',s=12.5,w=600)+hb([('Python',62),('C#',58),('JavaScript',57),('Java',29)],362,72,170)
page(f'''<h2 class="first">Speed-ups depend on the setting, and feelings are a poor guide</h2>
<p>METR ran a randomized trial with experienced open-source developers in early 2025. Tasks took 19% longer when AI was allowed, although the developers believed they had been 20% faster.<sup>5</sup> A follow-up with newer tools points toward a speed-up, but its ranges include zero.<sup>6</sup></p>
{fig('Change in task completion time when AI is allowed',svg(170,m,'Estimates and confidence intervals: early 2025 plus 19 percent, 2 to 39; returning developers minus 18, minus 38 to 9; new recruits minus 4, minus 15 to 9.'),'Dots are estimates and bands are confidence intervals. Source: METR.<sup>5,6</sup> METR calls the later data weak evidence, because many developers declined to work without AI, and says the true speed-up could be much higher.')}
<h2>Working code is not the same as safe code</h2>
<p>Veracode tests models on 80 coding tasks with no security instructions. Overall, 55% of outputs passed in spring 2026 and 56% in summer, against 55% in its first report.<sup>7,8</sup> The average hides a split: models avoid some flaws and usually miss others.</p>
{fig('Share of AI-generated code that passed the security check, spring 2026',svg(146,v,'Pass rates. Weak cryptography 86, SQL injection 82, cross-site scripting 15, log injection 13. Python 62, C sharp 58, JavaScript 57, Java 29.'),'Source: Veracode, which sells code security tools.<sup>7</sup> Higher is better.')}
<h2>What to take from this</h2>
<ul><li><b>Baseline your own numbers.</b> Published averages will not predict your result, and self-reported speed is unreliable.</li>
<li><b>Make checking easy.</b> In Stack Overflow’s survey, about 7% trusted AI output for important work decisions, while 48% trusted it when they could easily verify it.<sup>2</sup></li>
<li><b>Automate security checks for the flaws models miss.</b> Pass rates have barely moved, so do not wait for a better model to fix them.</li></ul>''','What the evidence says')

# ---------- 5 operating model
col=[60+i*89.5 for i in range(7)]; W=73
pe=['Set goal and limits','Approve criteria','Approve plan if risk is high','','Review by risk tier','Own the go or no-go','Own incidents']
ag=['Gather evidence and prior work','Draft spec, list open questions','Split into small tasks','Write code and tests in isolation','Run checks, attach evidence','Stage rollout, watch signals','Triage, draft fixes']
s=f'<rect x="0" y="30" width="674" height="84" rx="6" fill="{HUS}"/><rect x="0" y="168" width="674" height="84" rx="6" fill="{AGS}"/>'+tx(8,76,'People',w=700,s=12.5)+tx(8,214,'Agents',w=700,s=12.5)
gate={1:'G1',2:'G2',4:'G3',5:'G4'}
for i in range(7):
    mx=col[i]+W/2
    s+=tx(mx,19,names[i],'middle',13,INK,700)
    if pe[i]: s+=box(col[i],40,W,64,pe[i],'#fff',HU)
    s+=box(col[i],178,W,64,ag[i],'#fff',AG)
    if i<6: s+=ln(col[i]+W,210,col[i]+88.5,210)
    if i in gate: s+=f'<line x1="{mx}" y1="178" x2="{mx}" y2="106" stroke="{MUT}" stroke-width="1.4" marker-end="url(#a)"/>'+dia(mx,141,15,HU,gate[i])
    elif i==0: s+=ln(mx,104,mx,176)
    elif i==6: s+=ln(mx,178,mx,106)
s+=path(f'M{col[6]+W/2} 242V278H{col[0]+W/2}V244')+f'<rect x="196" y="268" width="296" height="20" fill="#fff"/>'+tx(344,282,'Incidents become tests. Lessons update the context.','middle',12,INK,600)
page(h1(2,'The operating model')+f'''
<p class="lead">Work moves through agents by default and stops at four gates. At each gate, a person accepts or rejects evidence.</p>
{fig('The lifecycle: who acts, and where a person must decide',svg(294,s,'Swimlane of seven phases with people and agent lanes, four gates at spec, plan, verify and release, and a feedback loop from operate to intent.'),'G1 criteria approved. G2 plan approved, for tiers 2 and 3. G3 change accepted. G4 release approved. Section 7 defines the tiers and which gates run automatically for low-risk work.')}
<h2>What actually changes</h2>
{table(['','AI-assisted','AI-native'],[
['Unit of work','A ticket that a developer interprets','A spec with criteria that a machine can check'],
['Developer’s main job','Write code, with suggestions','Frame work, direct agents and judge results'],
['Parallelism','One branch per person','Several isolated agent tasks, capped by review capacity'],
['Tests','Often written after the code','Written from the criteria, before or alongside the code'],
['Review','Every change gets similar scrutiny','Automated first, then human attention by risk'],
['Knowledge','In people’s heads and wikis','Versioned in the repo and loaded by agents'],
['Incidents','Fixed, then documented','Fixed, then turned into a test or a rule']],[20,36,44])}
<div class="call"><b>Keep the gates few.</b> A gate is useful only if someone could realistically say no. If a gate has not rejected anything in a quarter, automate it or remove it.</div>''','The operating model')

# ---------- 6
page(f'''<h2 class="first">Phase by phase</h2><p>Use this table as the default contract for each phase. A phase is finished when the evidence in the last column exists, not when someone says it is done.</p>
{table(['Phase','Agents do','People decide','Evidence to move on'],[
['Intent','Collect usage data, support themes and related past work','Which problem matters, what is out of scope, what it is worth','One-paragraph goal with a measurable outcome and a named owner'],
['Spec','Draft criteria, find contradictions, list edge cases and open questions','Whether the criteria describe the right behavior','Numbered acceptance criteria, risk tier assigned, no open blocking questions'],
['Plan','Read the code, propose an approach, split work into small changes','Whether the approach fits the architecture (tiers 2 and 3)','Task list in which each task maps to criteria and can be merged alone'],
['Build','Write code and tests in an isolated branch, then self-correct until checks pass','When to stop an agent that is going in circles','Passing build, small diff, short note on choices made'],
['Verify','Run tests, security scans and an independent agent review','Whether to accept the change, with depth set by tier','Every criterion linked to a passing test or a recorded check'],
['Release','Deploy in stages, compare signals with the baseline, roll back on breach','Whether to release (tier 3), and what counts as a breach','Healthy signals at each stage and a rollback that has been tried'],
['Operate','Group alerts, find the likely cause, draft a fix and a regression test','Severity, customer communication, whether to ship the fix','Incident closed with a new test, rule or context update']],[10,33,28,29])}
<h2>Three working principles</h2>
<p><b>Small batches matter more now.</b> Agents produce large changes easily, and large changes are harder to review, test and undo. Split by behavior, not by file. If the author cannot explain a change to a reviewer in ten minutes, it is too big.</p>
<p><b>Keep the author and the checker separate.</b> An agent reviewing its own work shares its own blind spots. Start the review in a fresh context, with the spec and the diff but without the author’s reasoning.</p>
<p><b>Limit work in progress.</b> Running ten agents is easy. Judging ten results is not. Start with two or three parallel tasks per engineer, and raise the limit only while review turnaround holds steady.</p>''','The operating model')

# ---------- 7 specs
page(h1(3,'Specs that agents can act on')+f'''
<p class="lead">A vague ticket used to cost a conversation. With agents it can cost a finished, plausible and wrong implementation.</p>
<p>A useful spec is short. It states the outcome, the limits and how to tell whether the work is done. It leaves the implementation open unless a specific approach is required.</p>
<div class="two"><div><h2>Template</h2><pre>
<b>Goal</b>
Who needs what, and why now.

<b>Acceptance criteria</b>
AC1  Given ... when ... then ...
AC2  ...

<b>Limits</b>
Must not change: ...
Performance, privacy, cost: ...

<b>Out of scope</b>
...

<b>Risk tier</b>   T0 | T1 | T2 | T3
<b>Owner</b>       a named person
<b>Rollback</b>    how to undo this</pre></div>
<div><h2>Filled in</h2><pre>
<b>Goal</b>
Customers on slow networks get
charged twice when they retry.

<b>Acceptance criteria</b>
AC1  Given a repeated request with
     the same key, when it arrives
     within 24 h, then return the
     first result and charge once.
AC2  Given a new key, then charge
     as today.
<b>Limits</b>
Must not change: public API fields
Added latency: under 20 ms at p95
<b>Out of scope</b>
Refund flow
<b>Risk tier</b>   T3 (payments)
<b>Owner</b>       Payments tech lead
<b>Rollback</b>    feature flag off</pre></div></div>
<h2>Turning weak criteria into testable ones</h2>
{table(['Weak','Testable','Why it matters'],[
['“Handle errors properly”','If the provider times out, show a retry option and keep the form contents','The agent would have to guess which errors and what “properly” means'],
['“Make search fast”','Results return in under 300 ms at p95 with 1 million records','Gives the agent a target it can measure itself against'],
['“Should be secure”','A user requesting another account’s invoice receives a 404','Turns a wish into an access-control test'],
['“Clean up this module”','Behavior is unchanged, all existing tests pass, no public function signature changes','Stops a tidy-up from turning into a redesign']],[23,43,34])}
<p class="small">p95 is the 95th percentile: 95% of requests are at least this fast.</p>
<div class="call"><b>Gate G1 test.</b> Ask someone who did not write the spec to describe a result that meets every criterion but would still be wrong. If they can, add the missing criterion.</div>''','Specs')

# ---------- 8 context
lay=[('Task','The spec, relevant files, failing test','Changes every task'),('Component','Local conventions, data model, known traps','Changes monthly'),('Repo','Commands, architecture map, decision records','Changes quarterly'),('Organization','Security rules, approved tools, risk tiers','Changes rarely')]
s=''
for i,(a,b,d) in enumerate(lay):
    x=108-i*36; w=290+i*72; y=4+i*48
    f=[AG,'#4a74da','#b9ccf5','#dfe8fb'][i]; t='#fff' if i<2 else INK
    s+=f'<rect x="{x}" y="{y}" width="{w}" height="44" rx="5" fill="{f}"/>'+tx(x+w/2,y+19,a,'middle',13,t,700)+tx(x+w/2,y+35,b,'middle',11.5,t)
    s+=tx(674,y+27,d,'end',11.5,MUT)
page(h1(4,'Context as infrastructure')+f'''
<p class="lead">Agents know a great deal about software and nothing about your decisions. Whatever is not written down will be guessed.</p>
{fig('The context stack: put each fact in the narrowest layer where it is true',svg(196,s,'Four stacked layers: task, component, repo, organization, from most to least frequently changing.'))}
<p>More context is not always better. Long, stale or contradictory instructions dilute the ones that matter. Keep the always-loaded file to about a page and link to detail that agents can open when they need it.</p>
<div class="two"><div><h2>An agent instructions file</h2><pre>
# Billing service
<b>Commands</b>
test: make test   (run before done)
lint: make lint

<b>Architecture</b>
api/ calls domain/, never reverse
Decisions: docs/decisions/

<b>Rules</b>
- Store money as integer cents
- No new dependency unapproved
- Never edit applied migrations
- Never weaken a test to pass

<b>Done means</b>
All criteria tested, lint clean,
diff under 400 lines, notes written</pre></div>
<div><h2>What belongs in it</h2><ul><li><b>Commands</b> the agent should run, exactly as typed</li><li><b>Rules</b> that a competent newcomer would break</li><li><b>Pointers</b> to decisions and examples worth copying</li><li><b>A definition of done</b> that can be checked</li></ul>
<h2>What does not</h2><ul><li>Anything a linter or test can enforce. Enforce it there.</li><li>General advice such as “write clean code”</li><li>Secrets, credentials or customer data</li></ul></div></div>
<h2>Keep it healthy</h2>
{table(['Trigger','Action','Owner'],[
['An agent makes the same mistake twice','Add a lint rule or test. If neither can catch it, add one line of context.','Engineer who noticed'],
['A design decision is made','Record the choice, the reason and the rejected options in the repo','Tech lead'],
['Each quarter','Delete rules that no longer apply, then re-run a sample of past tasks to check for regressions','Repo owner']],[27,53,20])}''','Context')

# ---------- 9 build verify
s=''
for x,t in [(0,'Read spec and context'),(136,'Plan a small change'),(272,'Edit code and tests'),(408,'Run checks')]: s+=box(x,44,112,52,t,AGS,AG,'b')
for x in (112,248,384): s+=ln(x,70,x+23,70)
s+=ln(520,70,543,70)+box(545,44,128,52,'Independent agent review',AGS,AG,'b')
s+=path('M464 44V20H328V42')+tx(396,13,'Checks fail: fix and retry','middle',11.5,INK,600)
s+=path('M609 96V132')+dia(609,151,17,HU,'G3')+tx(582,155,'Accepted by tier','end',11.5,INK,600)
s+=path('M464 96V134H300')+box(150,112,148,44,'Stop after 3 failed tries and ask a person',HUS,HU)
page(h1(5,'Build and verify')+f'''
<p class="lead">An agent with a fast, honest test suite can correct itself. An agent without one hands its mistakes to your reviewers.</p>
{fig('The inner loop',svg(172,s,'Agent reads spec, plans, edits, runs checks with a retry loop, goes to independent review and then gate G3. After three failed tries it escalates to a person.'),'The retry limit is a starting point. The aim is to stop an agent before it starts working around the checks.')}
<h2>The verification ladder</h2>
<p>Run the cheapest checks first. Each rung stops a class of problem from reaching the more expensive rung after it.</p>
{table(['Rung','What it catches','When it runs','Blocks merge?'],[
['1. Types, lint, build','Broken syntax, wrong interfaces, banned patterns','On every agent edit','Yes'],
['2. Unit and criteria tests','Behavior that does not match the spec','On every agent edit','Yes'],
['3. Security and dependency scans','Injection, cross-site scripting, leaked secrets, risky or invented packages','On every pull request','Yes, for high severity'],
['4. Integration and contract tests','Breakage between services','On every pull request','Yes'],
['5. Independent agent review','Missed criteria, logic errors, needless complexity','On every pull request','Yes, until each finding is resolved'],
['6. Human review','Wrong intent, poor fit, unacceptable risk','By tier','Yes, for tiers 1 to 3'],
['7. Staged rollout','Problems that only real traffic reveals','Tiers 2 and 3','No, it triggers rollback']],[27,38,17,18])}
<h2>Guard the tests themselves</h2>
<p>When agents write both the code and the tests, a passing suite can prove very little. Four habits keep it meaningful:</p>
<ul><li>Derive tests from the acceptance criteria, and confirm that each new test fails before the code is written.</li>
<li>Treat any deleted, skipped or loosened test as at least a tier 1 change that a person must see.</li>
<li>Seed deliberate faults now and then, and check that the suite catches them.</li>
<li>Remove flaky tests quickly. A signal that fails at random teaches agents and people to ignore it.</li></ul>''','Build and verify')

# ---------- 10 capacity
ox,oy,pw,ph=52,226,600,200; Xq=lambda r:ox+(r-.3)/.7*pw; Yq=lambda v:oy-v/20*ph
q=''
for v in (0,5,10,15,20): q+=f'<line x1="{ox}" y1="{Yq(v)}" x2="{ox+pw}" y2="{Yq(v)}" stroke="{MUT if v==0 else LINE}" stroke-width="1"/>'+tx(ox-9,Yq(v)+4,f'{v}×' if v else '0','end',11,MUT)
for r in (30,40,50,60,70,80,90,100): q+=tx(Xq(r/100),oy+17,f'{r}%','middle',11,MUT)
q+='<path d="M'+'L'.join(f'{Xq(r):.1f} {Yq(1/(1-r)):.1f}' for r in [.3+i*.005 for i in range(131)])+f'" fill="none" stroke="{S2}" stroke-width="2.5" stroke-linejoin="round"/>'
for r,l in ((.5,'2×'),(.8,'5×'),(.92,'12.5×'),(.95,'20×')):
    q+=f'<circle cx="{Xq(r):.1f}" cy="{Yq(1/(1-r)):.1f}" r="5.5" fill="{S2}" stroke="#fff" stroke-width="2"/>'+tx(round(Xq(r)-10,1),round(Yq(1/(1-r))-(1 if r>.9 else 8)+(5 if r>.9 else 0),1),l,'end',12.5,INK,700)
q+=tx(ox+pw/2,oy+36,'Share of review capacity in use','middle',11.5,INK,600)+tx(0,12,'Turnaround, as a multiple of hands-on review time',s=11.5,w=600)
page(h1(6,'Review capacity')+f'''
<p class="lead">Review slows down gradually, then all at once. Teams that add agents without adding capacity find the steep part of the curve.</p>
{fig('How long a change takes to clear review as reviewers fill up',svg(268,q,'Curve of turnaround against utilization: 2 times at 50 percent, 5 at 80, 12.5 at 92, 20 at 95.'),'A model, not measured data. It uses the standard single-queue formula, 1 ÷ (1 − utilization), with random arrivals and varying review times. Real teams differ, but the shape holds.')}
<p><b>Worked example.</b> A team’s reviewers are 80% busy, so a change takes about five times its hands-on review time to clear. Agents then raise volume by 15%. Utilization reaches 92% and turnaround grows to 12.5 times. Output rose 15%, and turnaround grew two and a half times. The tempting response is to skip review, which fits the pattern in section 1.</p>
<h2>Six ways to create capacity</h2>
{table(['Lever','What to do','Effect'],[
['Shrink the change','Cap diffs, for example at 400 lines, and split by behavior','Faster, more careful reviews'],
['Reject early','Return any change with failing checks or missing evidence before a person sees it','Fewer wasted reviews'],
['Review with agents first','Run an independent review and require each finding to be resolved','People start from a cleaner change'],
['Attach evidence','Link each criterion to its test, and add a screenshot or log for visible behavior','Less time reconstructing intent'],
['Route by risk','Send tier 0 through automated checks only, and sample it afterwards','Attention goes where it matters'],
['Cap work in progress','Pause new agent tasks when the review queue passes its limit','Keeps the team off the steep part']],[23,51,26])}
<p>Faros reports that teams making heavy use of agent review see faster first reviews and lower change failure rates. This is a correlation, and unreviewed merges kept rising even there.<sup>4</sup> Agent review helps people review. It does not decide who is accountable.</p>''','Review capacity')

# ---------- 11 tiers
qs=['Does it touch sign-in, payments, personal data, secrets, or data that cannot be restored?','Does it change a public contract, a database schema or shared infrastructure?','Could a user or another team notice a change in behavior, or does it alter a test?']
tn=['Tier 3: critical','Tier 2: elevated','Tier 1: standard']; ramp=['#141a26','#47536a','#a3adbd']
s=''
for i in range(3):
    y=4+i*66; s+=box(0,y,390,46,qs[i],SOFT,'#b9c1ce','l')+ln(390,y+23,478,y+23)+tx(432,y+17,'Yes','middle',11.5,INK,600)+f'<rect x="480" y="{y}" width="194" height="46" rx="5" fill="{ramp[i]}"/>'+tx(577,y+28,tn[i],'middle',13.5,'#fff' if i<2 else INK,700)
    if i<2: s+=ln(195,y+46,195,y+65)+tx(203,y+60,'No',s=11.5,w=600)
s+=path('M195 182V225H478')+tx(203,204,'No',s=11.5,w=600)+f'<rect x="480" y="202" width="193" height="46" rx="5" fill="#fff" stroke="#8893a6" stroke-width="1.4"/>'+tx(577,230,'Tier 0: routine','middle',13.5,INK,700)
page(h1(7,'Risk tiers')+f'''
<p class="lead">Autonomy is granted per type of change, not per tool or per team. Decide the tier from what could go wrong, before the work starts.</p>
{fig('Assigning a tier: stop at the first yes',svg(252,s,'Decision tree with three questions leading to tier 3, 2, 1 or 0.'))}
{table(['','Tier 0<br>Routine','Tier 1<br>Standard','Tier 2<br>Elevated','Tier 3<br>Critical'],[
['Examples','Typos, comments, internal docs','Small feature, bug fix, changed tests','New API version, schema change','Access control, billing logic, data deletion'],
['Plan (G2)','No approval','No approval','Tech lead approves','Tech lead and domain owner approve'],
['Review (G3)','Sampled after merge','One engineer','Component owner','Two people, one from security or the domain'],
['Release (G4)','Automatic','Automatic, with alerts','Staged, automatic rollback','Staged, a person approves each stage'],
['Agent’s limit','May merge once checks pass','Opens the pull request','Opens the pull request','Drafts only, in a restricted environment']],[14,18,21,22,25])}
<h2>Making the tiers hold</h2>
<ul><li><b>Enforce them in the pipeline.</b> Map file paths and change types to a minimum tier. An agent or author may raise a tier. Only the component owner may lower one.</li>
<li><b>Sample tier 0.</b> Have a person check about 10% of automatic merges each week. If a sample reveals a real problem, move that type of change to tier 1.</li>
<li><b>Promote on evidence.</b> Consider moving a type of change down one tier after 50 consecutive changes with no rollback and no serious review finding. Move it back up after one incident.</li></ul>
<p class="small">The 10% and 50-change thresholds are suggested starting points, not industry standards. Set them from your own incident history. Legal or regulatory review duties override any tier.</p>''','Risk tiers')

# ---------- 12 security
page(h1(8,'Permissions and security')+f'''
<p class="lead">Treat a coding agent as a fast new colleague who may follow instructions from strangers. Limit what it can reach, not only what it is told.</p>
<p>Agents read issues, web pages, dependencies and logs. Any of these can contain text written to steer them. Written rules help, but technical limits have to hold when the rules fail.</p>
<h2>Default permissions</h2>
{table(['Capability','Default','Condition for more'],[
['Read the repo','Allowed','Exclude secrets and customer data exports'],
['Edit files','Allowed in an isolated branch or sandbox','Never directly on the main branch'],
['Run commands','Allowed inside the sandbox','Commands that delete or publish need approval'],
['Use the network','Allow-list only','Add a destination when a task needs it, and record why'],
['Add a dependency','Ask a person','Must exist in the approved registry and pass a scan'],
['Use credentials','None by default','Short-lived, limited to the task, never production'],
['Merge','Tier 0 only','Branch protection enforces it, not the prompt'],
['Change production','No direct access','Goes through the release pipeline and gate G4']],[22,35,43])}
<h2>Main threats and controls</h2>
{table(['Threat','How it shows up','Control'],[
['Prompt injection','A ticket or web page tells the agent to leak data or change scope','Separate untrusted input, restrict the network, require approval for outward actions'],
['Vulnerable code','Code works but lacks output encoding or access checks','Security scans on every change, plus criteria that test misuse'],
['Invented or hostile packages','The agent imports a plausible name that an attacker has registered','Approved registry, lockfiles, a person approves new packages'],
['Secret exposure','Keys appear in prompts, logs or commits','Secret scanning, short-lived credentials, redacted logs'],
['Unclear accountability','Nobody can say who approved a change','Record the agent, the spec, the checks and the human approver on every merge']],[20,37,43])}
<div class="call"><b>Before the pilot starts,</b> confirm where prompts and code are sent, how long they are kept, whether they are used for training, and what your contracts say about ownership and licensing. Your legal and security teams should answer these, not the engineering team alone.</div>''','Permissions and security')

# ---------- 13 roles
CH={'A':'<span class="chip h">Decides</span>','R':'<span class="chip">Does</span>','C':'<span class="chip c">Consulted</span>','X':'<span class="chip g">Does</span>','':''}
RR=[('Set goal and scope','A','C','','','','X'),('Approve criteria (G1)','A','C','C','','','X'),('Approve plan (G2)','','A','C','','C','X'),('Build the change','','','A','','','X'),('Accept change (G3)','','C','A','','C','X'),('Approve release (G4)','C','A','R','C','','X'),('Maintain repo context','','A','R','','','X'),('Run sandboxes and CI','','C','','A','C',''),('Set tier, access policy','','C','','R','A',''),('Handle incidents','C','A','R','C','C','X')]
page(h1(9,'Roles and decision rights')+f'''
<p class="lead">Agents can do work. They cannot be accountable for it. Every decision needs one named person.</p>
{table(['Decision or activity','Product lead','Tech lead','Engineer','Platform','Security','Agents'],[[a]+[CH[z] for z in b] for a,*b in RR],[25,13,12.5,12.5,12.5,12.5,12],'raci')}
<p class="small">“Decides” means one accountable person. For agents, “Does” means drafting, executing or gathering evidence for that person. The G3 row shows tier 1. In tier 2 the component owner decides, and tier 3 adds a second reviewer from security or the domain.</p>
<h2>How each job shifts</h2>
{table(['Role','Less time on','More time on','Skill to build'],[
['Engineer','Typing routine code, searching for syntax','Framing tasks, judging results, debugging hard cases','Writing criteria, reading code critically'],
['Tech lead','Line-by-line review of everything','Architecture limits, risk calls, context quality','Designing checks that scale'],
['Product lead','Long tickets and handovers','Sharper goals, faster feedback on working software','Stating outcomes that can be tested'],
['QA','Manual regression passes','Test strategy, exploratory testing, fault seeding','Evaluating agent output'],
['Platform','One-off pipeline requests','Sandboxes, permissions, shared agent tooling','Running agents as production workloads']],[14,26,33,27])}
<h2>Protect the ability to judge</h2>
<p>People who never write or debug code can lose the skill to review it, and junior engineers may never gain it. Plan for this directly:</p>
<ul><li>Have juniors explain agent-written changes before they are merged, and pair them with a senior on tier 2 work.</li>
<li>Rotate engineers through incident response, where a working understanding of the system is essential.</li>
<li>Keep some work deliberately hands-on, especially in the parts of the system that matter most.</li></ul>''','Roles')

# ---------- 14 metrics
page(h1(10,'Metrics')+f'''
<p class="lead">Activity is now almost free, so activity metrics say almost nothing. Measure outcomes, and always pair speed with quality.</p>
{table(['Metric','Definition','Healthy sign','Warning sign'],[
['Lead time','Approved spec to running in production','Falls while quality holds','Coding time falls but lead time does not'],
['Review turnaround','Ready for review to decision, median and 90th percentile','Stable as volume grows','The 90th percentile climbs first'],
['Change failure rate','Share of deployments that need a fix or rollback','Flat or falling','Rises within weeks of adding agents'],
['Unreviewed merges','Tier 1 to 3 changes merged without human review','Zero','Any upward trend'],
['30-day rework','Share of merged changes reverted or substantially rewritten within 30 days','Falling','Rises with volume'],
['Incident load','Incidents per month, and hours spent on them','Flat as volume grows','Per-change rate looks fine but total climbs'],
['Cost per surviving change','Agent spend plus people’s time, divided by changes still in place after 30 days','Falling','Spend grows faster than surviving changes']],[20,35,20,25])}
<h2>Worked example: cost per surviving change</h2>
{table(['Illustrative month','Before','After','Change'],[
['Changes merged','100','160','+60%'],['Still in place after 30 days','92','128','+39%'],['People’s time, at $90 an hour','900 h = $81,000','960 h = $86,400','+7%'],['Agent spend','$0','$6,400','New cost'],['Total cost','$81,000','$92,800','+15%'],['<b>Cost per surviving change</b>','<b>$880</b>','<b>$725</b>','<b>−18%</b>']],[37,23,23,17],'num')}
<p class="small">Invented figures that show the calculation. Merged volume suggests a 60% gain, while the cost of a lasting change improved by 18%.</p>
<h2>Metrics to avoid</h2>
<ul><li><b>Share of code written by AI.</b> It rewards volume and says nothing about value.</li>
<li><b>Lines of code or pull requests per person.</b> Agents can inflate both without limit.</li>
<li><b>Self-reported time saved, used alone.</b> In METR’s first study, developers felt faster while working more slowly.<sup>5</sup></li>
<li><b>Any metric used to rank individuals.</b> People will optimize the number and hide the problems you need to see.</li></ul>''','Metrics')

# ---------- 15 rollout
G=[('Baseline metrics, pick the pilot repo',1,2),('Instructions file, sandbox, permissions',2,4),('Testable criteria on every task',3,13),('Security scans and agent review in CI',5,8),('Risk tiers enforced in the pipeline',6,9),('Tier 0 automatic merges, sampled weekly',9,13),('Second repo prepared with the same setup',11,13)]
gx,gw=240,434/13; s=''
for w in range(13): s+=(f'<rect x="{gx+w*gw:.1f}" y="22" width="{gw:.1f}" height="222" fill="{SOFT}"/>' if w%2==0 else '')+tx(round(gx+w*gw+gw/2,1),14,str(w+1),'middle',11,MUT)
s+=tx(gx-10,14,'Week','end',11,MUT)
for i,(n,a,b) in enumerate(G): y=30+i*30; s+=tx(0,y+14,n,s=12)+f'<rect x="{gx+(a-1)*gw+2:.1f}" y="{y+1}" width="{(b-a+1)*gw-4:.1f}" height="18" rx="4" fill="{S2}"/>'
for w,l in((4,'D1'),(8,'D2'),(13,'D3')):
    xx=round(gx+w*gw-(16 if w==13 else 0),1); s+=f'<line x1="{xx}" y1="22" x2="{xx}" y2="246" stroke="{HU}" stroke-width="1.5"/>'+dia(xx,260,15,HU,l)
s+=tx(0,264,'Decision points',s=12,w=700)
page(h1(11,'The first 90 days')+f'''
<p class="lead">Start with one repo, one willing team and a baseline. Expand only when the numbers support it.</p>
{fig('Pilot plan',svg(278,s,'Gantt chart over 13 weeks with seven workstreams and decision points at weeks 4, 8 and 13.'))}
{table(['Decision','Go ahead if','Otherwise'],[
['D1, week 4<br>Ready to scale work?','Baseline recorded. Agents can build and test the repo unaided. Permissions verified by trying to break them.','Fix tests and setup first. Do not add more agents.'],
['D2, week 8<br>Ready to route by risk?','Every task has criteria. Review turnaround is no worse than baseline. Scans and agent review run on every change.','Lower the work-in-progress limit and shrink changes.'],
['D3, week 13<br>Ready to expand?','Lead time is better. Change failure rate and incident load are no worse. No unreviewed changes above tier 0.','Extend for four weeks on the weakest metric, or stop.']],[23,48,29])}
<div class="two"><div><h2>Choose a pilot repo that has</h2><ul><li>Tests that run in minutes and are trusted</li><li>Regular releases and an easy rollback</li><li>A steady flow of small and medium work</li><li>An owner who wants to do this</li></ul></div>
<div><h2>Avoid starting with</h2><ul><li>The most critical system you have</li><li>A legacy codebase with no tests</li><li>A team in the middle of a deadline</li><li>A demo project that proves nothing</li></ul></div></div>
<h2>If the repo is not ready</h2>
<p>Low test coverage is a reason to change the first task, not to give up. Have agents write tests that record how the system behaves today, with a person confirming that each behavior is intended. Then begin the plan above. This is useful work even if you go no further.</p>''','The first 90 days')

# ---------- 16 diagnose
page(h1(12,'Diagnose and assess')+f'''
<p class="lead">Many problems with agents are process problems that agents have made visible.</p>
<h2>When something goes wrong</h2>
{table(['What you see','Likely cause','First move'],[
['Many pull requests, few releases','Review or QA is saturated','Cap work in progress and shrink changes'],
['Changes pass tests but miss the point','Criteria are vague, or tests were derived from the code','Tighten gate G1 and write tests from criteria'],
['Agents repeat the same mistake','Knowledge is missing or buried in a long file','Add a lint rule or test, then trim the context'],
['Reviewers approve within seconds','Review fatigue, or a gate with no purpose','Route by risk and sample approved changes'],
['Agents loop or edit unrelated files','Task too large, or slow and flaky tests','Split the task, set a retry limit, fix the tests'],
['Incidents rise while each change looks fine','Volume has outgrown operations','Slow the release rate and invest in rollback and alerts'],
['Spend climbs with no visible result','Long sessions, retries, oversized context','Track cost per surviving change by type of work']],[32,33,35])}
<h2>Where are you now?</h2>
<p>For each row, pick the description that is true today, not the one you are planning. Your lowest row is the best place to invest next.</p>
{table(['','Level 1<br>Assisted','Level 2<br>Directed','Level 3<br>AI-native'],[
['Specs','Tickets in free text','Criteria on most tasks','Criteria on every task, linked to tests'],
['Context','In people’s heads','One instructions file per repo','Owned, reviewed and tested like code'],
['Verification','Tests run before merge','Agents run tests while working','Full ladder, with evidence attached'],
['Review','Same process for everything','Agent review, then a person','Routed by enforced risk tier'],
['Permissions','Whatever the developer has','Sandbox by convention','Least privilege, enforced and logged'],
['Operations','People triage every alert','Agents suggest causes','Agents draft fixes, incidents become tests'],
['Metrics','Usage and anecdotes','Speed and quality tracked','Decisions based on surviving changes']],[16,25,28,31])}
<div class="call"><b>A mismatch to watch for:</b> level 3 generation with level 1 verification. If that describes you, pause new agent rollout and work through sections 5 to 7 first.</div>''','Diagnose and assess')

# ---------- 17 checklist, sources
ck=lambda a:'<ul class="ck">'+''.join(f'<li>{x}</li>' for x in a)+'</ul>'
src=[('Google, 2025 DORA report announcement. Survey of nearly 5,000 professionals.','https://blog.google/technology/developers/dora-report-2025/'),
('The Register, October 2026, on the Stack Overflow 2026 survey. Secondary source. Exact question wording not checked.','https://www.theregister.com/a/5301662'),
('Faros AI, The Acceleration Whiplash, 2026. Vendor telemetry. Figures from the public page, not the full report.','https://www.faros.ai/research/ai-acceleration-whiplash'),
('Faros AI, The Speed Trap: 8 takeaways, September 2026. Vendor telemetry. Figures from the public summary, which also restates the spring figure for unreviewed merges.','https://www.faros.ai/blog/ai-speed-trap-takeaways'),
('METR, early-2025 randomized trial. 16 developers, 246 tasks.','https://metr.org/blog/2025-07-10-early-2025-ai-experienced-os-dev-study/'),
('METR, February 2026 update. 57 developers. Also the source of the confidence interval for the first study.','https://metr.org/blog/2026-02-24-uplift-update/'),
('Veracode, Spring 2026 GenAI code security update. Vendor test of 80 tasks across four languages.','https://www.veracode.com/blog/spring-2026-genai-code-security/'),
('Veracode, 2026 GenAI Code Security Report, July 2026. Vendor report.','https://www.veracode.com/blog/2026-genai-code-security-report-ai-risk')]
page(f'''<h1 class="plain" id="src">Checklist and sources</h1>
<div class="two"><div><h2>Before an agent starts</h2>{ck(['Goal and owner are named','Criteria can each be tested','Risk tier is assigned','Limits and exclusions are written','Agent works in an isolated environment'])}
<h2>Before a person reviews</h2>{ck(['All automated checks pass','Each criterion links to evidence','Agent review findings are resolved','The change is small enough to explain','No test was weakened without a note'])}</div>
<div><h2>Before release</h2>{ck(['The approver is recorded','Rollback has been tried','Alerts cover the new behavior','Rollout stages match the tier'])}
<h2>Every week</h2>{ck(['Sample tier 0 merges','Check review turnaround and queue length','Turn each incident into a test or rule','Fix the most repeated agent mistake','Review spend against surviving changes'])}</div></div>
<h2>Sources</h2><ol class="src">'''+''.join(f'<li>{t}<br><a href="{u}">{u.replace("https://","").replace("www.","")}</a></li>' for t,u in src)+'''</ol>
<p class="small">Web sources were read in December 2026. Faros AI and Veracode sell products related to their findings. The operating model, tiers, thresholds, templates and rollout plan are this playbook’s recommendations, not findings from these sources. Adjust them to your own context.</p>
<p class="small"><b>Not affiliated.</b> This is an independent project. It is not affiliated with, sponsored by or endorsed by any organization named in it. Names and trademarks belong to their owners.</p>''','Checklist and sources')

CSS=f'''
@page{{size:210mm 297mm;margin:0}}*{{box-sizing:border-box}}
body{{margin:0;font:14px/1.5 "Source Sans 3",sans-serif;color:{INK};-webkit-print-color-adjust:exact}}
.page{{width:794px;height:1122.5px;position:relative;overflow:hidden;break-after:page;background:#fff}}.page:last-child{{break-after:auto}}
.body{{position:absolute;left:60px;right:60px;top:56px;height:1000px}}
footer{{position:absolute;left:60px;right:60px;bottom:28px;display:grid;grid-template-columns:1fr 1fr 1fr;font-size:11.3px;color:{MUT}}}footer span:nth-child(2){{text-align:center}}footer span:last-child{{text-align:right;font-weight:600;color:{INK}}}
h1,h2{{font-family:Archivo,sans-serif;text-wrap:balance}}h1{{font-size:31px;line-height:1.12;font-weight:700;letter-spacing:-.015em;margin:0 0 12px}}
h2{{font-size:16.5px;line-height:1.25;font-weight:650;margin:19px 0 6px}}h2.first{{margin-top:0}}
p{{margin:0 0 9px;text-wrap:pretty}}.lead{{font-size:17px;line-height:1.42;color:#333d50;margin-bottom:13px}}
ul,ol{{margin:0 0 9px;padding-left:18px}}li{{margin-bottom:4px}}sup{{font-size:9px;line-height:0;color:{MUT};margin-left:1px}}
.small,.cap{{font-size:11.6px;line-height:1.42;color:{MUT}}}
figure{{margin:14px 0 13px}}.ft{{font-weight:700;font-size:13.4px;margin-bottom:9px}}.cap{{margin-top:6px}}svg{{display:block;font-family:"Source Sans 3"}}
.fo{{display:flex;align-items:center;justify-content:center;text-align:center;font-size:11.5px;line-height:1.2;color:{INK}}}.fo.b{{font-weight:600;font-size:12px}}.fo.l{{justify-content:flex-start;text-align:left;font-size:12.4px;padding:0 6px}}
table{{border-collapse:collapse;width:100%;table-layout:fixed;font-size:12.6px;line-height:1.36;margin:8px 0 12px}}
thead th{{text-align:left;font-weight:700;vertical-align:bottom;border-bottom:1.6px solid {INK};padding:4px 10px 5px 0}}
tbody th,td{{text-align:left;vertical-align:top;padding:5.5px 10px 5.5px 0;border-bottom:1px solid {LINE}}}tbody th{{font-weight:650}}
.num td,.num thead th:not(:first-child){{text-align:right;font-variant-numeric:tabular-nums}}.num tbody th{{font-weight:400}}
.raci td,.raci thead th:not(:first-child){{text-align:center;padding-right:0}}
.chip{{display:inline-block;font-size:11px;line-height:1;padding:4px 7px;border-radius:4px;border:1px solid {HU};background:#fff}}.chip.h{{background:{HU};color:#fff;font-weight:700}}.chip.g{{background:{AG};border-color:{AG};color:#fff;font-weight:600}}.chip.c{{border-color:transparent;color:{MUT};padding:4px 0}}
.call{{background:{SOFT};border-radius:6px;padding:11px 15px;margin:13px 0}}
.two{{display:grid;grid-template-columns:1fr 1fr;gap:0 30px}}
pre{{font:11px/1.45 "JetBrains Mono",monospace;background:{SOFT};border-radius:6px;padding:11px 13px;margin:0 0 8px;white-space:pre}}
.key{{display:flex;gap:18px;margin:4px 0 8px;font-weight:600}}.key i{{display:inline-block;width:12px;height:12px;border-radius:3px;margin-right:7px;vertical-align:-1px}}
.rules li{{margin-bottom:7px}}.rules li::marker{{font-weight:700}}
nav a{{display:flex;justify-content:space-between;color:{INK};text-decoration:none;padding:5px 0;border-bottom:1px solid {LINE}}}nav a span:last-child{{font-variant-numeric:tabular-nums;color:{MUT}}}
.ck{{list-style:none;padding:0}}.ck li{{padding-left:22px;position:relative}}.ck li::before{{content:"";position:absolute;left:0;top:4px;width:11px;height:11px;border:1.4px solid {INK};border-radius:2px}}
.src{{font-size:12px;line-height:1.4}}.src a{{color:{AG};text-decoration:none}}
.cover{{background:{AG};color:#fff}}.cover svg{{position:absolute;inset:0}}.ct{{position:absolute;left:60px;top:72px;width:660px}}.ct h1{{font-size:80px;line-height:.96;letter-spacing:-.035em;font-weight:750;margin-bottom:22px}}.ct p{{font-size:21px;line-height:1.35;max-width:520px}}
.cb{{position:absolute;left:60px;right:60px;bottom:44px;display:flex;gap:26px;font-size:14px;align-items:center}}.cb .r{{margin-left:auto}}.cb .d{{display:inline-block;width:11px;height:11px;background:{HU};transform:rotate(45deg);margin-right:9px}}.cb .o{{display:inline-block;width:12px;height:12px;border:3px solid #fff;border-radius:50%;margin-right:8px;vertical-align:-1px}}
'''
os.makedirs('build',exist_ok=True)
open('build/playbook.html','w',encoding='utf-8').write(f'<!doctype html><html lang="en"><head><meta charset="utf-8"><title>The AI-native SDLC playbook</title><link href="https://fonts.googleapis.com/css2?family=Archivo:wght@400..800&family=Source+Sans+3:wght@400..700&family=JetBrains+Mono:wght@400;700&display=block" rel="stylesheet"><style>{CSS}</style></head><body>'+''.join(P)+'</body></html>')
