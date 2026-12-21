from articles import fig, ul, table, INK

SVG_RESCUE = f'''<svg viewBox="0 0 720 230" role="img" aria-labelledby="f-rs1"><title id="f-rs1">The first ten days on a late project: days 1 to 3 listen and collect facts, days 4 to 6 find the real critical path, days 7 to 8 cut scope and re-plan, days 9 to 10 reset expectations and start the new rhythm</title>
<g font-family="Arial,Helvetica,sans-serif" font-size="13" font-weight="700">
<rect x="5" y="40" width="170" height="100" rx="16" fill="#345cff"/><text x="22" y="72" fill="#fff">Days 1–3</text><text x="22" y="98" fill="#fff" font-weight="400">Listen and collect</text><text x="22" y="116" fill="#fff" font-weight="400">facts, not opinions</text>
<rect x="185" y="40" width="170" height="100" rx="16" fill="#8d62ff"/><text x="202" y="72" fill="#fff">Days 4–6</text><text x="202" y="98" fill="#fff" font-weight="400">Find the real</text><text x="202" y="116" fill="#fff" font-weight="400">critical path</text>
<rect x="365" y="40" width="170" height="100" rx="16" fill="#ff7043"/><text x="382" y="72" fill="{INK}">Days 7–8</text><text x="382" y="98" fill="{INK}" font-weight="400">Cut scope</text><text x="382" y="116" fill="{INK}" font-weight="400">and re-plan</text>
<rect x="545" y="40" width="170" height="100" rx="16" fill="#c9ff36" stroke="{INK}" stroke-width="1.5"/><text x="562" y="72" fill="{INK}">Days 9–10</text><text x="562" y="98" fill="{INK}" font-weight="400">Reset expectations,</text><text x="562" y="116" fill="{INK}" font-weight="400">start the new rhythm</text></g>
<text x="360" y="190" text-anchor="middle" font-family="Arial,Helvetica,sans-serif" font-size="14" fill="{INK}">No new deadlines are promised before day 8.</text></svg>'''

SVG_MVP = f'''<svg viewBox="0 0 720 280" role="img" aria-labelledby="f-mv1"><title id="f-mv1">MVP scope: keep the one core flow, payments if you charge, basic admin and analytics; cut roles and permissions, integrations, native apps, custom design and automation of rare tasks</title>
<g font-family="Arial,Helvetica,sans-serif" fill="{INK}">
<rect x="10" y="10" width="340" height="260" rx="20" fill="#c9ff36" stroke="{INK}" stroke-width="1.5"/><text x="34" y="46" font-size="18" font-weight="700">Keep</text>
<g font-size="15"><text x="34" y="90">The one core user flow</text><text x="34" y="124">Payments, if you charge</text><text x="34" y="158">A basic admin panel</text><text x="34" y="192">Analytics on the core flow</text><text x="34" y="226">A way to talk to users</text></g>
<rect x="370" y="10" width="340" height="260" rx="20" fill="#ff7043" fill-opacity=".18" stroke="#ff7043"/><text x="394" y="46" font-size="18" font-weight="700">Cut for now</text>
<g font-size="15"><text x="394" y="90">Complex roles and permissions</text><text x="394" y="124">"Nice to have" integrations</text><text x="394" y="158">Native mobile apps</text><text x="394" y="192">Fully custom design</text><text x="394" y="226">Automating rare tasks</text></g></g></svg>'''

NEW2 = {}

NEW2['take-over-late-project'] = dict(
    slug='take-over-late-project', date='2026-12-22', date_h='22 December 2026', read=6,
    seo_title='How to Take Over a Project That Is Already Late: The First 10 Days | Betterflow',
    description='What an experienced project manager does in the first ten days on a delayed project: collecting facts, finding the real critical path, cutting scope and resetting expectations.',
    keywords=['rescue a late project', 'take over a delayed project', 'project recovery plan', 'project manager first 10 days', 'get a project back on track'],
    eyebrow='PROJECT RECOVERY', h1="How I Take Over a Project That's Already Late: The First 10 Days",
    lede='When a project is already behind, the worst thing a new PM can do is promise a new date on day one. Here is the order I work in instead.',
    card='Facts first, then the critical path, then scope, and only then a new date.',
    short='Spend the first three days collecting facts rather than opinions, then find the real critical path, cut scope to what actually has to ship, and only after that agree a new date. Most late projects are not saved by working harder but by doing less, in the right order, with one clear owner per task.',
    takeaways=['Do not promise a new deadline until you have facts, usually around day eight.',
               'Status reports describe how people feel. Check the actual work.',
               'The real critical path is often not the one in the plan.',
               'Cutting scope is faster than adding people.',
               'A new rhythm of short, visible check-ins rebuilds trust quickly.'],
    sections=[
        dict(h='Why late projects stay late', html=
             '<p>A project rarely becomes late in one day. It slips a little every week: a vendor answers slowly, a requirement changes, someone is out sick and nobody re-plans. By the time a new project manager is brought in, the team is tired, the client is nervous and the plan no longer matches reality.</p>'
             '<p>The instinct is to push harder and promise a new date quickly to calm everyone down. In my experience across SaaS, marketplaces, iGaming and fintech products, that is exactly how a late project becomes late twice.</p>'),
        dict(h='The first ten days', html=
             fig(SVG_RESCUE, 'The order matters more than the speed.')
             + ul(['<strong>Days 1 to 3: listen and collect facts.</strong> One-to-one talks with everyone involved, a look at the backlog, the repository, the vendor emails and the open bugs. I note what is actually finished and tested, not what is reported as done.',
                   '<strong>Days 4 to 6: find the real critical path.</strong> Which tasks really block the launch, which dependencies sit with outside vendors, and where work is waiting rather than being done.',
                   '<strong>Days 7 to 8: cut scope and re-plan.</strong> Everything that is not needed for the first release moves to a later phase. The plan is rebuilt with owners and dates for each remaining task.',
                   '<strong>Days 9 to 10: reset expectations.</strong> The client or founder gets an honest picture, a new date with the reasoning behind it, and a short weekly rhythm so they never have to guess the status again.'])),
        dict(h='What I look at in the first three days', html=
             table(['Question', 'What it usually reveals'], [
                 ['What is finished and tested, not just "done"?', 'Real progress is often 20 to 40 percent below the reported figure'],
                 ['What is the team waiting on right now?', 'Blockers that sit with vendors, approvals or one busy person'],
                 ['Who decides on scope?', 'Often nobody, which is why scope kept growing'],
                 ['Which requirements changed since the start?', 'Hidden work that never made it into the plan'],
                 ['How does the team feel about the deadline?', 'Whether people still believe in the plan at all']])),
        dict(h='Why cutting scope beats adding people', html=
             '<p>Adding developers to a late project feels like action, but new people need onboarding, context and code reviews, so in the short term they slow the team down. Cutting scope works immediately. Most first releases can lose a third of their features without the users noticing, especially admin conveniences, rare edge cases and integrations that can be done manually for a few months.</p>'
             '<p>The hard part is not technical. It is getting the founder or client to agree, which is why the honest conversation on days nine and ten matters as much as the plan itself.</p>'),
    ],
    steps=('If your project is late right now', [
        ('Stop promising dates', 'Say you will come back with a realistic date within ten days.'),
        ('Check one feature end to end', 'Test something reported as done and see if it really works.'),
        ('List what waits on others', 'Vendors, approvals and decisions with no owner.'),
        ('Pick what can wait', 'Mark every feature that is not needed on launch day.')]),
    flags=['The plan has not been updated in weeks, but the deadline has not moved either.',
           'Everything is "90 percent done".',
           'Nobody can say who decides what goes into the release.',
           'The answer to every delay is overtime.'],
    cta_h='Is your project slipping?',
    cta_p='Jane is a PMP-certified product and delivery manager and ex-COO who has managed teams of up to 50 people across SaaS, marketplaces, iGaming and fintech. Describe where the project is, and get an honest view of what it will take to get it back on track.',
    faq=[('How long does it take to get a late project back on track?', 'The diagnosis and new plan usually take about ten days. How long the recovery takes after that depends on how much scope can be cut and how many blockers sit with outside vendors.'),
         ('Should I replace the team on a late project?', 'Rarely. Most delays come from unclear scope, missing decisions and vendor dependencies, not from the people doing the work. Fix the plan and the process first.'),
         ('Is it worth bringing in an external project manager?', 'Often yes, because an outside PM can collect facts without office politics and has the distance to propose scope cuts the team finds hard to suggest.')],
    related=[('Service', 'Fractional COO for Growing Teams', '/services/fractional-coo'),
             ('Guide', 'How Much Does a Fractional Project Manager Cost?', '/insights/fractional-project-manager-cost'),
             ('Service', 'Business Process Audit Services', '/services/business-process-audit')],
    final_h='Get the project<br/><em>back on track.</em>',
    final_p='Tell us what is late and why. You will get an honest view of the next ten days.')

NEW2['mvp-for-non-technical-founders'] = dict(
    slug='mvp-for-non-technical-founders', date='2026-12-28', date_h='28 December 2026', read=6,
    seo_title='MVP in 8 Weeks for a Non-Technical Founder: What to Cut and What to Keep | Betterflow',
    description='How a product manager scopes an MVP that can launch in about eight weeks: the one core flow to keep, the features to cut, no-code or custom code, and how to plan the build.',
    keywords=['MVP for non-technical founder', 'how to scope an MVP', 'MVP in 8 weeks', 'no-code MVP', 'what to include in an MVP'],
    eyebrow='PRODUCT', h1='MVP in 8 Weeks for a Non-Technical Founder: What I Cut and What I Keep',
    lede='Most MVPs are late because they are not minimal. The fastest way to launch is to decide early, and in writing, what the first version will not do.',
    card='The one core flow to keep, the features to cut, and how to plan an eight-week build.',
    short='Keep one core user flow, payments if you charge from day one, a basic admin panel and analytics on that flow. Cut complex roles, non-essential integrations, native apps, custom design and automation of rare tasks. With a scope like that, many MVPs can be built in about eight weeks on no-code or a lean custom stack.',
    takeaways=['An MVP tests one main assumption, so it needs one main user flow.',
               'Write down what the first version will not do, and keep that list visible.',
               'No-code is often enough for the first version of marketplaces and SaaS tools.',
               'Plan the admin side early: someone has to run the product on day one.',
               'Launch to real users as soon as the core flow works end to end.'],
    sections=[
        dict(h='What an MVP is for', html=
             '<p>A minimum viable product exists to answer one question: will people use and pay for this? Everything that does not help answer that question can wait. Founders often treat the MVP as version one of the full product, and that is where the extra months come from.</p>'
             '<p>I have scoped MVPs for SaaS tools, marketplaces and booking platforms, on both no-code platforms like Bubble and custom stacks. The pattern is the same every time: the first draft of the scope is two or three times bigger than it needs to be.</p>'),
        dict(h='What I keep and what I cut', html=
             fig(SVG_MVP, 'A typical first-version scope for a SaaS tool or marketplace.')
             + '<p>The core flow is the path a user takes to get the main value: for a marketplace, finding a provider and booking them; for a SaaS tool, setting up and getting the first result. Everything around that flow can be manual, simple or missing at first, as long as the flow itself works end to end.</p>'),
        dict(h='No-code or custom code?', html=
             table(['Choose', 'When it fits'], [
                 ['No-code (Bubble, Webflow, Glide)', 'Standard flows, a small team, you need to change things weekly'],
                 ['Custom code', 'Heavy data processing, complex integrations, strict security or compliance needs'],
                 ['Mix', 'Marketing site and admin tools on no-code, the core engine in code']])
             + '<p>The right choice depends on the product, not on fashion. A booking marketplace is often a great fit for no-code. A product that processes payments under regulation or handles large data volumes usually is not.</p>'),
        dict(h='An eight-week plan', html=
             ul(['<strong>Weeks 1 to 2:</strong> scope, user flow, wireframes and the "not in version one" list',
                 '<strong>Weeks 3 to 6:</strong> build the core flow, payments and the admin panel, with a demo every week',
                 '<strong>Week 7:</strong> testing with five to ten real users and fixing what blocks them',
                 '<strong>Week 8:</strong> launch, analytics check and a plan for the first month after launch'])),
    ],
    steps=('Before you brief a developer', [
        ('Write the core flow', 'Describe step by step what one user does to get the main value.'),
        ('Write the "not now" list', 'Every feature you are postponing, with the reason.'),
        ('Decide how you will measure success', 'One or two numbers you will check after launch.'),
        ('Plan who runs it', 'Who handles support, payments and admin tasks on day one.')]),
    flags=['The MVP has more than one main user type with separate flows.',
           'Native apps are planned before the web version is tested.',
           'There is no admin panel, so every change needs a developer.',
           'The scope keeps growing after development starts.'],
    cta_h='Planning an MVP for 2027?',
    cta_p='Betterflow scopes MVPs for non-technical founders, and Igor builds them on no-code or custom stacks. You get a clear scope, a realistic timeline and a product you can actually launch.',
    faq=[('How long does it take to build an MVP?', 'With a tight scope, many SaaS tools and marketplaces can be built in about eight weeks. Products with regulation, complex integrations or heavy data take longer.'),
         ('Is a no-code MVP good enough?', 'For many products, yes. It is faster to build and change. If the product grows, parts of it can be rebuilt in code later.'),
         ('What is the most common MVP mistake?', 'Building too much. The first version should test the main assumption, not deliver the full vision.')],
    related=[('Guide', 'Custom Software vs Bubble and Low-Code', '/insights/custom-software-vs-bubble-low-code'),
             ('Service', 'No-Code and Low-Code Development', '/services/no-code-low-code-development'),
             ('Service', 'Custom Web App Development', '/services/custom-web-app-development')],
    final_h='Launch the smallest version<br/><em>that proves the idea.</em>',
    final_p='Describe your product idea. You will get a first scope and an honest timeline.')

NEW2['managing-multiple-vendors-integrations'] = dict(
    slug='managing-multiple-vendors-integrations', date='2026-12-30', date_h='30 December 2026', read=6,
    seo_title='One PM, Ten Vendors: How to Keep Integrations on One Timeline | Betterflow',
    description='How a project manager keeps payment providers, KYC, CRM, content providers and analytics vendors on one integrated plan, with a dependency map, weekly vendor syncs and clear owners.',
    keywords=['vendor management project manager', 'managing multiple integrations', 'third-party integration plan', 'vendor coordination', 'integration project timeline'],
    eyebrow='DELIVERY', h1='One PM, Ten Vendors: How I Keep Integrations on One Timeline',
    lede='In SaaS, iGaming and fintech launches, most of the work happens outside your own team. The project succeeds or fails on how well those vendors are coordinated.',
    card='A dependency map, one shared tracker and weekly vendor syncs: how to keep outside providers on schedule.',
    short='Map every vendor and the dependencies between them before you set dates, keep one shared tracker that every vendor can see, hold short weekly syncs, and give each integration one internal owner. Treat vendor lead times as the real timeline, because your own development is usually not the slowest part.',
    takeaways=['Your launch date is set by your slowest vendor, not your own team.',
               'Draw the dependency map before agreeing any dates.',
               'One integration, one internal owner.',
               'Start contracts, onboarding and compliance with vendors in week one.',
               'Test every integration end to end, not only in each vendor\'s sandbox.'],
    sections=[
        dict(h='Why vendor-heavy projects slip', html=
             '<p>A modern product launch connects many outside services: payment providers, identity checks, CRM and email, analytics, content or game providers, hosting and support tools. Each vendor has its own onboarding process, contract, sandbox and timeline, and each one is a separate place where the project can stall.</p>'
             '<p>Across iGaming, fintech, SaaS and marketplace projects, I have seen the same thing again and again: the in-house development is ready weeks before the launch, and the team spends the rest of the time waiting for a vendor to approve, configure or fix something.</p>'),
        dict(h='The four tools I use', html=
             table(['Tool', 'What it does', 'Why it matters'], [
                 ['Dependency map', 'Shows which integration needs which other one first', 'Reveals the real critical path'],
                 ['Shared tracker', 'One list of tasks, owners and dates visible to vendors', 'Removes "we did not know" excuses'],
                 ['Weekly vendor sync', '15 minutes per vendor, blockers only', 'Problems surface in days, not weeks'],
                 ['End-to-end test plan', 'Tests the full user journey across all vendors', 'Catches what each sandbox misses']])),
        dict(h='Start the slow parts first', html=
             ul(['<strong>Contracts and commercial terms</strong> can take weeks, especially with payment providers.',
                 '<strong>Compliance and onboarding checks</strong> on the vendor side often need documents from your legal entity.',
                 '<strong>Production credentials</strong> are usually issued only after a review, sometimes after a live test.',
                 '<strong>Certification</strong> of content or integrations can require a separate review cycle.'])
             + '<p>None of these depend on your developers, so they can and should start in the first week, in parallel with the build.</p>'),
        dict(h='One owner per integration', html=
             '<p>The most useful rule is simple: every integration has one person on your side who owns it from contract to production. That person chases the vendor, keeps the tracker up to date and raises blockers early. Without a named owner, vendor emails sit in a shared inbox and everyone assumes someone else has answered.</p>'),
    ],
    steps=('Set up a vendor-heavy project', [
        ('List every vendor', 'Including the small ones such as email, SMS and analytics.'),
        ('Draw the dependencies', 'Which integration has to work before another can be tested.'),
        ('Start contracts in week one', 'Commercial and compliance steps in parallel with development.'),
        ('Book the weekly syncs', 'Short, blocker-focused, with one owner per vendor.')]),
    flags=['Vendor contracts are signed after development has started.',
           'Each vendor is tested only in its own sandbox.',
           'Vendor questions arrive in a shared inbox with no owner.',
           'The launch date was set before anyone asked vendors about lead times.'],
    cta_h='Launching with many vendors?',
    cta_p='Jane coordinates launches that depend on outside providers across iGaming, fintech, SaaS and marketplaces: the dependency map, the integrated plan and the weekly vendor rhythm.',
    faq=[('How many vendors can one project manager handle?', 'With a clear tracker and one internal owner per integration, one PM can coordinate ten or more vendors. Without owners, even five becomes hard.'),
         ('What is the most common vendor delay?', 'Contracts, compliance checks and production access. They depend on paperwork rather than development, so start them early.'),
         ('Should vendors see the project tracker?', 'Yes, at least the part that concerns them. Shared visibility of dates and blockers removes most misunderstandings.')],
    related=[('Guide', 'API Integration for Business Automation', '/insights/api-integration-business-automation'),
             ('Service', 'API and System Integration', '/services/api-system-integration'),
             ('Guide', 'Hiring an iGaming Project Manager', '/insights/hiring-igaming-project-manager')],
    final_h='Keep every vendor<br/><em>on one plan.</em>',
    final_p='Tell us which providers your launch depends on. You will get a clear view of the critical path.')

NEW2['marketplace-launch-operations'] = dict(
    slug='marketplace-launch-operations', date='2027-01-01', date_h='1 January 2027', read=6,
    seo_title='Launching a Marketplace: The Operations Nobody Plans For | Betterflow',
    description='The operations behind a marketplace launch that founders often miss: supplier onboarding, verification, disputes, payouts, moderation and support, and how to plan them before day one.',
    keywords=['marketplace launch checklist', 'marketplace operations', 'two-sided marketplace launch', 'marketplace payouts and disputes', 'marketplace onboarding process'],
    eyebrow='MARKETPLACES', h1='Launching a Marketplace: The Operations Nobody Plans For',
    lede='Founders spend months on the search and booking flow, then discover after launch that the hard part is everything around it.',
    card='Onboarding, verification, disputes, payouts and moderation: what to plan before a marketplace goes live.',
    short='Before launch, plan how suppliers are onboarded and verified, how listings are moderated, how payments are split and paid out, how disputes and refunds are handled, and who answers support on both sides. Most of these can start manually with clear rules, but they need an owner and a written process from day one.',
    takeaways=['A marketplace has two sets of users and twice the operations.',
               'Supplier onboarding is usually the first bottleneck after launch.',
               'Decide the dispute and refund rules before the first dispute.',
               'Payouts need a schedule, a holding rule and a reconciliation routine.',
               'Start manual, document everything, automate what repeats.'],
    sections=[
        dict(h='Why marketplaces are operationally heavy', html=
             '<p>A marketplace sits between two groups of people who do not know each other: buyers and suppliers, clients and contractors, guests and hosts. The platform has to create enough trust for them to transact, and trust is built by operations, not only by design.</p>'
             '<p>I have worked on contractor-discovery, rental and booking platforms, and in each case the launch plan focused on the user interface while the operations were left for later. Later usually arrives in the first week after launch.</p>'),
        dict(h='The operations to plan before launch', html=
             table(['Operation', 'What to decide', 'Can start manually?'], [
                 ['Supplier onboarding', 'Steps, required documents, time to go live', 'Yes, with a checklist'],
                 ['Verification', 'What you check, how, and what fails a supplier', 'Partly, with a clear rule set'],
                 ['Listing moderation', 'What is allowed, who reviews, how fast', 'Yes, at low volume'],
                 ['Payments and payouts', 'Commission, payout schedule, holding period', 'Payments no, payouts partly'],
                 ['Disputes and refunds', 'Who decides, in what time, based on what evidence', 'Yes, with written rules'],
                 ['Support', 'Channels, response times, separate flows for each side', 'Yes']])),
        dict(h='Supplier onboarding is the first bottleneck', html=
             '<p>Most marketplaces need supply before demand, so the first weeks are spent onboarding suppliers. If every new supplier needs a call, a manual check and help with their profile, the team can onboard only a handful a day. A simple self-serve flow with a checklist, example profiles and clear verification rules multiplies that number.</p>'),
        dict(h='Disputes and payouts build or destroy trust', html=
             ul(['Write the refund and dispute rules before launch and show them to both sides.',
                 'Set a payout schedule and a holding period so you are not paying out before a service is delivered.',
                 'Reconcile payments and payouts weekly from the first week, not when numbers stop matching.',
                 'Give one person the authority to decide disputes quickly.'])),
    ],
    steps=('Before your marketplace goes live', [
        ('Map both journeys', 'Buyer and supplier, from sign-up to completed transaction.'),
        ('Write the rules', 'Onboarding, moderation, refunds and disputes, one page each.'),
        ('Name the owners', 'One person for each operation, even if it is the founder.'),
        ('Run a pilot', 'Ten real transactions with friendly users before a public launch.')]),
    flags=['There is no written refund or dispute policy.',
           'Supplier verification depends on one person checking documents by hand with no rules.',
           'Payouts are sent manually with no reconciliation.',
           'Support for buyers and suppliers goes to the same inbox.'],
    cta_h='Preparing a marketplace launch?',
    cta_p='Betterflow maps marketplace operations before launch, from onboarding to payouts, and automates the parts that repeat. Igor builds the platform side on no-code or custom stacks.',
    faq=[('What is the hardest part of launching a marketplace?', 'Usually getting enough reliable supply and keeping trust on both sides. Both depend on onboarding, verification and how disputes are handled.'),
         ('Can marketplace operations be manual at launch?', 'Most of them can, with written rules and a named owner. Payments should be handled by a proper payment provider from day one.'),
         ('When should marketplace operations be automated?', 'When a task repeats many times a week and the rules are stable. Onboarding steps, notifications and payout reports are common first candidates.')],
    related=[('Guide', 'Automate Client Onboarding', '/insights/automate-client-onboarding'),
             ('Service', 'No-Code and Low-Code Development', '/services/no-code-low-code-development'),
             ('Service', 'Business Process Optimisation', '/services/business-process-optimisation')],
    final_h='Plan the operations<br/><em>before the first booking.</em>',
    final_p='Describe your marketplace. You will get a clear list of what to set up before launch.')
