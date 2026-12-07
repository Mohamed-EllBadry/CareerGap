# Grok Build

**Track:** `cursor`
**Type:** skill
**Source stats:** 130 content boxes, 51 content edges, 11 solid edges

**How to read this:** solid arrows first, then vertical layout. Side branches and checklists are shown alongside the sequence. `(layout)` means no direct arrow was found.

## 1. Introduction

Cursor is an AI code editor built around a coding agent. The agent searches your repository, reads files, edits code, runs terminal commands and reports what it changed. You can use it in the desktop editor, in a separate Agents Window, from the terminal with…

  - [Quickstart](https://cursor.com/docs/get-started/quickstart)
  - [Cursor 3.0 - Full Course for Beginners](https://www.youtube.com/watch?v=Tv8mLrLtyxo)
  - [Cursor Crash Course & AI Coding For Beginners](https://www.youtube.com/watch?v=5zR1ZE5aqho)

- **Cursor vs Claude vs Codex**
  - Cursor, Claude Code and Codex are all coding agents that read a repository, edit files and run commands, but they come from different places. Cursor is an editor-first product tha…
  - [Visit the Dedicated Claude Code Roadmap](https://roadmap.sh/claude-code)
  - [Visit the Dedicated Codex Roadmap](https://roadmap.sh/codex)
  - [Claude Code vs Cursor: Which AI Coding Tool To Choose](https://roadmap.sh/claude-code/vs-cursor)
  - +1 more
- **What is a Coding Agent?**
  - A coding agent is an AI system that completes programming tasks by taking actions, not just suggesting text. It can search many files, edit them, run shell commands, read the resu…
  - [Agent overview](https://cursor.com/docs/agent/overview)
  - [What are coding agents?](https://cursor.com/help/ai-features/coding-agents)
  - [What Are Coding Agents? A Developer's Guide to Agentic Coding (2026)](https://www.openhands.dev/blog/what-are-coding-agents)
  - +1 more
- **What is Agentic Loop?**
  - An agentic loop is the cycle an agent repeats until a task is done. The model reasons over the current context, calls a tool such as searching files or running a command, observes…
  - [Agent overview](https://cursor.com/docs/agent/overview)
  - [What Is an AI Agent Loop?](https://www.jetbrains.com/pages/ai-agents/architecture/ai-agent-loops/)
  - [What Is Loop Engineering? Building Better AI Agents](https://www.youtube.com/watch?v=DQBqh6gcx7U)

## 2. Setting Up

Setting up Cursor takes three steps. Install the desktop app, or the CLI if you work in a terminal, then sign in with your Cursor account and open a project folder. A one-click import can bring over your VS Code extensions, themes, settings and keybindings.

  - [Quickstart](https://cursor.com/docs/get-started/quickstart)
  - [Install](https://cursor.com/help/getting-started/install)
  - [CLI installation](https://cursor.com/docs/cli/installation)
  - [Migrate from VS Code](https://cursor.com/help/getting-started/migrate-vscode)

- **From Cursor to Grok Build**
- **Subscription Plans**
  - Cursor has individual plans for one person, plus Teams and Enterprise plans for organizations. Current individual plans are Free, Plus, Premium, Super and Ultra, with more include…
  - [Pricing](https://cursor.com/help/account-and-billing/pricing)
  - [Models & Pricing](https://cursor.com/docs/models-and-pricing)
  - [Cursor Pricing in 2026: Every Plan, and Why Bills Surprise People](https://coworker.ai/blog/cursor-pricing)

## 3. Ways to Use Cursor

Cursor runs in several places, and they share the same agent, rules and MCP configuration. You can work in the desktop editor, in the Agents Window, from the terminal with Cursor CLI, in the cloud with Cloud Agents, and from the web or your phone. Cursor also…

  - [Quickstart](https://cursor.com/docs/get-started/quickstart)
  - [Cursor Agent](https://cursor.com/docs/agent/overview)
  - [Unlocking Cursor: Features and Workflow Tips](https://alan.is/insights/unlocking-cursor-features-and-workflow-tips/)
  - [Cursor Deep Dive: How Senior Engineers Actually Use Cursor for 10x Productivity](https://www.youtube.com/watch?v=CZUtIIK4fdw)

*No subtopics.*

## 4. Using Cursor

Once Cursor is installed, most daily work follows one loop. You describe a task, the agent searches and edits code, and you review the diff before you keep it. The rest is learning how to steer that loop: choosing an agent mode, giving the right context, mana…

  - [Cursor Learn](https://cursor.com/learn)
  - [Cursor Tutorial 2026: Beginner Guide to Agent in 15 Minutes](https://www.nxcode.io/resources/news/cursor-tutorial-beginners-2026)
  - [Cursor Crash Course for Beginners 2026 | Learn to Use Cursor FAST](https://www.youtube.com/watch?v=eMyTGLq_NJQ)

- **Your First Task**
  - A good first task is small and low risk. Open a project, open the agent with `Cmd+I` and ask it to explain the codebase, then ask for a few small improvements and pick one to impl…
  - [Quickstart](https://cursor.com/docs/get-started/quickstart)
  - [Your First Project in Cursor: Open a Folder and Run Agent](https://www.learncursor.dev/learn/cursor-basics/your-first-project)
  - [Cursor 3 minute demo - the most popular AI code editor](https://www.youtube.com/watch?v=LR04bU_yV5k)
- **Composer** `(layout)`
  - Composer is Cursor's own agentic model family. The current version, Composer 2.5, is tuned for long tasks, tool use, file edits and terminal work inside Cursor. It draws from your…
  - [Introducing Composer 2.5](https://cursor.com/en-US/blog/composer-2-5)
  - [Composer 2.5](https://cursor.com/docs/models/cursor-composer-2-5)
  - [Models and pricing](https://cursor.com/docs/models-and-pricing)

## 5. Cursor Models

Cursor Models are the models Cursor offers itself: Composer ans Grok. They draw from the weekly pool included with paid plans, and the Plus plan can use only these models. Third-party models from other providers are billed separately.

  - [Models & Pricing](https://cursor.com/docs/models-and-pricing)
  - [Available models](https://cursor.com/help/models-and-usage/available-models)

- **Grok**
  - Grok is a model family that Cursor offers as one of its own models, with Grok 4.7, 4.6 and 4.5 available. Each has Fast variants that respond quicker at a higher price. Because th…
  - [Introducing Grok 4.7](https://cursor.com/en-US/blog/grok-4-7)
  - [Grok 4.7](https://cursor.com/docs/models/grok-4-7)
  - [Models & Pricing](https://cursor.com/docs/models-and-pricing)
  - +1 more
- **Third-Party Models**
  - Third-party models are models from providers such as Anthropic, OpenAI and Google that you can pick in Cursor next to its own models. They are not part of the weekly pool. On indi…
  - [Models & Pricing](https://cursor.com/docs/models-and-pricing)
  - [Available models](https://cursor.com/help/models-and-usage/available-models)
  - [Cursor First-Party vs Third-Party Usage Pools: 2026 Split Explained](https://vexp.dev/blog/cursor-first-party-vs-third-party-usage-pools-2026-split)

## 6. Everyday Workflows

Everyday workflows are the repeatable ways you work with the agent. You explore a codebase, write clear prompts, plan before larger changes, edit and test, fix bugs and review the diffs. Starting with questions and plans before edits keeps each change small a…

  - [Agent overview](https://cursor.com/docs/agent/overview)
  - [Prompting](https://cursor.com/docs/agent/prompting)
  - [Plan Mode](https://cursor.com/docs/agent/plan-mode)

- **Explore Codebases**
  - Ask the agent to explain how a project is organized, where a feature lives or how a request flows through the code. It searches files and folders, reads the relevant ones and answ…
  - [Understanding your codebase](https://cursor.com/learn/understanding-your-codebase)
  - [Understanding Unfamiliar Code with Cursor](https://cursor.com/for/code-understanding)
  - [How AI Cursor Coding Agent Actually Explore Your Codebase: An End-to-End Look at Context Gathering](https://medium.com/@hari8185008552/how-ai-cursor-coding-agent-actually-explore-your-codebase-an-end-to-end-look-at-context-gathering-98f36a33b36a)
- **Write Effective Prompts**
  - Good prompts state the outcome, name the relevant files and describe how to verify the result. Use `@` to point the agent at specific files or folders, and keep tasks small enough…
  - [Visit the Dedicated Prompt Engineering](https://roadmap.sh/prompt-engineering)
  - [Prompting](https://cursor.com/docs/agent/prompting)
  - [The Autonomous Agent Prompting Framework](https://gist.github.com/aashari/07cc9c1b6c0debbeb4f4d94a3a81339e)
  - +1 more
- **Plan, Edit & Test**
  - For larger work, start in Plan Mode so the agent researches and proposes a plan before touching code. Then let it implement the plan, run your tests and fix failures. Splitting wo…
  - [Plan Mode](https://cursor.com/docs/agent/plan-mode)
  - [Prompting](https://cursor.com/docs/agent/prompting)
  - [The Best Cursor Feature | Cursor Plan Mode Explained](https://www.youtube.com/watch?v=E8y-jmeFeJg)
- **Fix Bugs & Refactoring**
  - Give the agent the error message, the steps to reproduce and the expected behavior. For bugs that are hard to explain, Debug Mode adds logging, asks you to reproduce the problem a…
  - [Debugging with Cursor](https://cursor.com/for/debugging)
  - [Debug Mode](https://cursor.com/docs/agent/debug-mode)
  - [Coding agents for the hardest bugs](https://www.youtube.com/watch?v=UVTh8af8uy4)
- **Review Diffs**
  - Every agent edit appears as a diff, so you can read, accept, reject or ask for changes line by line. The Agents Window adds a diffs view where you can commit and manage pull reque…
  - [Reviewing Code with Cursor](https://cursor.com/for/code-review)
  - [How You Can Automate Code Reviews in 3 Minutes with Cursor AI](https://medium.com/@yonatanmh/cursor-ai-code-review-tutorial-cc652aaab92e)

## 7. Cursor Tab

Cursor Tab is AI autocomplete that suggests code from your recent edits, nearby code and linter errors. Press `Tab` to accept a suggestion, or `Cmd+Right Arrow` to accept one word at a time, and press `Tab` again to jump to the next predicted edit. It can cha…

  - [Tab](https://cursor.com/help/ai-features/tab)
  - [Tab issues](https://cursor.com/help/troubleshooting/tab-issues)
  - [Meet Cursor Tab and Never Look Back: The Future of AI-Assisted Coding](https://neon.com/blog/tab-coding-cursor)
  - [Cursor Tab: How Autocomplete Predicts Your Next Edit](https://www.learncursor.dev/learn/cursor-basics/cursor-tab)

- **models** `(layout)`
  - `agent models` lists the models available to your account. The `--list-models` flag does the same. Use a model ID from the list with `--model`.
  - [CLI parameters](https://cursor.com/docs/cli/reference/parameters)
- **inspect** `(layout)`
- **--resume** `(layout)`
  - `--resume [chatId]` resumes a chat session. With a chat ID it loads that thread, and without one it opens a picker. `--continue` is an alias that picks up the previous session, an…
  - [CLI usage](https://cursor.com/docs/cli/using)
  - [CLI parameters](https://cursor.com/docs/cli/reference/parameters)
- **--model** `(layout)`
  - `--model` selects the model for one run. Use `agent models` to see valid IDs. Inside a session, `/model` changes it without restarting.
  - [CLI parameters](https://cursor.com/docs/cli/reference/parameters)

## 8. Sessions

A session is a saved chat with the agent, including its context and history. Cursor keeps your past chats so you can come back to them. You can resume one, fork it into a new chat, rename it, rewind to an earlier message, and summarize a long conversation to…

  - [Agent overview](https://cursor.com/docs/agent/overview)
  - [Using the CLI](https://cursor.com/docs/cli/using)
  - [What are agent sessions? Claude Code, Codex, Cursor and Grok](https://flaviocopes.com/ai-glossary/sessions/)
  - [How to Carry Cursor Context Across Sessions (2026 Guide)](https://www.memorylake.ai/en/blogs/carry-cursor-context-across-sessions)

- **Resuming**
  - Cursor keeps your past chats so you can return to them. In the CLI, `agent ls` lists previous chats, `agent resume` or `--continue` opens the latest one and `--resume <id>` loads…
  - [CLI usage](https://cursor.com/docs/cli/using)
  - [Conversation search](https://cursor.com/help/ai-features/conversation-search)
- **Queued Messages**
  - While the agent is working, pressing `Enter` queues your next message to run when the current task finishes. You can drag to reorder the queue, or use `Send now` to steer the agen…
  - [Queued messages](https://cursor.com/docs/agent/overview#queued-messages)
  - [Steer a running agent](https://cursor.com/docs/agent/overview#steer-a-running-agent)
- **--plan** `(layout)`
- **--print** `(layout)`
  - `--print` (or `-p`) runs the agent non-interactively and prints the response, with access to all tools. Use it in scripts and CI. File edits are only proposed unless you also pass…
  - [Headless CLI](https://cursor.com/docs/cli/headless)
  - [CLI parameters](https://cursor.com/docs/cli/reference/parameters)

## 9. Agent Modes

Agent modes set how much the agent is allowed to do. Agent has full tool access, Ask is read-only, Plan researches the code and writes a plan before any change, Debug collects runtime evidence to find a root cause, and Design lets you annotate your running ap…

  - [Plan Mode](https://cursor.com/docs/agent/plan-mode)
  - [Debug Mode](https://cursor.com/docs/agent/debug-mode)
  - [Design Mode](https://cursor.com/docs/agent/design-mode)
  - [Cursor Modes Explained: Agent, Ask, Plan, and Debug](https://www.cursorforpms.com/guides/cursor-modes-explained)

- **Agent**
  - Agent is the default mode, with full access to tools: searching files, reading and editing code, running shell commands and using the browser. It is meant for complex tasks that n…
  - [Agent overview](https://cursor.com/docs/agent/overview)
  - [Agent mode](https://cursor.com/help/ai-features/agent)
- **Debug**
  - Debug Mode finds root causes by collecting runtime evidence before changing code. The agent proposes hypotheses, adds log statements, asks you to reproduce the bug, reads the logs…
  - [Debug Mode](https://cursor.com/docs/agent/debug-mode)
  - [Introducing Debug Mode: Agents with runtime logs](https://cursor.com/blog/debug-mode)
  - [Cursor's Debug Mode Is Arguably Its Best Feature](https://davidgomes.com/cursor-debug-mode/)
  - +1 more
- **Design** `(layout)`
  - Design Mode lets you leave notes on your running app inside the browser of the Agents Window. You click an element, an area or text, describe the change, and the agent edits the c…
  - [Design Mode](https://cursor.com/docs/agent/design-mode)
  - [Direct agents with visual prompts in Design Mode](https://cursor.com/blog/design-mode)
  - [Cursor’s Design Mode (Visual Editing) Explained](https://www.builder.io/blog/cursor-design-mode-visual-editing)
  - +1 more

## 10. Models & Usage

Models and usage cover which model runs your task and what it costs. You can pick a model, set its reasoning effort, let Auto choose for you, and use Cursor's own models or third-party ones. Paid plans include a pool of usage, and when it runs out you can wai…

  - [Models & Pricing](https://cursor.com/docs/models-and-pricing)
  - [Usage limits](https://cursor.com/help/models-and-usage/usage-limits)

- **Choosing Models**
  - The model picker in the agent panel lets you choose between Cursor's own models and models from providers such as Anthropic, OpenAI and Google. In the CLI, use `/model`, `--model`…
  - [Models and pricing](https://cursor.com/docs/models-and-pricing)
  - [CLI parameters](https://cursor.com/docs/cli/reference/parameters)
  - [Cursor model selection — there is a guide you can follow that actually helps](https://medium.com/@chrisdunlop_37984/cursor-model-selection-there-is-a-guide-you-can-follow-that-actually-helps-fbfd35c42e61)
- **Reasoning Efforts**
  - Many models in Cursor come in variants with different reasoning effort, such as low, medium or high. Higher effort lets the model think longer, which can improve results on hard t…
  - [Models and pricing](https://cursor.com/docs/models-and-pricing)
  - [Available models](https://cursor.com/help/models-and-usage/available-models)
- **Cursor Router**
  - Auto lets Cursor choose the model for you. Cost mode favors lower token spend, while Balance and Intelligence use Cursor Router, which classifies each request by task type and dif…
  - [Cursor Router](https://cursor.com/docs/cursor-router)
  - [Introducing Cursor Router](https://cursor.com/changelog/router)
  - [Cursor Router: How Auto Picks a Model for Every Request](https://www.learncursor.dev/learn/cursor-for-teams/cursor-router)
  - +1 more
- **Usage Limits**
  - Current paid plans include one weekly pool of usage for Cursor models, shared across the editor, the CLI and Cloud Agents. Third-party models are not in the pool and draw on prepa…
  - [Usage limits](https://cursor.com/help/models-and-usage/usage-limits)
  - [Models & Pricing](https://cursor.com/docs/models-and-pricing)
  - [Cursor Limits: Usage Caps Explained](https://www.verdent.ai/guides/cursor-usage-limits-explained)
  - +1 more

## 11. Manage Context

Long conversations fill the model's context window and can lower the quality of answers. Run `/summarize` (alias `/compress`) to condense the conversation, start a new chat for each new task, and use `@` mentions to add only what the task needs. Side chats ke…

  - [Using the CLI](https://cursor.com/docs/cli/using)
  - [Context](https://cursor.com/help/customization/context)
  - [Side chats](https://cursor.com/help/ai-features/side-chats)
  - [Cursor Context Management: Rules, AGENTS.md, and MCP](https://datalakehousehub.com/blog/2026-03-context-management-cursor/)

- **@ Mentions**
  - Typing `@` in the chat input adds specific context to your prompt. You can mention files and folders, terminal output, previous chats, Git diffs such as your working state or bran…
  - [Context](https://cursor.com/help/customization/context)
  - [@ Mentions in Cursor: Attaching Context to a Chat](https://www.learncursor.dev/learn/cursor-basics/at-mentions-and-context)
- **Ignore Files** `(layout)`
  - A `.cursorignore` file in the project root lists files and folders that Cursor should keep out of AI context. Cursor already skips `.env` files, `.git/` and lock files, and it res…
  - [Ignore files](https://cursor.com/help/customization/ignore-files)
  - [Cursor Ignore File (.cursorignore): Syntax, Setup and Context Optimization](https://fast.io/resources/cursor-ignore-file/)
- **Side Chats** `(layout)`
  - A side chat is a full agent conversation linked to your main chat. It gets the main conversation as hidden reference context, but its own questions and answers stay out of the mai…
  - [Side chats](https://cursor.com/help/ai-features/side-chats)
  - [Side Chats and Conversation Search](https://cursor.com/changelog/side-chat)
  - [Cursor Side Chats: Branch a Question Without Derailing](https://www.learncursor.dev/learn/cursor-agents/side-chats)

## 12. Project Instructions

Project instructions are persistent guidance that Cursor places at the start of the model context. You write them as rules in `.cursor/rules` or as an `AGENTS.md` file, and you can add user rules for yourself and team rules for your organization. Use them for…

  - [Rules](https://cursor.com/docs/rules)

- **Rules**
  - Rules are persistent instructions placed at the start of the model context. Project rules live in `.cursor/rules` as `.mdc` files with frontmatter that controls when they apply: a…
  - [Rules](https://cursor.com/docs/rules)
  - [Cursor Rules: How They Work and When a Rule Beats a Skill](https://www.shiplight.ai/blog/cursor-rules)
  - [Cursor Rules guide for lazy devs. Setup rules in minutes with this quick tutorial!](https://www.youtube.com/watch?v=FpJ48a5S5lU)
- **AGENTS.md** `(layout)`
  - `AGENTS.md` is a plain markdown instruction file with no metadata. Cursor reads it from the project root and from subdirectories, and nested files combine with their parents so th…
  - [Rules](https://cursor.com/docs/rules)
  - [Does Cursor read AGENTS.md, and should you use it or Cursor rules?](https://www.aipm-registry.com/guides/cursor-rules-vs-agents-md)
  - [How to Create AGENTS.md in Cursor AI (2026)](https://www.youtube.com/watch?v=M-VbHKuYTPY)

## 13. Permissions & Safety

Permissions and safety settings control what the agent can do without asking you. Run modes decide when an action needs approval, the terminal sandbox limits file and network access for shell commands, protections block risky actions even in automatic modes,…

  - [Agent security](https://cursor.com/docs/agent/security)
  - [Run modes](https://cursor.com/docs/agent/security/run-modes)
  - [Privacy](https://cursor.com/help/security-and-privacy/privacy)
  - [The Cursor control model, explained](https://agenticcontrolplane.com/controls/cursor)

- **Agent Security**
  - Agents can act in unexpected ways because of prompt injection or model mistakes, so Cursor puts guardrails around what they can do. Sensitive actions need your approval by default…
  - [Agent security](https://cursor.com/docs/agent/security)
  - [Run modes](https://cursor.com/docs/agent/security/run-modes)
  - [Security and privacy](https://cursor.com/help/security-and-privacy/privacy)
- **Terminal Sandbox**
  - The terminal sandbox runs agent shell commands with read and write access inside your workspace and with the network blocked by default. On macOS it uses Seatbelt, and on Linux it…
  - [Run modes](https://cursor.com/docs/agent/security/run-modes)
  - [Terminal tool](https://cursor.com/docs/agent/tools/terminal)
  - [Cursor Agent: The Terminal Tool](https://www.learncursor.dev/learn/cursor-agents/agent-terminal-tool)
- **Run Modes**
  - Run modes control when the agent can run actions without asking you. Auto-review lets allowlisted calls run, sends shell commands to a sandbox when possible and checks the rest wi…
  - [Run modes](https://cursor.com/docs/agent/security/run-modes)
  - [Agent security](https://cursor.com/docs/agent/security)
  - [Cursor Auto-review Run Mode Guide](https://www.learncursor.dev/guides/cursor-auto-review-run-mode)
- **TUI Modes** `(layout)`

## 14. Customization

Customization lets you adapt Cursor to your project and your team. Rules and `AGENTS.md` hold standing instructions, skills package repeatable tasks, MCP connects external tools, plugins bundle these together, and hooks run your own scripts during the agent l…

  - [Customize Cursor](https://cursor.com/docs/customize-cursor)
  - [Rules](https://cursor.com/docs/rules)
  - [Skills](https://cursor.com/docs/skills)
  - [MCP](https://cursor.com/docs/mcp)
  - +1 more

- **Skills**
  - Skills are portable, version-controlled packages that teach the agent how to do a specific task. A skill is a folder with a `SKILL.md` file, with a `name` and `description` in fro…
  - [Skills](https://cursor.com/docs/skills)
  - [Cursor Skills](https://cursor.com/help/customization/skills)
  - [How to Create & Use SKILLS.md in Cursor](https://www.youtube.com/watch?v=DfLL5_zbWGc)
- **MCP** `(layout)`
  - MCP (Model Context Protocol) connects Cursor to external tools and data sources such as issue trackers, databases and design tools. You configure servers in `.cursor/mcp.json` for…
  - [MCP](https://cursor.com/docs/mcp)
  - [Cursor MCP — A 5-Minute Quick Start Guide](https://medium.com/@levi_yehuda/cursor-mcp-a-5-minute-quick-start-guide-3c6f214557d5)
  - [How to Use MCP Servers in Cursor](https://www.youtube.com/watch?v=5s-lvoJpMTY)
- **Hooks** `(layout)`
  - Hooks are scripts that observe, control or extend the agent loop. You define them in `.cursor/hooks.json` for events such as `preToolUse`, `beforeShellExecution`, `afterFileEdit`…
  - [Hooks](https://cursor.com/docs/hooks)
  - [Deep Dive into the new Cursor Hooks](https://blog.gitbutler.com/cursor-hooks-deep-dive)
- **Plugins** `(layout)`
  - Plugins bundle rules, skills, agents, commands, MCP servers and hooks into one package that you can share and install. You find them in the Cursor Marketplace, where official plug…
  - [Plugins](https://cursor.com/docs/plugins)
  - [Plugins reference](https://cursor.com/docs/reference/plugins)
  - [What is plugin?](https://www.learncursor.dev/learn/glossary/plugin)

## 15. Scaling Cursor

Scaling Cursor means running more work at the same time without the tasks getting in each other's way. Git worktrees give each task its own checkout, subagents split work inside one task, and Cloud Agents run many tasks in parallel on their own machines.

  - [Worktrees](https://cursor.com/docs/configuration/worktrees)
  - [Subagents](https://cursor.com/docs/subagents)
  - [Cloud Agents](https://cursor.com/docs/cloud-agent)

- **Parallel Cloud Agents**
  - Because each Cloud Agent has its own VM and branch, you can run many at the same time on different tasks. You can check on them from the Agents Window, the web, your phone, Slack,…
  - [Cloud Agents](https://cursor.com/docs/cloud-agent)
  - [Cloud Agent best practices](https://cursor.com/docs/cloud-agent/best-practices)
  - [Parallel AI Agents in Cursor 2.0: A Practical Guide](https://medium.com/towards-data-engineering/parallel-ai-agents-in-cursor-2-0-a-practical-guide-e808f89cffb9)
- **Subagents** `(layout)`
  - Subagents are specialized assistants that the main agent delegates tasks to, each with its own context window. Built-in subagents such as Explore and Browser work automatically, a…
  - [Subagents](https://cursor.com/docs/subagents)
  - [Introducing subagents](https://cursor.com/changelog/2-4#subagents)
  - [Subagents: How They Work in Claude Code, Cursor, Codex, and VS Code](https://www.morphllm.com/subagent)
  - +1 more
- **Projects**

## 16. Automation

Automation runs Cursor without you at the keyboard. Headless mode runs the agent from scripts and CI, GitHub Actions can call it in a workflow, Automations start Cloud Agents on a schedule or when an event happens, and Bugbot reviews pull requests for you.

  - [Headless CLI](https://cursor.com/docs/cli/headless)
  - [GitHub Actions](https://cursor.com/docs/cli/github-actions)
  - [Automations](https://cursor.com/docs/cloud-agent/automations)
  - [Bugbot](https://cursor.com/docs/bugbot)

- **Headless Mode**
  - Headless mode runs the agent without the interactive interface, using `agent -p "prompt"` (the `--print` flag). By default changes are only proposed, so add `--force` to let it ed…
  - [Headless CLI](https://cursor.com/docs/cli/headless)
  - [Output format](https://cursor.com/docs/cli/reference/output-format)
  - [Cursor CLI: Headless, Terminal-Native Coding (2026)](https://www.learncursor.dev/guides/cursor-cli)
- **GitHub Actions**
  - You can run Cursor CLI inside a GitHub Actions workflow to review code, fix lint errors or update docs automatically. The workflow installs the CLI, adds it to the path and runs `…
  - [GitHub Actions](https://cursor.com/docs/cli/github-actions)
  - [Cursor CLI in GitHub Actions: 12 Steps, 60 Min \[2026\]](https://shattered.io/cursor-cli-github-actions-headless-agent-2026/)
- **Bugbot**
  - Bugbot is an automated pull request reviewer that looks for bugs, security issues and quality problems and leaves comments with fix suggestions. It runs on each PR update, or when…
  - [Bugbot](https://cursor.com/docs/bugbot)
  - [Cursor Bugbot Review Guide](https://www.learncursor.dev/guides/cursor-bugbot-review)
  - [AI Code Reviews in Cursor (BugBot Tutorial)](https://www.youtube.com/watch?v=4Jw5yJgj3pQ)
- **Security Review**
- **Vulnerability Remediation**

## 17. Advanced Features

Advanced features go beyond chat and code edits. The Browser tool lets the agent test your running app, Canvas shows results as interactive views, Voice Chat lets you talk to the agent, and `/goal` keeps it working on a long task until it is done.

  - [Browser tool](https://cursor.com/docs/agent/tools/browser)
  - [Canvas tool](https://cursor.com/docs/agent/tools/canvas)
  - [Voice chat](https://cursor.com/docs/agent/voice-chat)
  - [Agent overview](https://cursor.com/docs/agent/overview)

- **Browser Tool**
  - The Browser tool lets the agent control a web view inside Cursor. It can open pages, click, type, scroll, take screenshots and read console and network output, so it can test your…
  - [Browser tool](https://cursor.com/docs/agent/tools/browser)
  - [Run End-to-End Tests from Your Terminal with Kane CLI](https://www.testmuai.com/blog/cursor-browser-automation/)
  - [NEW Cursor 2.0 Browser: SHOW to AI Agent What You Mean](https://www.youtube.com/watch?v=VK56Ww5KLww)
- **Canvas**
  - Canvases are interactive views that open next to the chat, such as dashboards, audits and reports with sections, stats and tables. Cursor creates one when a visual format suits th…
  - [Canvas tool](https://cursor.com/docs/agent/tools/canvas)
  - [Cursor Canvas Guide: What It Is and What to Build With It](https://www.learncursor.dev/guides/cursor-canvas)
  - [How to Use Cursor as a Designer](https://www.youtube.com/watch?v=SDhOpwVv25c)
- **Voice Chat**
  - Voice chat is a realtime spoken conversation with an agent: you talk, it talks back, and you can hand it coding work without typing. You start it with the waveform button in the c…
  - [Voice chat](https://cursor.com/docs/agent/voice-chat)
  - [Voice Chat with Agents](https://cursor.com/changelog/voice-chat)

## Background / unlinked side lane

These boxes are on the page but have no arrow into the main path. They may be prerequisites or side topics.

### Surfaces

- **CLI**
  - Cursor CLI brings the same agent to the terminal on macOS, Linux and Windows. You install it with a one-line script, start it with `agent`, work interactively with Agent, Plan and…
- **Desktop**
  - The desktop editor is the classic Cursor experience: code editor, Agent side panel, Tab autocomplete and diff review in one window. Use it when you want to read and edit code whil…
- **Web**
  - Cursor Web at [cursor.com/agents](http://cursor.com/agents) lets you start and follow Cloud Agents from any browser. It also covers tasks the mobile app does not, such as the edit…
- **Agent Window**
  - The Agents Window is an agent-first interface for working with many agents across repositories and environments, including local, cloud and remote SSH. It adds a diffs view for re…
- **Cloud Agents**
  - Cloud Agents run in isolated cloud VMs with a full development environment, so they keep working when your laptop is closed. Each agent clones your repository, works on its own br…
- **Integrations**
  - Integrations connect Cursor to the tools where your team already works. You can hand tasks to Cloud Agents from Slack, Linear or Jira, and get pull request reviews and agent work…
- **Cursor SDK**
  - The Cursor SDK lets you run the same agent from your own code. The TypeScript package `@cursor/sdk` and a Python SDK create an agent with `Agent.create()`, send it prompts and str…

### Shortcuts

- **Cmd+Enter**
  - `Cmd+Enter` sends your message immediately and skips the queue while the agent is busy. When the agent has suggested changes to review, the same keys accept all of them. Plain `En…
- **Cmd+/**
  - `Cmd+/` (`Ctrl+/` on Windows and Linux) loops between AI models. It lets you quickly change the model for the next message. Use the model picker when you want to see the full list.
- **Cmd+N**
  - `Cmd+N` starts a new chat, and `Cmd+R` does the same. Starting a fresh chat for each task keeps the context clean. `Cmd+T` opens a new chat tab, and `Cmd+[` and `Cmd+]` move betwe…
- **Cmd+Shift+P**
  - `Cmd+Shift+P` opens the Command Palette, which lists the commands that Cursor and your extensions provide. It is where you run `Open Agents Window` and `Open IDE`, and where you f…

### Command Cheatsheet

- **@**
  - Typing `@` opens a picker to add files, folders, terminal output, past chats, Git diffs or the browser to your prompt. The agent then reads exactly what you pointed to. In the CLI…
- **Cmd+I**
  - `Cmd+I` (`Ctrl+I` on Windows and Linux) opens the Agent in the side panel. `Cmd+L` and `Cmd+K` also toggle the side panel. It is the fastest way to start a prompt from the editor.

### Grok Build Commands & Flags

- **Cmd+Shift+L**
  - `Cmd+Shift+L` adds the code you selected in the editor to the chat as context. It gives the agent the exact lines you mean without copying and pasting. `Cmd+K` or `Cmd+L` with a s…
- **Cmd+Shift+Backspace**
  - `Cmd+Shift+Backspace` cancels the agent's current generation. When there are suggested changes to review, the same keys reject all of them, and `Cmd+Enter` accepts all of them. Us…
- **Tab**
  - In the editor, `Tab` accepts a Cursor Tab suggestion, and pressing it again jumps to the next predicted edit. In the CLI model picker, it edits the selected model. In the chat, th…
- **agent**
  - `agent` starts the Cursor CLI in interactive mode. You can pass a starting prompt, for example `agent "explain this project"`. It opens in Agent mode by default, and you can switc…
- **login**
  - `agent login` opens your default browser so you can sign in to Cursor, and stores the credentials locally. If the browser does not open, run `NO_OPEN_BROWSER=1 agent login` to pri…
- **resume**
- **version**
- **--help**
  - `--help` (or `-h`) prints the commands and options available in your installed version. It is the most reliable reference because the CLI changes between releases. Add it after a…
- **--continue**

### (All start with 'grok')

- **Shift+Tab**
  - `Shift+Tab` rotates between modes. In the editor chat input it switches to Plan Mode, and in the CLI it cycles through Agent, Plan and Ask. Use it to move from asking, to planning…
- **update**
- **logout**
  - `agent logout` signs you out and clears the stored authentication. Use it on shared machines or when you want to switch accounts. The next `agent` run will ask you to sign in agai…
- **ls**
  - `agent ls` shows your previous chats and lets you pick one to resume. It is the quickest way to return to work from an earlier session. For the most recent chat, `agent resume` is…
- **status**
  - `agent status` shows whether you are logged in and which account is active. `agent whoami` is an alias, and `--format json` gives machine-readable output. Run it first if the CLI…

### Other side boxes

- **Forking**
  - Forking copies the current conversation into a new session so you can try a different approach without losing the original. In the CLI, use `/fork`. Chats can also be moved betwee…
- **Ask**
  - Ask mode is for read-only questions. The agent searches and reads your code and answers, but it does not edit files or run commands that change anything. Use it to learn a codebas…
- **Plan**
  - Plan Mode makes the agent research the code, ask clarifying questions and write an implementation plan before any code changes. You can edit the plan and then build it. Switch to…

### Session Commands

- **--sandbox**
  - `--sandbox` sets the sandbox mode to `enabled` or `disabled`. When enabled, commands run with limited file and network access. The setting persists, and `/sandbox` changes it insi…
- **--effort**
- **--workspace**
- **--worktree**
  - `--worktree` (or `-w`) runs the agent in a new Git worktree, with a generated name if you give none. Use `--worktree-base` to base it on a branch and `--skip-worktree-setup` to sk…
- **--force**
  - `--force` (or `-f`) allows commands unless they are explicitly denied, and in print mode it lets the agent apply file changes. `--yolo` is an alias. Use it only in environments yo…
- **--output-format**
  - `--output-format` chooses how print mode formats its result: `text`, `json` or `stream-json`. `text` gives the final answer only, `json` gives structured output and `stream-json`…
- **/help**
  - `/help` shows the available slash commands, and `/help <command>` shows details for one. Commands change between versions, so this is the best way to see what your CLI supports.
- **/config**
  - `/config` opens an interactive menu for CLI settings. Changes are saved in `cli-config.json`, so they persist between sessions. It is an easy way to change options without editing…

### Context

- **/plan**
  - `/plan` switches the CLI to Plan mode, shows the current plan, or submits a prompt in Plan mode when you add text. The agent researches and proposes an approach before editing cod…
- **/usage**
- **/model**
  - `/model` opens a list of models so you can switch without restarting. Add text to filter the list, and press `Tab` to edit the selection. The change applies to the current session.
- **/clear**
  - `/clear` starts a new chat session, and `/new`, `/new-chat` and `/newchat` are aliases. Use it when you move to an unrelated task, so old context does not get in the way. Your pre…
- **/context**
- **/resume**
  - `/resume` opens a list of recent chats and resumes the one you choose. It works inside a running session, unlike `agent resume`, which you run from the shell. Your earlier context…
- **/fork**
  - `/fork` copies the current chat into a new session. The original stays unchanged, so you can explore another approach and still return. It is useful before a risky or experimental…
- **/rewind**
  - `/rewind` jumps back to an earlier message in the conversation. Use it when the agent went in a wrong direction and you want to continue from a previous point.
- **/remember**

### Extending & Scaling

- **/summarize**
  - `/summarize` condenses the conversation to reduce context use, and `/compress` is an alias. It helps when a long session starts to fill the context window. After summarizing, the…
- **/rename**
  - `/rename <name>` renames the current chat session. A clear name makes the chat easier to find later in `agent ls` or `/resume`. It is useful when you run several sessions on diffe…
- **/export**
- **/share**
- **/goal**
  - `/goal` gives the agent a long-lived objective to work on until it is fully complete. You write the objective after the command, and you can pause with `Ctrl+C`. The feature is ro…
- **/plugin**
  - `/plugin` manages plugins and marketplaces from the CLI. Use it to install, list or remove plugins without opening the editor. Plugins can add skills, rules, MCP servers and hooks.
- **/loop**
- **/workflow**
- **/tasks**
- **/mcp**
  - `/mcp` manages MCP servers inside a session. `/mcp list` shows servers and their status, and `/mcp list-tools <server>` shows that server's tools. It uses the same configuration a…
- **/remote**
- **Git Worktrees**
  - A Git worktree is a separate checkout of the same repository, so each agent task gets its own files and your main checkout stays untouched. In the Agents Window worktrees are buil…
- **Workflows**

## Needs a human look

- only 85% of content items matched to graph nodes
- 15 archived items could not be placed
- archive track `cursor` now redirects to live `grok-build`; content and graph may not describe the same product

## Unplaced archived items

- /shell (`-K5K7yT97VRC7u0IOzJyT`): no matching graph node
- mcp (`9dbuFAAgPDoz1_lMRU2v8`): no matching graph node
- /ask (`CPJulmusiWq3JQ6MmEJ0I`): no matching graph node
- /run-everything (`MjZUaSJLSU5nDMgDJaWUh`): no matching graph node
- rule (`MqUvXikwxpxBFXAw-N9ZY`): no matching graph node
- --version (`TfWEQiBQVqoisGswXRHH_`): no matching graph node
- /logs (`asAwgudVKB1b2wmtBw2G6`): no matching graph node
- /sandbox (`eLlCNxa6bqQW0JsHxIdOa`): no matching graph node
- --mode (`smTL56Wrv9nYTHaavUF2I`): no matching graph node
- /worktree (`sx2GRmZbQEYxeb05HpHQH`): no matching graph node
- /debug (`vw9cc6_33nHnNPNyhLo_d`): no matching graph node
- --workspace (`w0krRfmXp0w5EBffqF2ov`): no matching graph node
- Mobile (`wLaM_NHs7-ANFhtjYiY-F`): no matching graph node
- worker (`z8n2vx4nJF3woAoY84SyI`): no matching graph node
- resume (`zUxO8udwPhYK6J_3wAs2Z`): no matching graph node
