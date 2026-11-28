# Running Epic Cinema Pro in Any AI Agent

*Epic Cinema Pro · © 2026 Petros AI-Tech Agency. All rights reserved.*

The skill is plain Markdown plus standard-library Python (Pillow and FFmpeg for finishing), so it works
anywhere an agent can read files. Agents that can **run code** do everything automatically. Chat-only
assistants still get the full crew brain and print the commands or prompts for you.

| Platform | How to install | Runs scripts? |
|---|---|---|
| **Claude Code** | Copy the folder to `.claude/skills/epic-cinema-pro/` (project) or `~/.claude/skills/epic-cinema-pro/` (personal). Claude loads it when you ask for a film or ad | Yes |
| **Claude (claude.ai / desktop)** | Zip the folder and upload it as a skill in Settings → Capabilities/Skills (wording may vary), or add `SKILL.md` and `references/` to a Project | Yes, where code execution is on |
| **OpenAI Codex / ChatGPT agents** | Keep the repo in the workspace; `AGENTS.md` points to `SKILL.md`. In ChatGPT, create a Project or custom GPT and paste `SKILL.md` as instructions, adding `references/*.md` and `tools/*.json` as files | Codex: yes. ChatGPT: in the code tool |
| **Google Gemini CLI** | `GEMINI.md` in the repo root points to `SKILL.md` | Yes |
| **Google Antigravity** | Open the repo as a workspace; add `AGENTS.md`/`SKILL.md` as a workspace rule and let the agent run the scripts in its terminal | Yes |
| **Gemini app (Gems)** | Create a Gem with `SKILL.md` as instructions and the references as knowledge files | No, prompts only |
| **Cursor / Windsurf / Cline / Copilot agent** | Keep the repo open; reference `SKILL.md` in the project rules (`.cursor/rules`) | Yes |
| **Grok** | Give Grok the GitHub link or paste `SKILL.md`; ask it to follow it. Grok Imagine renders the beats | Partly |
| **Higgsfield (via its MCP in Claude) / Kling MCP / Luma MCP** | Use Claude with those MCP connectors: the skill plans, and the MCP generates | Yes |
| **Any other LLM** | Paste `SKILL.md`, then the relevant reference file when you reach each phase | Prompts only |

## Without Code Execution

Ask the agent to output: the script (in its format), `bible.json`, `beats.json` (planned with the beat
math in `SKILL.md` Phase 4), then every sheet prompt and video prompt in the order of
[asset_sheets.md](asset_sheets.md). Run the Python scripts later on any computer:

```bash
pip install -r requirements.txt   # Pillow; FFmpeg must be installed separately
python scripts/list_tools.py
```

## API Keys (optional)

`KIE_API_KEY` (Kie.ai) or `FAL_KEY` (fal.ai) for automatic image generation. Keep keys in a `.env` file
that is never committed (it's in `.gitignore`).
