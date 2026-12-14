from bs4 import BeautifulSoup
from pathlib import Path
import json, re, shutil, zipfile
root=Path('/mnt/data/portfolio-salesforce-update')
html_path=root/'index.html'
soup=BeautifulSoup(html_path.read_text(), 'html.parser')

# Updated professional identity and links
linkedin='https://www.linkedin.com/in/abhinavav23/'
for a in soup.find_all('a', href=re.compile(r'linkedin\.com/in/')):
    a['href']=linkedin

# Dynamic experience placeholders, including SEO description and visible labels.
meta=soup.find('meta', attrs={'name':'description'})
if meta:
    meta['content']='Abhinav Kumar — UX Engineer working across design systems, accessibility, frontend engineering and applied AI. '
# Update hero headline and make experience dynamic everywhere it is displayed.
lead=soup.select_one('.hero .lead')
if lead:
    lead.clear(); lead.append("I'm Abhinav Kumar, a UX Engineer working at the intersection of design systems, front-end engineering, accessibility and applied AI. I build platforms, standards and automation that help product teams move from ideas to consistent, accessible, production-quality interfaces.")
hero_aside=soup.select_one('.hero-aside')
if hero_aside:
    strong=hero_aside.find('strong')
    if strong:
        strong.clear(); strong.append('')
        strong.append(soup.new_tag('span', attrs={'data-experience':'long'}))
        strong.append(' experience')
    # Keep existing supporting copy but update role context.
    p=hero_aside.find('p')
    if p:
        p.clear(); p.append('Currently at '); b=soup.new_tag('b'); b.string='Salesforce'; p.append(b); p.append(', building design-system, accessibility and AI-assisted development capabilities.')
# Add a dynamic tenure label in About if not already.
about=soup.select_one('#about .about-copy')
if about:
    p=soup.new_tag('p'); p['class']='career-tenure'; p.append('I have been building software professionally since April 2018 — '); sp=soup.new_tag('strong', attrs={'data-experience':'long'}); p.append(sp); p.append(' to date.')
    about.insert(0,p)

# Replace all old profile link references (already done) and static 8+ experience occurrences.
for textnode in list(soup.find_all(string=re.compile(r'8\+ years|8\+ years of experience'))):
    parent=textnode.parent
    if parent and parent.name in ['p','b','strong','span']:
        # For text containing the phrase, replace only phrase with dynamic span.
        raw=str(textnode)
        if '8+ years of experience' in raw:
            before, after=raw.split('8+ years of experience',1)
            frag=[]
            if before: frag.append(before)
            sp=soup.new_tag('span', attrs={'data-experience':'short'}); frag.append(sp)
            frag.append(' of experience'+after)
            textnode.replace_with(''.join(str(x) for x in frag))
        elif '8+ years' in raw:
            before, after=raw.split('8+ years',1)
            sp=soup.new_tag('span', attrs={'data-experience':'short'})
            textnode.replace_with(before+str(sp)+after)

# Add the complete Salesforce narrative to the experience detail.
exp_list=soup.select_one('#experience .experience-list')
sf=exp_list.find('details', class_='experience') if exp_list else None
if sf:
    summary=sf.find('summary')
    if summary:
        spans=summary.find_all('span')
        if len(spans)>=3:
            spans[1].find('small').string='UX Engineer · Design systems, accessibility, front-end engineering and applied AI.'
            spans[2].string='Owns end-to-end initiatives, technical direction and enablement across design-system platforms, AI-assisted prototyping and accessibility engineering.'
    detail=sf.find('div', class_='experience-detail')
    if detail:
        detail.clear()
        intro=soup.new_tag('p'); intro.string='I work at the intersection of design systems, front-end engineering, accessibility and applied AI. I started as an implementer on a design-system team and grew into owning end-to-end initiatives, setting technical direction and enabling other teams.'; detail.append(intro)
        intro2=soup.new_tag('p'); intro2.string='My focus is building tooling, standards and workflows that help designers, product managers and engineers move from an idea to a consistent, accessible, production-quality interface. Recent work centres on AI-assisted design-to-code and human-reviewed automation.'; detail.append(intro2)
        cols=soup.new_tag('div', attrs={'class':'detail-columns'}); detail.append(cols)
        left=soup.new_tag('div'); right=soup.new_tag('div'); cols.extend([left,right])
        lab=soup.new_tag('div',attrs={'class':'project-label'}); lab.string='Primary initiatives'; left.append(lab)
        links=soup.new_tag('div',attrs={'class':'experience-project-links'})
        for href,label in [('#project-sf-prototyping','AI-Assisted Prototyping Platform'),('#project-sf-code-tooling','Prototype-to-Production Code Tooling'),('#project-sf-accessibility','Accessibility Automation & Remediation'),('#project-sf-design-system','Design-System Modernisation')]:
            a=soup.new_tag('a',href=href); a.string=label; links.append(a)
        left.append(links)
        lab2=soup.new_tag('div',attrs={'class':'project-label'}); lab2.string='Technology and methods'; right.append(lab2)
        tags=soup.new_tag('div',attrs={'class':'tags'})
        for t in ['JavaScript','TypeScript','Web Components','React','CSS architecture','Design tokens','SwiftUI','LLM agents','Prompt / skill design','AI evaluation','Accessibility automation','Developer tooling']:
            tag=soup.new_tag('span',attrs={'class':'tag'}); tag.string=t; tags.append(tag)
        right.append(tags)
        lab3=soup.new_tag('div',attrs={'class':'project-label'}); lab3.string='Leadership, enablement and delivery'; detail.append(lab3)
        ul=soup.new_tag('ul')
        for item in [
            'Own and build internal platforms, tools and standards from problem framing through implementation, iteration and adoption.',
            'Package reusable AI-agent skills, starter templates and quality checks so prototypes begin from approved design-system patterns.',
            'Run onboarding sessions, office hours and one-to-one coaching for designers and product partners adopting new workflows.',
            'Facilitate technical working sessions, write comparative analyses and communicate recommendations to senior engineering stakeholders.',
            'Create documentation and enablement material so teams can use tools independently rather than depending on the builder.',
            'Work across design, product and engineering disciplines; mentor colleagues and contribute to workshops, talks and community activities.'
        ]:
            li=soup.new_tag('li'); li.string=item; ul.append(li)
        detail.append(ul)

# Generate richer Salesforce project case studies, newest first.
def make_project(pid, idx, title, category, overview, context, role, contributions, flow, stack, outcome, evidence=''):
    article=soup.new_tag('article',attrs={'class':'project-card','id':pid})
    top=soup.new_tag('div',attrs={'class':'project-top'})
    eyebrow=soup.new_tag('span',attrs={'class':'eyebrow'}); eyebrow.string=f'Salesforce · {category}'
    count=soup.new_tag('span',attrs={'class':'project-count'}); count.string=f'{idx:02d} / 09'
    top.extend([eyebrow,count]); article.append(top)
    h=soup.new_tag('h3'); h.string=title; article.append(h)
    ov=soup.new_tag('p',attrs={'class':'project-overview'}); ov.string=overview; article.append(ov)
    meta=soup.new_tag('div',attrs={'class':'project-meta'})
    for label,txt in [('CONTEXT',context),('MY ROLE',role)]:
        cell=soup.new_tag('div'); sm=soup.new_tag('small'); sm.string=label; pp=soup.new_tag('p'); pp.string=txt; cell.extend([sm,pp]); meta.append(cell)
    article.append(meta)
    det=soup.new_tag('details',attrs={'class':'case-details'}); smry=soup.new_tag('summary'); smry.string='Explore the technical case study '; plus=soup.new_tag('span'); plus.string='＋'; smry.append(plus); det.append(smry)
    body=soup.new_tag('div',attrs={'class':'case-body'}); h4=soup.new_tag('h4'); h4.string='What I built / contributed'; body.append(h4)
    ul=soup.new_tag('ul')
    for item in contributions:
        li=soup.new_tag('li'); li.string=item; ul.append(li)
    body.append(ul)
    h4=soup.new_tag('h4'); h4.string='Workflow / system view'; body.append(h4)
    flowdiv=soup.new_tag('div',attrs={'class':'flow'})
    for title2,desc in flow:
        step=soup.new_tag('div',attrs={'class':'flow-step'}); b=soup.new_tag('b'); b.string=title2; sp=soup.new_tag('span'); sp.string=desc; step.extend([b,sp]); flowdiv.append(step)
    body.append(flowdiv)
    h4=soup.new_tag('h4'); h4.string='Technology and methods'; body.append(h4)
    tags=soup.new_tag('div',attrs={'class':'tags'})
    for t in stack:
        tag=soup.new_tag('span',attrs={'class':'tag'}); tag.string=t; tags.append(tag)
    body.append(tags)
    h4=soup.new_tag('h4'); h4.string='Outcome'; body.append(h4)
    p=soup.new_tag('p'); p.string=outcome; body.append(p)
    if evidence:
        note=soup.new_tag('p',attrs={'class':'ownership-note'}); b=soup.new_tag('b'); b.string='Evidence / scope: '; note.append(b); note.append(evidence); body.append(note)
    det.append(body); article.append(det)
    return article

projects=soup.select_one('#projects .project-list')
if projects:
    # Preserve older projects already built, then re-sequence by inserting four new Salesforce case studies first.
    # Reassign existing Thoughtworks and legacy indexes below.
    old_cards={c.get('id'):c for c in projects.find_all('article',recursive=False)}
    new_cards=[
      make_project('project-sf-prototyping',1,'AI-Assisted Prototyping Platform for Design Teams','Platform · Enablement · Standards',
        'A managed AI-assisted prototyping workflow built on an approved design system. It brings reusable agent skills, starter templates and quality checks into a shared way of working for designers and product managers.',
        'Designers and product managers were prototyping in disconnected ways. Outputs varied in structure and quality, were difficult to review and were rarely reusable by engineers.',
        'Owner / lead builder. Designed the workflow, packaged the reusable capabilities and drove adoption through onboarding and coaching.',[
          'Designed a managed prototyping workflow grounded in the approved design system.',
          'Packaged reusable AI-agent skills, starter templates and quality checks so prototypes start with consistent patterns and accessibility considerations.',
          'Established a quality gate for generated prototypes and a repeatable review path.',
          'Ran onboarding sessions, recurring office hours and one-to-one coaching across regions and roles.',
          'Iterated the workflow based on adoption feedback and practical usage.'
        ], [('Design intent','Designer or product manager frames a user problem and interaction.'),('Managed AI workflow','Reusable agent skills and prompts guide prototype generation.'),('Design-system foundation','Approved patterns and components constrain the generated interface.'),('Quality gate','Checks support consistency, accessibility and reviewability.'),('Enablement','Onboarding and office hours help teams adopt the workflow.')],
        ['AI agents','LLM workflows','Prompt / skill design','Design systems','Accessibility checks','Prototyping','Enablement'],
        'Became the default prototyping approach for the discipline, with adoption across multiple regions and roles and a built-in quality gate on prototypes.',
        'The source describes adoption qualitatively; no exact user count, time-saved figure or quality score was provided.'),
      make_project('project-sf-code-tooling',2,'Prototype-to-Production Code Tooling','Developer tooling · AI-assisted refactoring',
        'An AI-assisted code transformation tool that analyses prototype code, identifies oversized components, decomposes them into reusable units, validates them against the design system and preserves behaviour.',
        'Prototype code is often monolithic and difficult to maintain, so engineers may discard it and rebuild the interface before it can enter a production workflow.',
        'Owner / builder. Developed and iterated the tool, introduced workflow controls and packaged it for wider use.',[
          'Analysed prototype codebases to identify oversized components and refactoring opportunities.',
          'Split large components into smaller reusable components while preserving existing behaviour.',
          'Validated transformed code against design-system conventions.',
          'Added approval gates, pre-flight checks and automatic work-item creation to fit engineering processes.',
          'Shipped multiple versions and later packaged the capability as an installable plugin.',
          'Presented the approach to senior engineering stakeholders and supported adoption outside the design discipline.'
        ], [('Input','Designer-built prototype codebase.'),('Analysis','Identify large components and structural improvement opportunities.'),('AI-assisted refactoring','Decompose code into smaller reusable components.'),('Validation','Check design-system alignment and preserve behaviour.'),('Human approval','Pre-flight checks and approval gates keep engineers in control.'),('Engineering handoff','Create work items and make the result usable in established workflows.')],
        ['JavaScript / TypeScript','AI-assisted coding','Code analysis','Component architecture','Design-system validation','Workflow automation','Human-in-the-loop review'],
        'Substantially reduced code size and review effort on a production-scale codebase. Engineers outside the design discipline used it to turn designer-built prototypes into maintainable code.',
        'No exact percentage, lines-of-code reduction, review-time saving or number of adopters was supplied.'),
      make_project('project-sf-accessibility',3,'Accessibility Automation & AI-Assisted Remediation','Accessibility engineering · Applied AI',
        'A set of accessibility workstreams that move detection and remediation earlier in the development lifecycle, combining AI-assisted code review, labelled examples, evaluation and an agent-assisted remediation concept.',
        'Accessibility defects were often discovered late and took time to resolve. Similar issues could recur across components and front-end frameworks.',
        'Owner of multiple workstreams, spanning reviewer design, example-set creation, evaluation and workflow integration.',[
          'Designed AI-powered code reviewers to detect accessibility issues, including name/role/value and text-alternative problems, and provide actionable guidance.',
          'Created labelled accessible and inaccessible examples to train and evaluate detection behaviour.',
          'Iterated evaluation to reduce false positives and improve the usefulness of findings.',
          'Prototyped an autonomous remediation agent that detects issues and proposes fixes through the normal code-review workflow.',
          'Moved accessibility checks upstream into the AI prototyping workflow so issues can be caught before engineering handoff.',
          'Designed reusable detection logic intended to work across more than one front-end framework.'
        ], [('Code / prototype','Review source code and interface patterns.'),('Detection','AI-assisted reviewer identifies potential accessibility defects.'),('Evaluation','Labelled examples help assess detection quality and false positives.'),('Remediation proposal','Agent suggests a fix through the code-review process.'),('Human review','Engineer validates the proposed change.'),('Shift-left quality','Checks also run earlier during prototyping.')],
        ['WCAG 2.2','Assistive technology','LLM evaluation','Dataset design','Accessibility automation','Code review workflows','AI agents'],
        'Earlier detection, clearer developer guidance and reusable detection logic across multiple front-end frameworks.',
        'The source does not provide measured defect reduction, precision/recall scores or a formal WCAG conformance claim.'),
      make_project('project-sf-design-system',4,'Design-System Modernisation','Design systems · Component engineering',
        'Modernisation of a large design-system foundation, focusing on core component patterns, a refreshed styling architecture, accessibility and a more themeable component foundation.',
        'A large design system needed a modern styling and component foundation without disrupting existing product experiences.',
        'Core contributor. Worked on component patterns, styling architecture, quality improvements and migration guidance.',[
          'Rebuilt core component patterns on a new styling architecture.',
          'Fixed fit-and-finish and accessibility defects identified through design review.',
          'Expanded automated test coverage for components and recipes.',
          'Reviewed validation-tool rules to keep migration guidance consistent, accessible and current.',
          'Documented findings so tooling owners could prioritise improvements and product teams had a clearer migration path.'
        ], [('Existing foundation','Large design system used by product experiences.'),('Modern styling layer','Updated architecture supports consistent component styling.'),('Component quality','Design-review findings drive fit-and-finish and accessibility fixes.'),('Automated validation','Tests cover components and recipes.'),('Migration guidance','Documented rules help product teams move consistently.')],
        ['CSS architecture','Design systems','Component libraries','Accessibility','Automated testing','Theming','Technical writing'],
        'A more consistent, accessible and themeable component foundation, with a clearer migration path for product teams.',
        'No component count, adoption figure, migration completion rate or test-coverage percentage was supplied.')
    ]
    # existing older projects order: investment, catalyst, fuel, pega, tech
    ordered_old=[]
    for oid in ['project-investment-platform','project-catalyst','project-fuel-mobility','project-pega-design-system','project-enterprise-marketplace']:
        if oid in old_cards: ordered_old.append(old_cards[oid])
    # Rename existing Salesforce design system duplicate if present; remove it because new richer case study supersedes it.
    for card in list(old_cards.values()):
        if card.get('id')=='project-sf-design-system': card.decompose()
    projects.clear()
    for card in new_cards+ordered_old:
        projects.append(card)
    # Update count / case numbering on legacy cards.
    for idx,card in enumerate(ordered_old, start=5):
        top=card.find(class_='project-top')
        if top:
            count=top.find(class_='project-count')
            if count: count.string=f'{idx:02d} / 09'
            eyebrow=top.find(class_='eyebrow')
            if eyebrow: eyebrow.string=eyebrow.get_text().split('·')[0].strip()+f' · Case study {idx:02d}'

# Replace AI and innovation section with focused Salesforce portfolio + capabilities.
ai=soup.find('section', id='ai')
if ai:
    ai.clear()
    wrap=soup.new_tag('div',attrs={'class':'wrap'}); ai.append(wrap)
    head=soup.new_tag('div',attrs={'class':'section-head'}); wrap.append(head)
    titlediv=soup.new_tag('div'); eyebrow=soup.new_tag('div',attrs={'class':'eyebrow'}); eyebrow.string='Applied AI · Developer experience · Emerging workflows'; h=soup.new_tag('h2'); h.string='AI, tools & innovation'; titlediv.extend([eyebrow,h]); head.append(titlediv)
    p=soup.new_tag('p',attrs={'class':'muted'}); p.string='I focus on practical AI that improves the path from design intent to maintainable software: agent skills, code transformation, evaluation, accessibility and developer enablement.'; head.append(p)
    grid=soup.new_tag('div',attrs={'class':'ai-grid'}); wrap.append(grid)
    blocks=[
      ('AI-assisted design-to-code','Built a design-tool plugin that generates component-framework code from a design, with copy-to-clipboard output. Evaluated design-to-code converters and AI-integrated coding agents, documented findings and handed recommendations to the owning team. The working demo was presented to leaders and the concept won a hackathon.'),
      ('Native mobile prototyping','Extended the prototyping capability to native SwiftUI for iPad/iOS. Built a toolchain, component starter kit and field-sales-style reference prototype, aligning the kit with components engineers actually build with.'),
      ('AI agents, evaluation & quality','Designed reusable agent skills and prompts, built labelled accessible/inaccessible example sets, evaluated detection quality and iterated to reduce false positives. Prototyped agent-assisted code remediation with human review.'),
      ('Strategy, tool convergence & enablement','Compared overlapping internal AI prototyping tools, facilitated technical working sessions and contributed to a vision that informed a leadership decision to merge efforts. Created documentation, workshops, office hours and coaching to support adoption.')
    ]
    for heading,desc in blocks:
        card=soup.new_tag('article',attrs={'class':'ai-card'}); hh=soup.new_tag('h3'); hh.string=heading; pp=soup.new_tag('p'); pp.string=desc; card.extend([hh,pp]); grid.append(card)
    # Add further cross-role capability section.
    h3=soup.new_tag('h3'); h3.string='Capabilities across engineering roles'; wrap.append(h3)
    capgrid=soup.new_tag('div',attrs={'class':'ai-grid'}); wrap.append(capgrid)
    caps=[
      ('Software engineering','Frontend platforms, component architecture, design-system foundations, styling systems, testing, accessibility and maintainable code transformation.'),
      ('Forward-deployed engineering','Work directly with designers, product managers and engineers to understand workflow problems, prototype solutions, run enablement, gather feedback and drive adoption.'),
      ('Applied AI engineering','LLM-agent workflows, prompt and skill design, code analysis and transformation, evaluation datasets, false-positive reduction and human-in-the-loop quality gates.'),
      ('Technical leadership & enablement','End-to-end initiative ownership, technical direction, cross-team working sessions, stakeholder presentations, mentoring, workshops and technical documentation.')
    ]
    for heading,desc in caps:
        card=soup.new_tag('article',attrs={'class':'ai-card'}); hh=soup.new_tag('h3'); hh.string=heading; pp=soup.new_tag('p'); pp.string=desc; card.extend([hh,pp]); capgrid.append(card)

# Update contact prompt to fit broad roles.
contact=soup.select_one('#contact .muted')
if contact: contact.string='For software engineering, UX engineering, forward-deployed engineering, design systems and applied AI opportunities.'

# Dynamic experience script; date math is month-based from April 2018.
script=soup.new_tag('script')
script.string='''\n(()=>{\n const start=new Date(2018,3,1);\n const now=new Date();\n let months=(now.getFullYear()-start.getFullYear())*12+(now.getMonth()-start.getMonth());\n if(now.getDate()<start.getDate()) months--;\n const years=Math.floor(months/12), rem=months%12;\n const long=`${years} years${rem?` ${rem} months`:''}`;\n const short=`${years}+ years`;\n document.querySelectorAll('[data-experience="long"]').forEach(el=>el.textContent=long);\n document.querySelectorAll('[data-experience="short"]').forEach(el=>el.textContent=short);\n const desc=document.querySelector('meta[name="description"]');\n if(desc) desc.content=`Abhinav Kumar — UX Engineer with ${short} of experience across design systems, accessibility, frontend engineering and applied AI.`;\n})();\n'''
soup.body.append(script)

# Add a visible dynamic experience line to quickfacts without changing other metrics.
qf=soup.select_one('.quickfacts')
if qf:
    fact=soup.new_tag('div',attrs={'class':'fact'}); b=soup.new_tag('b',attrs={'data-experience':'short'}); sp=soup.new_tag('span'); sp.string='Professional experience since April 2018'; fact.extend([b,sp]); qf.insert(0,fact)

html_path.write_text(str(soup),encoding='utf-8')

# Structured, detailed knowledge base for first-person bot answers.
kb_path=root/'knowledge-base.json'; kb=json.loads(kb_path.read_text())
profile=kb['profile']
profile['headline']='UX Engineer · Design Systems · Accessibility · Applied AI'
profile['linkedin']=linkedin
profile['career_start_date']='2018-04'
profile['experience_calculation']={'start_month':'April 2018','calculation':'Calculate elapsed calendar years and months from April 2018 to the current date at response time. Do not hardcode a fixed years-of-experience string. Use month-level precision.','display_guidance':'Use the dynamically calculated duration consistently across the website and bot.'}
profile['experience']='DYNAMIC_FROM_2018-04'
profile['summary']='UX Engineer working at the intersection of design systems, front-end engineering, accessibility and applied AI. I build platforms, standards and workflows that help large product teams design and ship consistent, accessible, high-quality interfaces faster. I started as an implementer on a design-system team and grew into owning end-to-end initiatives, setting technical direction and enabling other teams. My recent focus is AI-assisted design-to-code: using AI agents to shorten the path from an idea to a production-quality interface without lowering the quality bar.'
profile['short_bio']='UX Engineer focused on design systems, accessibility and AI-assisted product development. I build the platforms, standards and automation that let designers, product managers and engineers move from idea to working software quickly, consistently and inclusively, and I coach teams to adopt them.'
profile['skills']={
 'Front-end engineering':['JavaScript','TypeScript','Web Components','React','CSS architecture','HTML','CSS'],
 'Native prototyping':['SwiftUI','iOS prototyping','iPad prototyping'],
 'Design systems':['Design systems','Design tokens','Component libraries','Styling architecture','Theming','Reusable component patterns'],
 'Accessibility':['WCAG 2.2','Assistive technology','Accessibility testing','Automated accessibility detection','Accessible name/role/value','Text alternatives'],
 'Applied AI':['LLM agents','Prompt design','Agent skill design','AI-assisted coding','AI-assisted refactoring','LLM evaluation','Evaluation datasets','False-positive reduction','Human-in-the-loop workflows'],
 'Developer tooling':['Code analysis','Code transformation','Workflow automation','Pre-flight checks','Approval gates','Automatic work-item creation','Figma / design-tool plugins'],
 'Leadership & enablement':['Workshop facilitation','Office hours','Mentoring','Technical writing','Stakeholder presentations','Cross-functional collaboration','Technical direction']
}
profile['role_capabilities']={
 'software_engineering':['Frontend platform and component engineering','Design-system foundations and CSS architecture','Automated testing and accessibility','Maintainable code transformation and developer tooling'],
 'forward_deployed_engineering':['Work directly with designers, product managers and engineers to understand workflow problems','Build prototypes and internal tools around user needs','Run onboarding, office hours and coaching','Gather feedback and drive cross-team adoption'],
 'applied_ai_engineering':['LLM agent and skill design','Prompt and workflow design','Evaluation example-set and dataset creation','False-positive reduction and quality evaluation','AI-assisted code analysis, refactoring and remediation','Human-in-the-loop review and approval workflows'],
 'technical_leadership':['Own end-to-end initiatives','Set technical direction','Facilitate cross-team working sessions','Present to senior engineering stakeholders','Mentor and enable teams','Write adoption and technical documentation']
}
profile['teaching_mentoring_community']=[
 'Ran hands-on workshops and recurring office hours on AI-assisted design and development.',
 'Provided individual coaching for designers learning to build.',
 'Spoke at internal talks and a university workshop on design education in the era of AI.',
 'Served as an interview panelist and mentored students through a volunteer programme.',
 'Participated in volunteering through paid-time-off programmes.',
 'Wrote documentation and enablement material so teams could adopt tools without needing direct support from the builder.',
 'Built and shipped the website for a large internal design event end to end, from mocks to production, handling late changes without missing the date.',
 'Built interactive components and ran an accessibility booth with a quiz at a conference-style event.'
]
profile['other_salesforce_contributions']=[
 {'area':'Native mobile prototyping kit','role':'Builder, largely independent','details':['Extended the prototyping platform to native SwiftUI for iPad/iOS.','Built a toolchain, component starter kit and field-sales-style reference prototype.','Worked with designers and engineers to align the kit with components engineers actually build with.'],'outcome':'A repeatable way for designers to produce realistic native prototypes, with a clearer path to engineering reuse.','skills':['SwiftUI','Native tooling','Cross-team alignment']},
 {'area':'Design-to-code generation','role':'Builder','details':['Built an AI-powered design-tool plugin that generates component-framework code from a design, with copy-to-clipboard output.','Evaluated design-to-code converters and AI-integrated code agents.','Documented findings and handed recommendations to the owning team.','Presented a working demo to leaders.'],'outcome':'A working demo shown to leaders and a hackathon-winning concept.','skills':['Plugin development','Prompt engineering','Rapid prototyping','Leadership communication']},
 {'area':'Event and community web experiences','role':'Builder','details':['Built and shipped the website for a large internal design event from mocks to production.','Handled many late changes without slipping the date.','Built interactive components and ran an accessibility booth with a quiz at a conference-style event.'],'skills':['React','Front-end delivery','Delivery under time pressure','Community engagement']},
 {'area':'Portals and theming','role':'Contributor','details':['Styled employee and alumni-facing portals end to end on a low-code experience framework.','Helped a product team restyle components and enable end users to change themes.'],'skills':['Theming','Front-end styling','Working in constrained platforms']},
 {'area':'Strategy and tool convergence','role':'Contributor to decision-making','details':['Wrote comparative analyses of overlapping internal AI prototyping tools.','Ran technical working sessions between teams.','Framed a vision that fed a leadership decision to merge efforts.'],'skills':['Technical strategy','Comparative analysis','Technical storytelling','Influencing without authority']}
]
# Replace Salesforce project entry with 4 flagship project records.
kb['projects']=[p for p in kb['projects'] if p.get('company')!='Salesforce']
new_projects=[
 {'id':'sf-ai-prototyping','company':'Salesforce','title':'AI-Assisted Prototyping Platform for Design Teams','priority':1,'period':'Most recent year (exact dates not supplied)','role':'Owner / lead builder','type':['Platform','Enablement','Standards'],'problem':'Designers and product managers were prototyping in many disconnected ways. Results were inconsistent, hard to review and rarely reusable by engineers.','overview':'Designed a managed, AI-assisted prototyping workflow built on an approved design system. Packaged reusable agent skills, starter templates and quality checks so prototypes are standards-compliant and accessibility-aware from the first draft.','actions':['Designed the managed AI-assisted prototyping workflow on top of an approved design system.','Packaged reusable agent skills, starter templates and quality checks.','Built a quality gate into the prototype workflow.','Ran onboarding sessions, office hours and one-to-one coaching.','Supported adoption across multiple regions and roles.'],'outcome':'Became the default way for the discipline to prototype. Adoption grew across multiple regions and roles, with a built-in quality gate on every prototype.','skills':['Product thinking for internal platforms','AI agent design','Enablement at scale','Standards ownership','Design systems'],'likely_questions':['What problem did the platform solve?','How did you design the agent skills?','How did the design system constrain AI output?','How did you evaluate prototype quality?','How did you drive adoption across regions?','What was your ownership?'],'unknowns':['Exact adoption count','Exact time saved','Specific LLM provider/model','Exact agent framework','Detailed quality-gate metrics']},
 {'id':'sf-prototype-production-tooling','company':'Salesforce','title':'Prototype-to-Production Code Tooling','priority':2,'role':'Owner / builder','type':['Developer tooling','AI-assisted refactoring'],'problem':'Prototype code is often monolithic, unstructured and not ready for engineering reuse, leading engineers to discard it and rebuild.','overview':'Built an AI-assisted tool that analyses a prototype codebase, finds oversized components, splits them into smaller reusable components, validates them against the design system and leaves behaviour unchanged.','actions':['Analysed prototype codebases and identified oversized components.','Split oversized components into smaller reusable components while preserving behaviour.','Validated refactored output against the design system.','Added approval gates, pre-flight checks and automatic work-item creation.','Shipped several versions and packaged the tool as an installable plugin for wider use.','Presented to senior engineering stakeholders and integrated the tool into an engineering workflow.'],'outcome':'Substantial reduction in code size and review effort on a real production-scale codebase. Engineers outside the design discipline used it to turn designer-built prototypes into maintainable code.','skills':['Static/code analysis','Automation design','Human-in-the-loop AI','Component architecture','Cross-discipline adoption'],'likely_questions':['How does the tool analyse a prototype codebase?','How do you identify oversized components?','How do you preserve behaviour during refactoring?','What validation does it perform against the design system?','Why add approval gates and pre-flight checks?','How was it integrated into engineering workflows?'],'unknowns':['Exact code-size reduction','Exact review-effort reduction','Specific AST/parser implementation','Exact language/framework coverage','Number of external teams/users']},
 {'id':'sf-accessibility-ai','company':'Salesforce','title':'Accessibility Automation and AI-Assisted Remediation','priority':3,'role':'Owner of multiple workstreams','type':['Accessibility engineering','Applied AI'],'problem':'Accessibility defects were found late and fixed slowly, with repeated issues across components.','overview':'Designed AI-powered reviewers and an agent-assisted remediation concept to detect accessibility problems earlier, provide actionable fixes and move checks into prototyping workflows.','actions':['Designed AI-powered reviewers that detect code accessibility issues such as name/role/value and text-alternative problems.','Created labelled accessible and inaccessible example sets to train and evaluate detection.','Iterated to reduce false positives.','Prototyped an autonomous remediation agent that detects issues and proposes fixes through the normal code-review workflow.','Moved accessibility checks upstream into the AI prototyping workflow.','Developed reusable detection logic across more than one front-end framework.'],'outcome':'Earlier detection, clearer developer guidance and reusable detection logic across multiple front-end frameworks.','skills':['WCAG 2.2','Assistive technology','LLM evaluation','Dataset design','False-positive reduction','Developer experience'],'likely_questions':['Which accessibility issues did the reviewer detect?','How did you build labelled datasets?','How did you evaluate false positives?','How does the remediation agent work with code review?','How did you make the checks framework-agnostic?','How did you shift accessibility checks earlier?'],'unknowns':['Precision/recall scores','Defect reduction percentage','Exact frameworks supported','Whether the remediation agent was fully autonomous in production']},
 {'id':'sf-design-system-modernisation','company':'Salesforce','title':'Design-System Modernisation: Component Library and Styling Layer','priority':4,'role':'Core contributor','type':['Design systems','Component engineering'],'problem':'A large design system needed a modern, themeable foundation without breaking existing products.','overview':'Modernised core component patterns and the styling architecture, improved fit-and-finish and accessibility, expanded automated tests and reviewed migration-validation rules.','actions':['Rebuilt core component patterns on a new styling architecture.','Fixed fit-and-finish and accessibility defects found in design review.','Expanded automated test coverage for components and recipes.','Reviewed validation-tool rules to ensure migration guidance was consistent, accessible and current.','Documented findings so tooling owners could prioritise work.'],'outcome':'A more consistent, accessible and themeable component foundation, plus a clearer migration path for product teams.','skills':['CSS architecture','Component testing','Technical writing','Stakeholder alignment','Design systems'],'likely_questions':['What changed in the styling architecture?','How did you avoid breaking existing products?','How did you improve component accessibility?','What are recipes in the testing context?','How did validation tooling support migration?'],'unknowns':['Exact token taxonomy','Exact migration tooling','Component count','Adoption metrics','Test coverage percentage']}
]
# Put Salesforce flagship projects first, then legacy projects in chronological newest-to-oldest order.
legacy_order=['investment-platform','catalyst','fuel-mobility','pega-design-system','enterprise-marketplace']
byid={p['id']:p for p in kb['projects']}
kb['projects']=new_projects+[byid[i] for i in legacy_order if i in byid]
# Expand existing Salesforce experience record.
for exp in kb['experience']:
    if exp['company']=='Salesforce':
        exp['focus']='UX Engineer working across design systems, front-end engineering, accessibility and applied AI.'
        exp['summary']='Owns end-to-end initiatives, builds platforms, standards and automation, sets technical direction and enables designers, product managers and engineers. Recent focus is AI-assisted design-to-code and developer tooling.'
        exp['projects']=[p['id'] for p in new_projects]
        exp['period']='Dec 2023 – Present'
        exp['responsibilities']=[
          'Own and build AI-assisted prototyping workflows grounded in an approved design system.',
          'Build prototype-to-production code tooling with code analysis, component decomposition, design-system validation, approval gates and work-item automation.',
          'Lead accessibility automation workstreams involving AI reviewers, labelled datasets, evaluation and agent-assisted remediation.',
          'Contribute to design-system component and styling modernisation, accessibility and automated testing.',
          'Build native SwiftUI prototyping capabilities and design-to-code plugins.',
          'Facilitate workshops, office hours, coaching and cross-team technical sessions.'
        ]
        exp['technology']=['JavaScript','TypeScript','Web Components','React','CSS architecture','Design tokens','SwiftUI','LLM agents','Prompt/skill design','AI evaluation','Accessibility automation','Developer tooling']
kb['answering_rules'] += [
 'Calculate total professional experience dynamically from April 2018 using the current date; do not use a fixed 8+ years string.',
 'For Salesforce questions, distinguish the four flagship projects from additional initiatives in profile.other_salesforce_contributions.',
 'Speak in first person as Abhinav. Explain role, problem, approach, trade-offs, collaboration and outcome when the knowledge base supports them.',
 'Do not invent exact adoption, productivity, code-size, review-time, accessibility precision/recall or defect-reduction metrics when not supplied.',
 'The AI platform, code tooling, accessibility automation and design-system modernisation are separate but related workstreams. Do not collapse them into one project.',
 'For forward-deployed engineering fit, ground answers in cross-functional problem discovery, rapid prototyping, stakeholder enablement, feedback loops and adoption; do not claim a formal FDE title.',
 'For AI engineering fit, ground answers in LLM agents, prompt/skill design, code transformation, evaluation datasets, false-positive reduction and human-in-the-loop gates; do not invent model-training or infrastructure ownership.'
]
kb['unknowns'] += [
 'Exact Salesforce project dates beyond the AI prototyping platform being in the most recent year.',
 'Exact LLM vendors, model names, orchestration frameworks, infrastructure and deployment topology used in Salesforce projects.',
 'Exact numerical adoption, productivity, code reduction, review-effort and accessibility quality metrics.',
 'Exact native iOS/SwiftUI project dates and whether the kit was formally productised.',
 'Exact low-code platform name used for employee and alumni portals.'
]
kb_path.write_text(json.dumps(kb,indent=2,ensure_ascii=False),encoding='utf-8')

# Update graph by replacing/adding Salesforce project nodes and links.
graph_path=root/'knowledge-graph.json'; graph=json.loads(graph_path.read_text())
# Flexible graph schema handling
nodes=graph.get('nodes',[]); edges=graph.get('edges',[])
# Remove previous Salesforce project node(s) and edges to them.
remove_ids={n.get('id') for n in nodes if n.get('company')=='Salesforce' or n.get('id') in {'sf-design-system'}}
nodes=[n for n in nodes if n.get('id') not in remove_ids]
edges=[e for e in edges if e.get('source') not in remove_ids and e.get('target') not in remove_ids]
for p in new_projects:
    nodes.append({'id':p['id'],'type':'project','label':p['title'],'company':'Salesforce','role':p['role'],'skills':p['skills']})
    edges.append({'source':'salesforce','target':p['id'],'type':'DELIVERED'})
    for skill in p['skills']:
        sid='skill-'+re.sub(r'[^a-z0-9]+','-',skill.lower()).strip('-')
        if not any(n.get('id')==sid for n in nodes): nodes.append({'id':sid,'type':'skill','label':skill})
        edges.append({'source':p['id'],'target':sid,'type':'DEMONSTRATES'})
graph['nodes']=nodes; graph['edges']=edges
graph_path.write_text(json.dumps(graph,indent=2,ensure_ascii=False),encoding='utf-8')

# Update bot system prompt to calculate dynamic tenure and use richer project context.
fn=root/'netlify/functions/chat.js'
s=fn.read_text()
s=s.replace('"Respect the answering_rules and unknowns in the knowledge base.",','"Respect the answering_rules and unknowns in the knowledge base. Calculate experience dynamically from April 2018 to the current date; never repeat a stale fixed number.",')
s=s.replace('input: "KNOWLEDGE BASE (authoritative source):\\n" + JSON.stringify(kb) + "\\n\\nVISITOR QUESTION:\\n" + question','input: "CURRENT DATE: " + new Date().toISOString().slice(0,10) + "\\nKNOWLEDGE BASE (authoritative source):\\n" + JSON.stringify(kb) + "\\n\\nVISITOR QUESTION:\\n" + question')
fn.write_text(s)

# Update README for new dynamic experience source and knowledge-base maintenance.
readme=root/'README.txt'
r=readme.read_text() if readme.exists() else ''
r += '\nPortfolio update notes:\n- LinkedIn URL updated to https://www.linkedin.com/in/abhinavav23/\n- Total professional experience is calculated dynamically from April 2018 on the website and supplied to the bot at request time.\n- Salesforce has four flagship case studies; other Salesforce initiatives are grouped under AI & Innovation and Teaching, Mentoring & Community in the knowledge base.\n- Update knowledge-base.json to maintain detailed bot answers.\n'
readme.write_text(r)

# Basic validations and package
json.loads(kb_path.read_text()); json.loads(graph_path.read_text())
# HTML check: all IDs unique and project IDs exist
ids=[tag.get('id') for tag in soup.find_all(id=True)]
assert len(ids)==len(set(ids)), 'duplicate HTML ids'
assert len(soup.select('#projects .project-card'))==9, len(soup.select('#projects .project-card'))
assert linkedin in str(soup)
# Dynamic tenure must not leave stale fixed labels in visible HTML.
assert '8+ years' not in str(soup)
# Zip cleanly
out=Path('/mnt/data/abhinav-salesforce-experience-portfolio.zip')
with zipfile.ZipFile(out,'w',zipfile.ZIP_DEFLATED) as z:
    for p in root.rglob('*'):
        if p.is_file() and p.name!='update_portfolio.py':
            z.write(p,p.relative_to(root))
print('BUILT',out, out.stat().st_size)
print('PROJECTS',[(x['id'],x['title']) for x in kb['projects']])
print('LINKEDIN',profile['linkedin'])
print('GRAPH',len(nodes),len(edges))
