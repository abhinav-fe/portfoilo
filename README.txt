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
