ABHINAV KUMAR — PORTFOLIO

Contents
- index.html: multi-section portfolio website
- app.js: chat UI and grounded local fallback
- knowledge-base.json: editable source of truth for profile, experience, projects, skills and historical ratings
- knowledge-graph.json: connected entities and relationships
- resume.pdf: current resume supplied for this portfolio\n- assets/profile.jpg: optimized circular-crop profile image used in the header logo
- netlify/functions/chat.js: OpenAI-powered assistant endpoint
- netlify.toml: Netlify publish and function routing configuration

Deploy
1. Extract this ZIP and deploy the folder to Netlify (or connect the repository).
2. In Netlify site settings, add OPENAI_API_KEY as an environment variable.
3. Optionally set OPENAI_MODEL (default: gpt-4.1-mini).
4. Redeploy. Without OPENAI_API_KEY, the site uses its local keyword-based fallback, not generative AI.

Editing content
- Update knowledge-base.json to change the information used by the bot.
- Update index.html to change public-facing website content.
- knowledge-graph.json is a structured relationship map and can be extended as more verified information is added.

Notes
- The skill percentages are historical self-ratings copied from the older portfolio HTML; they are explicitly labelled as such.
- LinkedIn and GitHub URLs were restored from the older portfolio HTML.
- No unsupported project metrics, ownership claims or technology stacks have been added.
- The Word case-study document is not dynamically queried by the Netlify function. The runtime knowledge-base.json is the assistant's grounding source.

Portfolio update notes:
- LinkedIn URL updated to https://www.linkedin.com/in/abhinavav23/
- Total professional experience is calculated dynamically from April 2018 on the website and supplied to the bot at request time.
- Salesforce has four flagship case studies; other Salesforce initiatives are grouped under AI & Innovation and Teaching, Mentoring & Community in the knowledge base.
- Update knowledge-base.json to maintain detailed bot answers.


Latest content update: added personal projects (Personal E-commerce Web App and Predict India), AI-assisted event discovery details, and Teaching & Mentoring experience. The knowledge base and knowledge graph include these entities. Public URLs, exact stacks, teaching platform names and outcome metrics remain marked as unknown until supplied.
