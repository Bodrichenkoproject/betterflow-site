"""Insert topic-specific calls to action between article sections. Idempotent.
Usage: python3 tools/inline_cta.py site"""
import re, sys, os, html, glob
sys.path.insert(0, os.path.dirname(__file__))
SITE = sys.argv[1]
C, M, A = ('/contact', 'Discuss your project'), ('/process-assessment', 'Map my process'), ('/automation-check', 'Check my process')
CTAS = {
'ai-agents-small-business-operations': [('Not sure which task to hand to an agent first?', 'Tell us what your team repeats every week. Jane will help you choose a task that is safe to start with, and Igor can build the agent around it.', C), ('Want an agent that your team will trust?', 'We design the workflow, the approval points and the handover to a person before anything goes live, so the agent supports your team and does not surprise your clients.', C)],
'ai-workflow-automation-use-cases': [('Have a workflow in mind already?', 'Take our free two-minute check. Seven questions will show you which workflow is the most sensible place to start.', A), ('Need help turning the idea into a working system?', 'Jane maps the process and the exceptions, and Igor builds the automation and connects it to the tools you already use.', C)],
'api-integration-business-automation': [('Are your tools still connected by copy and paste?', 'Tell us which systems need to talk to each other, and we will suggest the simplest reliable way to connect them.', C), ('Already have an integration that keeps breaking?', 'We can look at where data gets lost, add the missing checks and alerts, and leave you with a setup your team can understand.', C)],
'as-is-vs-to-be-process-mapping': [('Would you like a second pair of eyes on your As-Is map?', 'Describe one process that slows your team down, and Jane will help you map how it works today and where the time goes.', M), ('Know what should change but not how to get there?', 'We turn the To-Be map into a plan: what to remove, what to automate and who owns each step. Igor can then build the automation.', C)],
'automate-client-onboarding': [('How many manual steps does your onboarding take?', 'Walk us through what happens after a client says yes, and we will show you which steps can run without your team.', M), ('Want onboarding that still feels personal?', 'We automate the reminders, documents and status updates, and keep your people in the conversations that matter to the client.', C)],
'bpmn-process-mapping-for-automation': [('Do you need a BPMN map that developers can build from?', 'Jane models the process with your team, including the exceptions, so the build does not start from guesses.', C), ('Already have a diagram but no automation?', 'Send it to us. We will check whether it is detailed enough to build from and tell you what is missing.', C)],
'build-reliable-ai-agent': [('Thinking about an agent for your own operations?', 'Tell us the task and the systems involved, and we will tell you honestly whether you need an agent or a simpler automation.', C), ('Is your prototype not ready for real clients yet?', 'We can add the limits, logging, testing and human approval that turn a promising demo into something you can rely on.', C)],
'business-process-automation-guide': [('Wondering where automation would help you first?', 'Take our free two-minute check and get a clearer idea of which process is worth starting with.', A), ('Prefer to have someone do this with you?', 'Jane reviews how your process works today, and Igor automates the parts that are ready for it.', C)],
'business-processes-ready-for-automation': [('Is your process ready?', 'Take our free two-minute check and see where to start before you spend money on tools.', A), ('Found a good candidate but it needs cleaning up first?', 'We help you simplify the steps, agree the rules and then automate, so you do not speed up a broken process.', C)],
'custom-software-vs-bubble-low-code': [('Choosing between low-code and custom for your product?', 'Tell us what you are building and who will use it, and we will recommend the option that fits your budget and plans.', C), ('Has your low-code app started to hold you back?', 'We can review what you have, decide what is worth keeping and plan a move that does not stop your business.', C)],
'fractional-project-manager-cost': [('Want a figure for your own project?', 'Tell Jane what you are launching, the size of the team and your deadline, and you will get an estimate of the hours it really needs.', C), ('Does your project need an experienced manager, but not full-time?', 'Jane works with founders part-time: she takes over the plan, the team and the vendors, and keeps you informed without daily chasing.', C)],
'hiring-igaming-project-manager': [('Looking for an iGaming project manager now?', 'Jane has managed delivery in casino and betting products. Tell her about your project and see whether she is the right fit.', C), ('Need the project moving while you are still hiring?', 'Jane can step in part-time, keep the plan and compliance work on track, and hand over to your full-time manager later.', C)],
'hiring-project-manager-broker-prop-firm-launch': [('Planning a broker or prop firm launch?', 'Share your target date and what is already in place, and Jane will point out what could delay you first.', C), ('Want someone to own the launch plan?', 'Jane coordinates the platform, payments, KYC and support workstreams, so you have one person to ask about the whole launch.', C)],
'how-to-start-a-prop-firm': [('Are you starting a prop firm?', 'Tell us where you are now, and Jane will help you see what to decide before you sign with a technology provider.', C), ('Comparing white-label platforms?', 'We can go through the offers with you and check the payouts, risk rules and integrations that are hard to change later.', C), ('Worried about what will break after launch?', 'We set up the payout, KYC and support processes before the first traders arrive, and automate the parts that grow fastest.', C)],
'igaming-crm-player-lifecycle': [('Choosing or changing your iGaming CRM?', 'Tell us about your player journey and your current tools, and we will help you write requirements vendors can answer clearly.', C), ('Need the lifecycle to work in practice?', 'We map the stages, triggers and responsible gambling checks, then connect the CRM to the data it depends on.', C)],
'kyc-automation': [('Is KYC slowing down your onboarding?', 'Show us the current flow, and we will help you find which checks can run automatically and which need a person.', M), ('Ready to choose a KYC vendor?', 'Jane prepares the process and the requirements with your team, and Igor connects the vendor to your systems.', C)],
'managing-multiple-vendors-integrations': [('Are several vendors waiting for each other on your project?', 'Jane can take over the coordination, agree the dependencies and give you one clear plan instead of several separate ones.', C), ('Is one integration holding up everything else?', 'Tell us what is stuck. We will look at both the technical side and the ownership, and suggest the next step.', C)],
'marketplace-launch-operations': [('Preparing to launch a marketplace?', 'Tell us who your suppliers and buyers are, and Jane will help you plan the operations you need before opening day.', C), ('Is supplier onboarding already taking too much time?', 'We map the steps, remove what suppliers do not need and automate the checks and reminders.', C)],
'mvp-for-non-technical-founders': [('Have an idea but no technical partner?', 'Describe it in your own words. We will help you decide what the first version needs and what can wait.', C), ('Want a team that can plan it and build it?', 'Jane keeps the scope and the plan under control, and Igor builds the product, so you do not have to manage developers yourself.', C)],
'process-audit-before-scaling': [('Would you like us to run the audit with you?', 'Choose one process that hurts the most, and Jane will go through it with you from the first step to the last.', M), ('Have the findings but no time to act on them?', 'We help you choose the changes that matter most and put them in place, including the automation.', C)],
'take-over-late-project': [('Is your project late right now?', 'Tell Jane what was promised and what has been delivered. She will help you see what is really blocking it.', C), ('Need someone to take it over?', 'Jane can step in, reset the plan with your team and clients, and report progress in a way you can check.', C)],
'white-label-forex-broker-launch-plan': [('Launching a white-label broker?', 'Share your target date and the provider you are considering, and Jane will help you build a realistic plan.', C), ('Want a second opinion on your provider?', 'We check what is included, what you will need to add and how it will connect to payments, KYC and CRM.', C), ('Are your day-one processes ready?', 'We prepare the deposits, withdrawals, KYC and support flows with your team and automate the repetitive steps.', C)],
'why-prop-firms-shut-down': [('Want to check how exposed your own firm is?', 'Jane can review your payout, risk and support processes with you and show where the pressure will build first.', C), ('Building a launch plan that should last?', 'We help you plan reserves, payouts and vendor dependencies before launch, when changes are still cheap.', C)],
}
ARROW = '<svg xmlns="http://www.w3.org/2000/svg" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M7 7h10v10"></path><path d="M7 17 17 7"></path></svg>'

def block(h, p, link):
    return f'<aside class="inline-cta"><div><strong>{html.escape(h)}</strong><p>{html.escape(p)}</p></div><a href="{link[0]}">{link[1]} {ARROW}</a></aside>'

def apply(doc, slug):
    doc = re.sub(r'<aside class="inline-cta">.*?</aside>', '', doc, flags=re.S)
    s = doc.index('<section class="seo-body'); e = doc.index('</section>', s); seg = doc[s:e]
    ends = [m.end() for m in re.finditer('</article>', seg)]
    items = CTAS[slug]; pos = [0, 2, 4][:len(items)]
    for i, it in reversed(list(zip(pos, items))):
        seg = seg[:ends[i]] + block(*it) + seg[ends[i]:]
    return doc[:s] + seg + doc[e:]

if __name__ == '__main__':
    for slug in CTAS:
        p = f'{SITE}/insights/{slug}.html'; d = open(p, encoding='utf-8').read()
        if '__next_f' in d:   # old React pages would drop the blocks on load
            from build import strip_next, COOKIE
            d = re.sub(r'<script\b[^>]*>(?:(?!</script>).)*?</script>', lambda m: '' if '__next_f' in m.group(0) else m.group(0), strip_next(d), flags=re.S)
            if 'class="cookie-banner"' not in d: d = d.replace('</body>', COOKIE + '</body>')
            for f in [f'{SITE}/insights/{slug}.txt'] + glob.glob(f'{SITE}/insights/{slug}/*.txt'):
                if os.path.exists(f): os.remove(f)
        open(p, 'w', encoding='utf-8').write(apply(d, slug))
    print('done', len(CTAS))
