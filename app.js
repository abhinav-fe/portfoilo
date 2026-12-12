document.getElementById("year").textContent=new Date().getFullYear();
const launch=document.getElementById("botLaunch"),panel=document.getElementById("chatPanel"),close=document.getElementById("chatClose");
function toggleChat(show){panel.classList.toggle("open",show);launch.setAttribute("aria-expanded",String(show));if(show)document.getElementById("chatInput").focus()}
launch.addEventListener("click",()=>toggleChat(!panel.classList.contains("open")));close.addEventListener("click",()=>toggleChat(false));
const messages=document.getElementById("chatMessages"),form=document.getElementById("chatForm"),input=document.getElementById("chatInput");
function addBubble(text,who){const el=document.createElement("div");el.className="bubble "+who;el.textContent=text;messages.appendChild(el);messages.scrollTop=messages.scrollHeight}
let kb=null;
fetch("/knowledge-base.json").then(r=>r.json()).then(d=>kb=d).catch(()=>{});
function localAnswer(q){
 if(!kb)return "I can’t access my project notes right now. Please try again in a moment.";
 const s=q.toLowerCase(),p=kb.profile;
 if(/linkedin/.test(s))return p.linkedin?"My LinkedIn profile is "+p.linkedin:"I haven’t added my LinkedIn URL here.";
 if(/github/.test(s))return p.github?"My GitHub profile is "+p.github:"I haven’t added my GitHub URL here.";
 if(/email|contact/.test(s))return "You can reach me at "+p.email+".";
 if(/rating|rate myself|proficien|percentage|skill level/.test(s)){const r=p.skill_self_assessment;if(!r)return "I don’t have proficiency ratings for those skills.";return "My older portfolio recorded these self-assessments: "+Object.entries(r.ratings).map(([k,v])=>k+" "+v+"%").join(", ")+". Those are ratings I recorded in an older version of my portfolio, not updated scores.";}
 if(/how many years|experience|career|worked where/.test(s))return "I have "+p.experience+" of experience. My career includes Salesforce (Dec 2023–Present), Thoughtworks (Dec 2021–Nov 2023), PegaSystems (Jan 2021–Dec 2021) and Tech Mahindra (Apr 2018–Dec 2020).";
 if(/skill|technology|tech stack|tools/.test(s))return Object.entries(p.skills).map(([k,v])=>k+": "+v.join(", ")).join("\n");
 if(/ai|llm|figma|mcp/.test(s))return "My AI-related work includes: "+(p.ai_work||[]).join(" ");
 const matches=kb.projects.map(pr=>{const corpus=[pr.company,pr.title,pr.overview,pr.situation,pr.task,...pr.actions,...pr.stack].join(" ").toLowerCase();let score=0;for(const term of s.split(/[^a-z0-9+#.]+/).filter(x=>x.length>2)){if(corpus.includes(term))score++}return {pr,score}}).sort((a,b)=>b.score-a.score);
 if(matches[0]&&matches[0].score>0){const x=matches[0].pr;return "At "+x.company+", I worked on "+x.title+". "+x.overview+" My contribution included: "+x.actions.join(" ")+" Technology included "+x.stack.join(", ")+". "+x.result;}
 return "I don’t have enough detail to answer that accurately. I can speak to my employers, projects, responsibilities, technologies and contact details. You can also reach me at "+p.email+".";
}
async function answer(q){try{const r=await fetch("/api/chat",{method:"POST",headers:{"Content-Type":"application/json"},body:JSON.stringify({question:q})});if(r.ok){const d=await r.json();if(d.answer)return d.answer;}}catch(e){}return localAnswer(q)}
form.addEventListener("submit",async e=>{e.preventDefault();const q=input.value.trim();if(!q)return;input.value="";addBubble(q,"user");const pending=document.createElement("div");pending.className="bubble bot";pending.textContent="Thinking…";messages.appendChild(pending);messages.scrollTop=messages.scrollHeight;const a=await answer(q);pending.textContent=a;messages.scrollTop=messages.scrollHeight;});
document.querySelectorAll(".suggestion").forEach(b=>b.addEventListener("click",()=>{input.value=b.textContent;form.requestSubmit()}));
