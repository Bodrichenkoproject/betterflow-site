from articles import fig, ul, table, INK

SVG_PROP_FAIL = f'''<svg viewBox="0 0 720 300" role="img" aria-labelledby="f-pf1"><title id="f-pf1">Four reasons prop firms close: platform dependency, payout cash flow, rule changes that break trust, and weak risk monitoring</title>
<g font-family="Arial,Helvetica,sans-serif" text-anchor="middle">
<rect x="10" y="20" width="165" height="200" rx="18" fill="#345cff"/><text x="92" y="70" font-size="40" font-weight="700" fill="#fff">1</text><text x="92" y="120" font-size="15" font-weight="700" fill="#fff">One platform,</text><text x="92" y="140" font-size="15" font-weight="700" fill="#fff">no plan B</text>
<rect x="190" y="20" width="165" height="200" rx="18" fill="#ff7043"/><text x="272" y="70" font-size="40" font-weight="700" fill="{INK}">2</text><text x="272" y="120" font-size="15" font-weight="700" fill="{INK}">Payouts funded</text><text x="272" y="140" font-size="15" font-weight="700" fill="{INK}">by new sales</text>
<rect x="370" y="20" width="165" height="200" rx="18" fill="#8d62ff"/><text x="452" y="70" font-size="40" font-weight="700" fill="#fff">3</text><text x="452" y="120" font-size="15" font-weight="700" fill="#fff">Rule changes</text><text x="452" y="140" font-size="15" font-weight="700" fill="#fff">that break trust</text>
<rect x="550" y="20" width="165" height="200" rx="18" fill="#c9ff36" stroke="{INK}" stroke-width="1.5"/><text x="632" y="70" font-size="40" font-weight="700" fill="{INK}">4</text><text x="632" y="120" font-size="15" font-weight="700" fill="{INK}">Risk checked</text><text x="632" y="140" font-size="15" font-weight="700" fill="{INK}">too late</text>
<text x="360" y="268" font-size="14" fill="{INK}">Most of these are decided in the launch plan, long before the first payout.</text></g></svg>'''

SVG_AUDIT = f'''<svg viewBox="0 0 720 260" role="img" aria-labelledby="f-au1"><title id="f-au1">Process audit in five steps: list processes, map as-is, measure time and errors, find bottlenecks, plan to-be</title>
<g font-family="Arial,Helvetica,sans-serif" font-size="13" font-weight="700" text-anchor="middle">
<rect x="5" y="40" width="128" height="90" rx="16" fill="#345cff"/><text x="69" y="80" fill="#fff">List the</text><text x="69" y="98" fill="#fff">processes</text>
<rect x="148" y="40" width="128" height="90" rx="16" fill="#345cff"/><text x="212" y="80" fill="#fff">Map</text><text x="212" y="98" fill="#fff">as-is</text>
<rect x="291" y="40" width="128" height="90" rx="16" fill="#8d62ff"/><text x="355" y="80" fill="#fff">Measure time</text><text x="355" y="98" fill="#fff">and errors</text>
<rect x="434" y="40" width="128" height="90" rx="16" fill="#ff7043"/><text x="498" y="80" fill="{INK}">Find</text><text x="498" y="98" fill="{INK}">bottlenecks</text>
<rect x="577" y="40" width="138" height="90" rx="16" fill="#c9ff36" stroke="{INK}" stroke-width="1.5"/><text x="646" y="80" fill="{INK}">Plan</text><text x="646" y="98" fill="{INK}">to-be</text></g>
<g font-family="Arial,Helvetica,sans-serif" font-size="12" fill="{INK}" text-anchor="middle" opacity=".7"><text x="69" y="160">1–2 days</text><text x="212" y="160">1 week</text><text x="355" y="160">1 week</text><text x="498" y="160">2–3 days</text><text x="646" y="160">2–3 days</text></g>
<text x="360" y="220" text-anchor="middle" font-family="Arial,Helvetica,sans-serif" font-size="14" fill="{INK}">Illustrative timing for a team of 10–30 people: about three weeks.</text></svg>'''

SVG_AGENT = f'''<svg viewBox="0 0 720 300" role="img" aria-labelledby="f-ag1"><title id="f-ag1">Where an AI agent fits: high-volume and rule-based tasks are good candidates; rare or high-risk decisions stay with people</title>
<g font-family="Arial,Helvetica,sans-serif" fill="{INK}">
<line x1="80" y1="260" x2="700" y2="260" stroke="{INK}" stroke-width="1.5"/><line x1="80" y1="260" x2="80" y2="20" stroke="{INK}" stroke-width="1.5"/>
<text x="390" y="292" text-anchor="middle" font-size="13">How often it happens →</text>
<text x="20" y="140" font-size="13" transform="rotate(-90 20 140)" text-anchor="middle">Cost of a mistake →</text>
<rect x="400" y="150" width="290" height="100" rx="14" fill="#c9ff36" stroke="{INK}" stroke-width="1.5"/><text x="545" y="190" text-anchor="middle" font-size="15" font-weight="700">Automate first</text><text x="545" y="212" text-anchor="middle" font-size="13">triage, summaries, data entry</text>
<rect x="400" y="30" width="290" height="100" rx="14" fill="#345cff"/><text x="545" y="70" text-anchor="middle" font-size="15" font-weight="700" fill="#fff">Agent drafts, human approves</text><text x="545" y="92" text-anchor="middle" font-size="13" fill="#fff">refunds, client replies, KYC flags</text>
<rect x="95" y="150" width="290" height="100" rx="14" fill="#f4f2ec" stroke="{INK}" stroke-opacity=".3"/><text x="240" y="190" text-anchor="middle" font-size="15" font-weight="700">Not worth it yet</text><text x="240" y="212" text-anchor="middle" font-size="13">rare, low-impact tasks</text>
<rect x="95" y="30" width="290" height="100" rx="14" fill="#ff7043"/><text x="240" y="70" text-anchor="middle" font-size="15" font-weight="700">Keep with people</text><text x="240" y="92" text-anchor="middle" font-size="13">rare, high-risk decisions</text></g></svg>'''

NEW = {}

NEW['why-prop-firms-shut-down'] = dict(
    slug='why-prop-firms-shut-down', date='2026-12-21', date_h='21 December 2026', read=6,
    seo_title='Why Prop Firms Shut Down and How to Launch One That Lasts | Betterflow',
    description='Why so many prop trading firms closed since 2024, from platform dependency to payout cash flow, and what to build into a prop firm launch plan so yours survives.',
    keywords=['why prop firms fail', 'prop firm closures', 'start a prop firm 2027', 'prop firm launch risks', 'prop firm payouts'],
    eyebrow='PROP TRADING', h1='Why Prop Firms Shut Down, and How to Launch One That Lasts',
    lede='Dozens of prop firms have closed since 2024. Most of them did not fail because of the market but because of decisions made, or skipped, in the launch plan.',
    card='Platform dependency, payout cash flow and rule changes: what closed so many prop firms, and what to plan for instead.',
    short='Most prop firm closures come down to four things: dependence on a single trading platform, paying traders out of new challenge sales, rule changes that destroy trader trust, and risk monitoring that catches problems too late. All four can be addressed in the launch plan, before the first trader signs up.',
    takeaways=['Finance Magnates estimated that 80 to 100 prop firms closed in 2024 alone, and consolidation continued through 2026.',
               'A single trading platform is a single point of failure. Plan a second one from day one.',
               'Model payouts as a liability, not as something future sales will cover.',
               'Write rules you will not need to change mid-cycle, and announce every change in advance.',
               'Risk monitoring has to run in real time, not in a monthly report.'],
    sections=[
        dict(h='What actually happened to the prop firm market?', html=
             '<p>Prop trading grew fast between 2021 and 2023, and launching a firm looked easy: a white-label platform, a challenge page and a payment provider. Then the market corrected. Finance Magnates estimated that between 80 and 100 prop firms shut down in 2024, and a big trigger was MetaQuotes reducing support for prop firms on its platforms. Closures, acquisitions and rebrands continued through 2025 and 2026, while the largest firms kept gaining share.</p>'
             '<p>Demand for funded accounts did not disappear. What changed is that traders now choose firms that look stable, pay on time and keep their rules consistent. For a new firm, that raises the bar for the launch itself.</p>'),
        dict(h='The four reasons prop firms close', html=
             fig(SVG_PROP_FAIL, 'The same four patterns show up in most closures and wind-downs.')
             + ul(['<strong>One platform, no plan B.</strong> When a platform provider changes its policy, a firm with one integration has nowhere to move its traders.',
                   '<strong>Payouts funded by new sales.</strong> If payouts only work while challenge sales grow, a slow month becomes a crisis.',
                   '<strong>Rule changes that break trust.</strong> Cutting profit splits or adding limits mid-cycle saves money for a month and costs the brand for a year.',
                   '<strong>Risk checked too late.</strong> Copy trading, hedging between accounts and news gambling need to be caught while they happen, not at payout time.'])),
        dict(h='What to put in the launch plan instead', html=
             table(['Risk', 'What to decide before launch', 'Owner'], [
                 ['Platform', 'Primary platform plus a tested second option and a migration plan', 'PM + tech lead'],
                 ['Payouts', 'Payout reserve, expected pass rates and a monthly payout forecast', 'Founder + finance'],
                 ['Rules', 'Final rulebook, change policy and notice period for traders', 'Founder + support'],
                 ['Risk', 'Real-time rules engine, alerts and a review queue before approval', 'Risk manager'],
                 ['Payments', 'At least two PSPs for deposits and a tested payout route', 'PM + finance']])
             + '<p>None of this is expensive compared with what a closure costs. It is mostly a matter of making the decisions early and writing them down, which is exactly the part that gets skipped when a launch is rushed.</p>'),
        dict(h='Where a project manager helps', html=
             '<p>A prop firm launch connects a trading platform, a rules engine, CRM, KYC, payment providers, affiliates and support. Each vendor has its own timeline, and the risks above sit in the gaps between them. A PM who has launched brokers and prop firms before keeps one integrated plan, chases vendor dependencies and makes sure the payout flow is tested end to end before the first trader asks for money.</p>'),
    ],
    steps=('A pre-launch check for a new prop firm', [
        ('Stress-test payouts', 'Run the payout forecast with a pass rate twice as high as you expect.'),
        ('Test the platform exit', 'Move a test account to your second platform and time it.'),
        ('Freeze the rulebook', 'Agree what you will never change mid-cycle, and publish it.'),
        ('Run a full payout', 'Request, review, KYC, approval and payment with real money before launch.')]),
    flags=['The business plan assumes challenge sales grow every month.',
           'Only one trading platform is integrated and nobody has tested an alternative.',
           'Risk rules exist in a document but not in the system.',
           'Nobody owns the payout process from request to payment.'],
    cta_h='Planning a prop firm launch for 2027?',
    cta_p='Jane has run launches for brokers and prop trading firms, from platform and PSP selection to the payout flow. Share your plan and get a clear view of the risks before you commit budget.',
    faq=[('How many prop firms have closed?', 'Finance Magnates estimated 80 to 100 closures in 2024, after MetaQuotes reduced support for prop firms. More firms closed, merged or rebranded in 2025 and 2026.'),
         ('Is it still worth starting a prop firm in 2027?', 'Demand for funded accounts remains, but traders now choose firms that look stable and pay reliably. A new firm needs a solid launch plan, a payout reserve and consistent rules to compete.'),
         ('What is the biggest single risk for a new prop firm?', 'Payout cash flow. If payouts depend on new challenge sales, any slowdown in marketing turns into a payout problem.')],
    related=[('Guide', 'How to Start a Prop Firm', '/insights/how-to-start-a-prop-firm'),
             ('Guide', 'Hiring a Project Manager for a Broker or Prop Firm Launch', '/insights/hiring-project-manager-broker-prop-firm-launch'),
             ('Service', 'Fractional COO for Fintech, Brokers and iGaming', '/services/fractional-coo')],
    final_h='Launch a prop firm<br/><em>that stays open.</em>',
    final_p='Tell us where you are in the launch. You will get an honest view of the gaps and a plan to close them.')

NEW['process-audit-before-scaling'] = dict(
    slug='process-audit-before-scaling', date='2026-12-23', date_h='23 December 2026', read=6,
    seo_title='Process Audit Before Scaling: A Checklist for 2027 Planning | Betterflow',
    description='A practical process audit checklist for founders planning 2027: what to map, what to measure and how to spot the bottlenecks that will break when the team or volume grows.',
    keywords=['process audit checklist', 'business process audit', 'audit before scaling', 'operations audit 2027', 'find business bottlenecks'],
    eyebrow='OPERATIONS', h1='Process Audit Before Scaling: A Checklist for 2027 Planning',
    lede='Growth plans usually assume the current processes will cope with twice the volume. A short audit before the new year shows which ones will not.',
    card='What to map, what to measure and how to find the bottlenecks that break when volume doubles.',
    short='Before you scale, list your core processes, map how they really run today, measure time and errors, and find the steps that depend on one person or manual work. Fix or automate those first, then hire. For a team of 10 to 30 people this usually takes about three weeks.',
    takeaways=['Audit the processes that touch revenue first: sales, onboarding, delivery and payments.',
               'Map how work actually happens, not how the handbook says it should.',
               'Measure time, waiting and rework. Those numbers show the real bottlenecks.',
               'Look for steps that depend on one person. They break first when volume grows.',
               'Fix the process before you automate or hire, otherwise you scale the problem.'],
    sections=[
        dict(h='Why audit before the new year?', html=
             '<p>December is when most founders write next year&#x27;s plan: more clients, a new market, a bigger team. The plan almost always assumes the current way of working will stretch. In practice, the process that coped with 50 clients a month falls apart at 120, and the team finds out in March.</p>'
             '<p>A process audit is a short, structured look at how work flows today. It gives you a list of what will break, what to fix and what to automate, so the growth plan is built on facts rather than hope.</p>'),
        dict(h='The audit in five steps', html=
             fig(SVG_AUDIT, 'Timing is illustrative and depends on the number of processes in scope.')
             + ul(['<strong>List the processes.</strong> Start with the ones that touch revenue: lead handling, sales, client onboarding, delivery, invoicing and payments.',
                   '<strong>Map the as-is.</strong> Interview the people who do the work and draw each step, handoff and tool as it really happens.',
                   '<strong>Measure time and errors.</strong> How long each step takes, how long work waits between steps and how often it comes back for rework.',
                   '<strong>Find the bottlenecks.</strong> Waiting time, single points of failure and copy-paste between tools.',
                   '<strong>Plan the to-be.</strong> What to remove, what to simplify, what to automate and who owns each change.'])),
        dict(h='The checklist', html=
             table(['Question', 'Why it matters before scaling'], [
                 ['Can anyone other than one specific person do this step?', 'Single points of failure break first under load'],
                 ['Is the same data typed into more than one tool?', 'Manual re-entry grows linearly with volume and adds errors'],
                 ['How long does work wait between steps?', 'Waiting, not working, is usually most of the cycle time'],
                 ['How often does work come back for rework?', 'Rework doubles the cost of every extra client'],
                 ['Is there an owner for the whole process, end to end?', 'Without one, handoffs fail silently'],
                 ['Can you see the status without asking someone?', 'If not, managers spend their time chasing updates']])),
        dict(h='What to do with the results', html=
             '<p>Sort the findings into three groups. Remove steps that add no value. Simplify steps that are needed but messy, for example by agreeing one template or one tool. Automate only what is stable, frequent and rule-based. Hiring comes last: a new person added to a broken process makes it slower, not faster.</p>'
             '<p>At Betterflow, Jane runs the audit and maps the as-is and to-be, and Igor builds the automation and integrations once the process is clear. That order keeps you from paying to automate a step that should not exist.</p>'),
    ],
    steps=('Start this week', [
        ('Pick three processes', 'The ones closest to revenue or with the most complaints.'),
        ('Book two interviews each', 'With the people who actually do the work, not only their managers.'),
        ('Time one real case', 'Follow one order, client or request from start to finish and note the waiting.'),
        ('Write the owner down', 'If nobody owns the process end to end, that is finding number one.')]),
    flags=['The plan says the team doubles, but the processes stay the same.',
           'Key steps live in one person&#x27;s head or inbox.',
           'Status updates require a meeting or a message.',
           'Automation is planned before anyone has mapped the process.'],
    cta_h='Want an outside view before you plan 2027?',
    cta_p='Betterflow runs process audits for founders and small teams: as-is mapping, bottlenecks, a to-be plan and a clear list of what is worth automating.',
    faq=[('How long does a process audit take?', 'For a team of 10 to 30 people and three to five core processes, about three weeks, including interviews, mapping and the final plan.'),
         ('Which processes should I audit first?', 'The ones that touch revenue: lead handling, sales, client onboarding, delivery and payments. They show problems fastest when volume grows.'),
         ('Should I automate after the audit?', 'Only the steps that are stable, frequent and rule-based. Remove and simplify first, then automate what is left.')],
    related=[('Service', 'Business Process Audit Services', '/services/business-process-audit'),
             ('Guide', 'As-Is vs To-Be Process Mapping', '/insights/as-is-vs-to-be-process-mapping'),
             ('Guide', 'Business Processes Ready for Automation', '/insights/business-processes-ready-for-automation')],
    final_h='Find the bottlenecks<br/><em>before they find you.</em>',
    final_p='Tell us which processes worry you most. You will get a clear view of what to fix first.')

NEW['ai-agents-small-business-operations'] = dict(
    slug='ai-agents-small-business-operations', date='2026-12-25', date_h='25 December 2026', read=6,
    seo_title='AI Agents for Small Business Operations: What to Automate First | Betterflow',
    description='Which operations tasks a small company can hand to an AI agent today, which need a human approval step, and how to pick the first workflow so the agent saves time instead of creating work.',
    keywords=['AI agents for small business', 'AI agent operations', 'what to automate with AI', 'AI workflow automation', 'AI agent use cases'],
    eyebrow='AI AUTOMATION', h1='AI Agents for Small Business Operations: What to Automate First',
    lede='AI agents can now read emails, update a CRM and draft replies. The hard part is not the technology but choosing the right first task.',
    card='Which operations tasks an AI agent can take today, which need a human check, and how to pick the first one.',
    short='Start with tasks that happen often, follow clear rules and are cheap to get wrong: request triage, meeting summaries, data entry between tools and first-draft replies. Keep a human approval step for anything that moves money, changes a client record or goes out under your name. Pick one workflow, measure the time saved, then expand.',
    takeaways=['Frequency and the cost of a mistake decide what to automate first.',
               'Triage, summaries and moving data between tools are the safest first wins.',
               'Anything involving money, compliance or a client-facing message needs a human approval step.',
               'Map the process before building the agent, or you automate the mess.',
               'Measure hours saved on one workflow before adding a second.'],
    sections=[
        dict(h='What an AI agent is, in plain terms', html=
             '<p>An AI agent is a language model connected to your tools. Instead of only answering a question, it can read an incoming email, look up the client in your CRM, fill in a form and draft a reply. You give it instructions, access and limits, and it works through the steps on its own.</p>'
             '<p>For a small team, that sounds like an extra employee. In practice an agent is closer to a fast junior assistant: excellent at repetitive, well-described work and unreliable when the rules are unclear.</p>'),
        dict(h='How to choose the first task', html=
             fig(SVG_AGENT, 'Plot your tasks by how often they happen and how much a mistake costs.')
             + '<p>Two questions decide it: how often does the task happen, and what does a mistake cost? Frequent, low-risk tasks are the best place to start, because the time saved adds up quickly and an occasional error is easy to fix. Frequent, high-risk tasks are still worth automating, but with the agent preparing the work and a person approving it.</p>'),
        dict(h='Good first workflows for a small company', html=
             table(['Workflow', 'What the agent does', 'Human role'], [
                 ['Inbox and request triage', 'Reads, tags and routes requests, creates tasks', 'Spot-checks weekly'],
                 ['Meeting notes and follow-ups', 'Summarises calls, lists decisions and owners', 'Reviews before sending'],
                 ['CRM and spreadsheet updates', 'Moves data between forms, CRM and sheets', 'Checks exceptions'],
                 ['First-draft client replies', 'Drafts answers from your knowledge base', 'Approves every reply'],
                 ['Weekly reporting', 'Pulls numbers and writes a short summary', 'Reads and asks questions']])),
        dict(h='Where to keep people in the loop', html=
             ul(['Refunds, payouts and anything else that moves money',
                 'KYC decisions, compliance flags and anything a regulator may ask about',
                 'Messages that go to clients under your name',
                 'Changes to contracts, prices or client records'])
             + '<p>In these cases the agent prepares the work and a person approves it. You still save most of the time, and you keep control where it matters.</p>'),
    ],
    steps=('Launch your first agent in four steps', [
        ('Map the workflow', 'Write down each step, tool and decision as it happens today.'),
        ('Define the limits', 'What the agent may do alone, and what needs approval.'),
        ('Run it alongside people', 'For two weeks, compare the agent&#x27;s output with the team&#x27;s.'),
        ('Measure and expand', 'Count hours saved and errors, then pick the next workflow.')]),
    flags=['The first project is a do-everything assistant instead of one workflow.',
           'Nobody has written down how the process works today.',
           'The agent can send messages or move money without approval.',
           'There is no log of what the agent did and why.'],
    cta_h='Not sure which workflow to start with?',
    cta_p='Betterflow maps your operations, picks the workflow where an agent saves the most time, and builds it with clear limits and an approval step where needed.',
    faq=[('Is an AI agent safe to use with client data?', 'It can be, with the right setup: limited access, a business plan from the AI provider that does not train on your data, and a log of every action. Sensitive decisions should keep a human approval step.'),
         ('How much time can an AI agent save?', 'It depends on the workflow. Frequent, rule-based tasks such as triage and data entry often save several hours a week per person. Measure one workflow before estimating more.'),
         ('Do I need a developer to build an agent?', 'Simple agents can be built with no-code tools. Agents that connect to several internal systems or handle sensitive data usually need a developer to set up integrations, limits and logging.')],
    related=[('Service', 'AI Workflow Automation', '/services/ai-workflow-automation'),
             ('Guide', 'How to Build a Reliable AI Agent', '/insights/build-reliable-ai-agent'),
             ('Guide', 'AI Workflow Automation Use Cases', '/insights/ai-workflow-automation-use-cases')],
    final_h='Start with one workflow<br/><em>that saves real hours.</em>',
    final_p='Describe the task that eats most of your team&#x27;s week. You will get an honest view of whether an agent can take it.')
