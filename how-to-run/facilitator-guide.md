# Facilitator Guide

**Audience:** SE running the session
**Purpose:** Run a crisp, demo-driven half-day workshop that ends in a technical win commitment

---

## Timing Breakdown

| Time | Activity | Buffer Notes |
|------|----------|-------------|
| 0:00–0:05 | Welcome, introductions | Start on time — don't wait for latecomers |
| 0:05–0:40 | **Module 1:** Introduction + live teaser | ⚠️ If questions run long, cut the architecture deep-dive (slide 5) |
| 0:40–1:50 | **Module 2:** Text2SQL lab | ⚠️ Most likely place for time overrun — set a visible timer |
| 1:50–2:00 | Break | Mandatory — participants need to reset |
| 2:00–2:45 | **Module 3:** Data Catalogue Enrichment | Can trim to 20 min if needed (skip Option A) |
| 2:45–3:05 | **Module 4:** Bring Your Own Data *(if customer data available)* | Skip entirely if time is short |
| 3:05–3:30 | **Module 5:** Technical Win framing + next steps | Never skip this — it's the close |

Total target: **3.5 hours**. If you start late, protect Module 5; cut Module 4 first.

---

## Room Setup / Screen Share Tips

- **Dual monitor preferred:** presentation on one screen, terminal + Neo4j Browser on the other
- **Browser tabs to open before starting:** Neo4j Browser, BigQuery console, terminal with `text2sql-template/` directory
- **Font size:** increase terminal font to 20pt+ — participants on video calls can't read small text
- **Before the session:** run `make agent` once to confirm everything works; leave it running
- **Notebook setup:** if participants are running notebooks locally, have them open `workshop/module-2-text2sql-lab/text2sql_lab.ipynb` before Module 2 starts

---

## Module-by-Module Facilitation Notes

### Module 1: Introduction (30–40 min)

**Transition in:** "Before we get into the code, I want to give you a 30-minute context on the problem we're solving and how Neo4j fits in. Then we'll jump straight into running it."

**Slide 2 — The Problem:**
- Direct this at the business stakeholders: "Raise your hand if your analysts have tried ChatGPT or Copilot on your data and gotten wrong answers." Pause. "This is why."
- Key point: LLMs don't know your schema, your join conditions, your business terminology. They hallucinate table names.

**Slide 3 — The Solution:**
- Direct this at technical participants: "The graph gives the LLM a map of your data warehouse. Not a flat list of tables — a connected graph with relationships, foreign keys, and business context."

**When to call on technical vs business participants:**
- Slide 4 (architecture diagram): technical participants — ask "does this ETL pattern look familiar?"
- Slide 5 (use cases): business participants — ask "which of these is more urgent for your team right now?"

**Live teaser (slide 6):**
- Switch to terminal, run `make agent`, ask: "What are the total sales by product category?"
- Narrate what's happening: "Watch — it's calling Neo4j first to find the right tables, then generating the SQL, then executing it in BigQuery."
- Don't explain too much. Let the result land. Then: "In the next 90 minutes, you're going to build exactly what you just saw."

**Transition out:** "Let's build it."

---

### Module 2: Text2SQL Lab (60–75 min)

**Transition in:** "Open `module-2-text2sql-lab/lab-instructions.md` — or if you're running the notebook, open `text2sql_lab.ipynb`."

**Step 2 — ETL pipeline:**
- Run `make create-graph` from the `text2sql-template/` directory
- While it runs (takes ~60 seconds): explain what's happening at each stage (extract → transform → load)
- Business stakeholders: "This is a one-time setup step. In production, you'd run this on a schedule or trigger it when schema changes."

**Step 3 — Neo4j Browser:**
- Switch to Neo4j Browser. Run: `MATCH (n) RETURN n LIMIT 50`
- Point out the graph structure — Database → Schema → Table → Column
- Ask the room: "Who here has used a graph database before?" Adjust depth accordingly.

**Step 4 — Agent questions:**
- Let technical participants type their own questions. Encourage experimentation.
- If the agent gets something wrong: "This is intentional — watch what changes in Module 3 when we add business context."

**If things break:**
- BigQuery auth error → run `gcloud auth application-default login`
- Neo4j connection error → check URI and password in `.env`; see `reference/troubleshooting.md`
- Agent gives wrong SQL → check that embeddings completed (`make create-graph` must run fully)
- If all else fails: switch to SE-controlled demo mode and narrate what the participants would see

**Discussion questions (use to fill time or prompt engagement):**
- "What questions would your analysts ask your data warehouse every day?"
- "How many tables does your production data warehouse have?"

**Transition out:** "Take 10 minutes. When you come back, we're going to make the agent smarter by adding business language."

---

### Module 3: Data Catalogue Enrichment (30–45 min)

**Transition in:** "A common problem: your analysts say 'total revenue' but your schema says `orders.total_amount`. Without enrichment, the agent has to guess. We're going to fix that."

**Option A vs Option B:**
- If the customer has Dataplex: use Option A in the notebook
- Default: use Option B (manual glossary) — takes 5 minutes and is more transparent

**Before/after demo:**
- Ask "revenue by category" before loading the glossary — note if the agent struggles or picks wrong columns
- Load the glossary, re-run — show the difference
- Business stakeholders love this moment. Ask: "What business terms does your team use that aren't in your column names?"

**If Dataplex is available:**
- This is a strong differentiator: "Dataplex is your existing catalog — Neo4j becomes the runtime layer that makes it queryable by the LLM."

**Transition out:** "Now the agent knows your business language. If you brought your own data today, let's do one more step."

---

### Module 4: Bring Your Own Data (20–30 min, stretch)

**Only run if:**
- Module 2 completed successfully
- Customer has a BigQuery dataset accessible with current ADC credentials
- There is time remaining

**Transition in:** "This is the part that usually creates the 'aha' moment. Same code, different dataset."

**What to capture:** Take a screenshot of the agent answering a customer-specific question. This is your technical win artifact.

**Transition out:** "Let's talk about what you just saw and what comes next."

---

### Module 5: Technical Win Framing (20–30 min)

**Transition in:** "You've now seen the full system work. I want to spend the last 20 minutes being direct about what a path forward looks like."

**Never skip this module.** Even if you're short on time, get to the technical win checklist and next steps.

**Use `module-5-technical-win/technical-win-framing.md`** — walk through the checklist live, filling in customer-specific values.

**Success signals — you've got the technical win when:**
- Technical lead says "I could integrate this with our [existing tool]"
- Stakeholder asks "what would it cost to run this in production?"
- Someone asks for the GitHub repo link
- Customer agrees to schedule a POC scoping call

---

## Common Customer Questions

**"Can this work with Snowflake?"**
> "The semantic graph layer is database-agnostic. The current connector is BigQuery — but the Extractor/Transformer/Loader pattern is designed to be extended. A Snowflake connector would follow the same pattern and plug into the same Neo4j graph. Happy to discuss what that looks like for a POC."

**"How does this differ from dbt?"**
> "dbt is a transformation layer — it runs SQL and creates models. This is a semantic discovery layer — it helps the LLM *find* the right models. They're complementary. If you're using dbt, your dbt schema definitions are actually great candidates to load into the Neo4j semantic graph."

**"Why Neo4j instead of a vector database?"**
> "Vector search finds similar columns by name/description. But to generate correct SQL, the LLM also needs to know: which tables join on what columns, what the foreign key relationships are, how business terms map to technical columns. That's graph structure — it can't be captured in a flat embedding index."

**"Can we use our own LLM instead of OpenAI?"**
> "Yes — the agent is built on LangChain, which supports any LLM. The embeddings use OpenAI's `text-embedding-3-small` today, but any embedding model with the same dimensions would work. The MCP server is LLM-agnostic."

**"What does production look like?"**
> "Production adds: a scheduled ETL job to keep the graph fresh when schema changes, AuraDB for managed Neo4j, and a query log connector that learns from actual query patterns over time. The query log connector is already built — there are two example scripts in the template: one reads directly from BigQuery's JOBS_BY_PROJECT audit log, the other loads from an exported JSON file. We can walk through that architecture in a POC scoping call."

**"How accurate is the SQL?"**
> "Accuracy depends on two things: the quality of the semantic graph (descriptions, embeddings) and the LLM. With the sample dataset and gpt-4o-mini, we get accurate results for aggregation, filtering, and multi-table joins. The graph layer is what differentiates this from a generic Text2SQL solution — it provides the LLM with exactly the tables and columns it needs."

**"What's the licensing model for Neo4j?"**
> [Defer to your commercial SE or AM — don't speculate. "Let me connect you with the right person on our team."]
