# Codex

**Track:** `codex`
**Type:** skill
**Source stats:** 113 content boxes, 39 content edges, 9 solid edges

**How to read this:** solid arrows first, then vertical layout. Side branches and checklists are shown alongside the sequence. `(layout)` means no direct arrow was found.

## 1. Introduction

Codex is OpenAI's coding agent. It reads your codebase, edits files, runs commands and tests, and reports what it changed. You can use it from the terminal with the open-source Codex CLI, in the ChatGPT desktop app, in your editor, on the web and from your ph…

  - [Quickstart](https://learn.chatgpt.com/docs/quickstart)
  - [Codex 101 - Introduction and Onboarding](https://academy.openai.com/public/clubs/builders-etkn1/resources/codex-101-introduction-and-onboarding-2026-03-18)
  - [OpenAI Codex Crash Course – Build & Deploy Apps with Autonomous AI](https://www.youtube.com/watch?v=o3CX_Y59_74)

- **What is a Coding Agent?**
  - A coding agent is an AI system that can write, test and debug code on its own to complete a task. Unlike autocomplete, it can read many files, run shell commands, see the results…
  - [Visit the Dedicated AI Agents Roadmap](https://roadmap.sh/ai-agents)
  - [Codex CLI](https://learn.chatgpt.com/docs/cli)
  - [Glossary](https://learn.chatgpt.com/docs/glossary)
  - +1 more
- **What is Agentic Loop?**
  - An agentic loop is the cycle an agent repeats until a task is done. The model reasons over the current context, calls a tool such as reading a file or running a command, observes…
  - [Codex Glossary](https://learn.chatgpt.com/docs/glossary)
  - [Permissions and sandboxing](https://learn.chatgpt.com/docs/sandboxing)
  - [What Is an Agentic Loop? The New Meta for AI Coding Agents](https://www.mindstudio.ai/blog/what-is-an-agentic-loop-ai-coding-agents)
  - +1 more
- **Codex vs Claude vs Cursor**

## 2. Setting Up

To set up the Codex CLI, install it, run `codex` in a project folder and sign in. On macOS and Linux the install script is `curl -fsSL https://chatgpt.com/codex/install.sh | sh`, and a PowerShell script exists for Windows. You can also install with `npm insta…

  - [Codex CLI](https://learn.chatgpt.com/docs/cli)
  - [Codex CLI on GitHub](https://github.com/openai/codex)

- **Subscription Plans**
  - Codex is included with ChatGPT Free, Go, Plus, Pro, Business, Edu and Enterprise plans. Higher plans give more usage and add cloud features such as automatic code review and Slack…
  - [Codex pricing](https://learn.chatgpt.com/docs/pricing)
- **API usage**
  - You can sign in to Codex with an OpenAI API key instead of a ChatGPT account. API usage is billed at standard API rates and follows the models available to your key. Cloud feature…
  - [Codex pricing](https://learn.chatgpt.com/docs/pricing)
  - [Non-interactive mode](https://learn.chatgpt.com/docs/non-interactive-mode)

## 3. Ways to use Codex

Codex runs on several surfaces that share the same agent. The CLI works in your terminal, the ChatGPT desktop app manages many projects at once, and editor extensions bring it beside your code. The web and mobile apps let you start and follow tasks from anywh…

  - [Codex overview](https://learn.chatgpt.com/docs)

*No subtopics.*

## 4. Using Codex

Using Codex means giving it a task, watching it work and reviewing the result. You describe the outcome, Codex explores the code, makes changes and runs checks, and you approve or redirect it along the way. The same loop applies in the terminal, the desktop a…

  - [Prompting](https://learn.chatgpt.com/docs/prompting)
  - [Codex CLI](https://learn.chatgpt.com/docs/cli)

- **Your First Task**
  - A good first task is small and easy to check, such as asking Codex to explain the project or fix a failing test. Open a project folder, run `codex`, and give a clear prompt with t…
  - [Codex CLI](https://learn.chatgpt.com/docs/cli)
  - [Quickstart](https://learn.chatgpt.com/docs/quickstart)
- **Sol** `(layout)`
  - GPT-6.1 Sol (`gpt-6.1-sol`) is built for repeated, long-running work across code, apps and documents. The docs describe its performance as close to Astra at a lower cost. It is th…
  - [Models](https://learn.chatgpt.com/docs/models)
  - [Subagents](https://learn.chatgpt.com/docs/agent-configuration/subagents)

## 5. Codex Models

Codex works with the GPT-6 model family, and each model suits a different kind of work. Astra is the most capable, Sol handles long-running work at a lower cost, Terra is fast with strong visual understanding and computer use, and Luna is the most efficient f…

  - [Models](https://learn.chatgpt.com/docs/models)
  - [Model selection](https://learn.chatgpt.com/docs/model-selection)

- **Astra**
  - GPT-6 Astra (`gpt-6-astra`) is the most capable model available in Codex. It is built for complex work across code, apps and research that needs sustained reasoning and judgment.…
  - [Models](https://learn.chatgpt.com/docs/models)
  - [Codex pricing](https://learn.chatgpt.com/docs/pricing)
- **Terra**
  - GPT-6.1 Terra (`gpt-6.1-terra`) is a fast, efficient model for clear writing, visual understanding and computer use. It suits tasks where Codex works from screenshots or acts acro…
  - [Models](https://learn.chatgpt.com/docs/models)
- **Luna** `(layout)`
  - GPT-6 Luna (`gpt-6-luna`) is the most cost-efficient model, meant for focused, high-volume tasks such as summarization, extraction and narrow coding jobs. It has by far the larges…
  - [Models](https://learn.chatgpt.com/docs/models)
  - [Subagents](https://learn.chatgpt.com/docs/agent-configuration/subagents)

## 6. Basic Workflows

Most Codex work follows a few repeatable patterns: exploring a codebase, writing a good prompt, planning before editing, fixing bugs and reviewing the diff. Each pattern works the same in the CLI, the app and the IDE. Start with the one that matches your task…

  - [Prompting](https://learn.chatgpt.com/docs/prompting)
  - [Codex CLI](https://learn.chatgpt.com/docs/cli)

- **Explore Codebases**
  - Codex can read a repository and explain how it is organized before you change anything. Ask it for an overview, to trace where a feature is implemented, or to list the files invol…
  - [Codex CLI](https://learn.chatgpt.com/docs/cli)
- **Write Effective Prompts**
  - An effective prompt states the goal, gives the context, names the constraints and says how to check the result. For code, that means reproduction steps, the files that matter, bou…
  - [Prompting](https://learn.chatgpt.com/docs/prompting)
- **Plan, Edit & Test**
  - For anything beyond a small change, ask Codex to plan first with `/plan`, then let it edit, then have it run the tests. Planning surfaces misunderstandings before they become code…
  - [Prompting](https://learn.chatgpt.com/docs/prompting)
  - [Long-running work](https://learn.chatgpt.com/docs/long-running-work)
- **Fix Bugs & Refactoring**
  - For bug fixes, give Codex the error message, the steps to reproduce it and the expected behavior. It can find the cause, apply a fix and run the tests to confirm. For refactoring,…
  - [Prompting](https://learn.chatgpt.com/docs/prompting)
- **Review Diffs**
  - Reviewing the diff is how you stay in control of what Codex changed. Use `/diff` to see all edits, including new files, and `/review` to have a separate reviewer check them. You c…
  - [Code review](https://learn.chatgpt.com/docs/code-review)
- **apply** `(layout)`
  - `codex apply` applies the latest diff from a Codex Cloud task to your local working tree. You pass the task ID, and the command is also available as `codex a`. Use it to bring clo…
  - [codex apply](https://learn.chatgpt.com/docs/developer-commands?surface=cli#cli-codex-apply)
  - [Codex Cloud](https://learn.chatgpt.com/docs/cloud)

## 7. Sessions

A session is a saved Codex conversation, including its context and history. Codex stores your sessions so you can come back to them, branch them and clean them up. You can resume the latest one, fork an earlier one into a new chat, and archive or delete the o…

  - [CLI command overview](https://learn.chatgpt.com/docs/developer-commands?surface=cli#cli-command-overview)

- **Resuming**
  - Resuming reopens a saved session with its context. Use `codex resume` to pick one, `codex resume --last` for the most recent, or `/resume` inside the terminal UI. This lets you co…
  - [codex resume](https://learn.chatgpt.com/docs/developer-commands?surface=cli#cli-codex-resume)
- **Archive & Delete**
  - Archiving hides a saved session from the picker without deleting it, and you can restore it with `codex unarchive`. Deleting removes the session permanently, including its descend…
  - [codex archive and codex unarchive](https://learn.chatgpt.com/docs/developer-commands?surface=cli#cli-codex-archive-and-codex-unarchive)
- **--help** `(layout)`
  - `--help` prints the commands and options available in your installed version. It is the most reliable reference, because the list of flags and slash commands changes between relea…
  - [CLI global flags](https://learn.chatgpt.com/docs/developer-commands?surface=cli#cli-global-flags)
- **--model** `(layout)`
  - `--model` (or `-m`) overrides the configured model for one run, for example `codex -m gpt-6.1-sol`. The same setting can be made permanent with `model` in `config.toml`. Inside a…
  - [CLI global flags](https://learn.chatgpt.com/docs/developer-commands?surface=cli#cli-global-flags)
  - [Models](https://learn.chatgpt.com/docs/models)
- **Manage Context**
  - The context window is the amount of information the model can consider at once. Long sessions fill it, and quality can drop as old details crowd out new ones. Compaction summarize…
  - [Prompting](https://learn.chatgpt.com/docs/prompting#context)
  - [Managing the context window](https://developers.openai.com/api/docs/guides/conversation-state?api-mode=responses#managing-the-context-window)
  - [Codex Context Window: Limits, Compaction, and AGENTS.md](https://iceberglakehouse.com/posts/2026-03-context-openai-codex/)

## 8. Customization

Customization lets you extend Codex beyond its built-in behavior. Skills package repeatable workflows, MCP connects external tools and data, plugins bundle both for sharing, and `config.toml` holds your settings. Start with `AGENTS.md` and a few skills, and a…

  - [Codex configuration](https://learn.chatgpt.com/docs/configuration)

- **Skills**
  - A skill is a folder with a `SKILL.md` file that teaches Codex a repeatable workflow. The file needs a `name` and a `description`, and it can include scripts, references and assets…
  - [Build skills](https://learn.chatgpt.com/docs/build-skills)
  - [Codex Skills 101: Build Reusable AI Workflows with SKILLS.md](https://dev.to/proflead/codex-skills-101-build-reusable-ai-workflows-with-skillsmd-42fe)
  - [Best Codex Skills That Add the Most Value in 2026](https://www.firecrawl.dev/blog/best-codex-skills)
  - +1 more
- **MCP** `(layout)`
  - The Model Context Protocol connects Codex to external tools and data. Each server has a `[mcp_servers.<name>]` table in `config.toml`, and it is either a local STDIO process or a…
  - [MCP in Codex](https://learn.chatgpt.com/docs/extend/mcp)
  - [OpenAI Codex CLI with the Bright Data MCP Server](https://brightdata.com/blog/ai/codex-cli-with-web-mcp)
  - [OpenAI Codex Tutorial #9 - MCP Servers](https://www.youtube.com/watch?v=zfYEZ3_Nnkc)
- **config.toml** `(layout)`
  - `config.toml` is Codex's main settings file, found at `~/.codex/config.toml`. A trusted project can add its own `.codex/config.toml` for project-specific settings. It holds the mo…
  - [Codex configuration](https://learn.chatgpt.com/docs/configuration)
  - [Config basics](https://learn.chatgpt.com/docs/config-file/config-basic)
  - [Codex config.toml (2026): Add Any Custom Provider in 6 Lines](https://www.morphllm.com/codex-provider-configuration)
  - +1 more
- **Plugins** `(layout)`
  - A plugin is an installable bundle of capabilities. It can include skills, MCP server connections, hooks and browser extensions, and it is distributed through a marketplace shared…
  - [Plugins](https://learn.chatgpt.com/docs/plugins)
  - [Best Codex Plugins and Tools to Up Your Productivity in 2026](https://composio.dev/content/best-codex-plugins)
  - [Codex Plugins Just Dropped: Skills, Apps, and MCP in One Place](https://www.youtube.com/watch?v=3Q-KGwcsCZY)

## 9. Models & Usage

Models and usage decide how well Codex performs and how fast you use your allowance. Larger models and higher reasoning effort give better results on hard tasks but use more of your limits. Smaller models are faster and cheaper for simple work. Match the sett…

  - [Models](https://learn.chatgpt.com/docs/models)
  - [Codex pricing](https://learn.chatgpt.com/docs/pricing)

- **Choosing Models**
  - Choose a model by the kind of task. Use Astra for the hardest reasoning, Sol for long-running work at a lower cost, Terra for visual and computer-use tasks, and Luna for narrow, h…
  - [Model selection](https://learn.chatgpt.com/docs/model-selection)
  - [Models](https://learn.chatgpt.com/docs/models)
- **Reasoning Efforts**
  - Reasoning effort controls how much reasoning budget the model uses before answering. Higher effort helps with planning and hard debugging, and lower effort reduces latency and cos…
  - [Model selection](https://learn.chatgpt.com/docs/model-selection)
  - [Reasoning effort](https://learn.chatgpt.com/docs/config-file/config-basic#reasoning-effort)
  - [Codex Thinking Effort Guide: Levels, Models, Max vs Ultra](https://agiflow.io/blog/codex-model-thinking-effort-guide)
- **Usage Limits**
  - Included usage is measured in estimated messages per five-hour window for each model, and the numbers differ between Astra, Sol, Terra and Luna. Pro currently has no five-hour lim…
  - [Codex pricing](https://learn.chatgpt.com/docs/pricing)
  - [Understanding ChatGPT and Codex usage limits](https://help.openai.com/en/articles/20001625-understanding-chatgpt-and-codex-usage-limits)
  - [Codex Usage Limits and Pricing in 2026](https://www.developersdigest.tech/blog/codex-usage-limits-pricing-2026)
  - +1 more
- **Fast Mode**
  - Fast mode is a service tier that returns results sooner at a higher credit cost. You toggle it with `/fast` when the current model offers it. On eligible plans, Sol also has an Ul…
  - [Managing Codex Speed](https://learn.chatgpt.com/docs/agent-configuration/speed)
  - [Fast mode](https://developers.openai.com/api/docs/guides/fast-mode)
  - [Is Codex Fast Mode Worth It? 2.5x the Credits for 1.5x the Speed (I Tested It Live)](https://openclawdc.com/blog/codex-fast-mode-worth-it/)

## 10. Project Instructions

Project instructions give Codex standing guidance so you do not repeat yourself in every prompt. They live in `AGENTS.md` files that Codex reads at the start of a run. Use them for how to build and test, the conventions to follow and the rules specific to a f…

  - [AGENTS.md](https://learn.chatgpt.com/docs/agent-configuration/agents-md)

- **AGENTS.md**
  - `AGENTS.md` is a markdown file with persistent instructions for Codex. A global file lives in your Codex home folder, and project files live from the repository root down to your…
  - [AGENTS.md](https://learn.chatgpt.com/docs/agent-configuration/agents-md)
  - [Codex AGENTS.md: Team Instructions Explained](https://www.verdent.ai/guides/codex-agents-md-explained)
  - [OpenAI Codex Tutorial #6 - Using the AGENTS.md file](https://www.youtube.com/watch?v=NlNuoH5PPl4)

## 11. Permissions & Approvals

Permissions decide what Codex can do without asking you. Two settings work together: the sandbox limits what commands can read, write and reach, and the approval policy decides when Codex must pause for your confirmation. You choose a combination through perm…

  - [Permissions](https://learn.chatgpt.com/docs/permissions)
  - [Permission modes](https://learn.chatgpt.com/docs/permission-modes)
  - [Agent approvals & security](https://learn.chatgpt.com/docs/agent-approvals-security#sandbox-and-approvals)
  - [Sandboxing and approvals](https://learn.chatgpt.com/docs/sandboxing)

- **Sandbox Modes**
  - The sandbox is an enforced boundary around the commands Codex runs. `read-only` lets Codex inspect files but not change them, `workspace-write` allows edits inside the workspace a…
  - [Sandboxing and approvals](https://learn.chatgpt.com/docs/sandboxing)
  - [A Deep Dive into Codex Windows Sandbox](https://jonny-johnson.medium.com/a-deep-dive-into-codex-windows-sandbox-a2489bf4ae91)
  - [Codex Sandbox, Explained](https://www.agent37.com/blog/codex-sandbox)
- **Approval Policies**
  - The approval policy controls when Codex stops to ask you. The supported values are `on-request`, where Codex works inside the sandbox and asks before going beyond it, and `never`,…
  - [Sandboxing and approvals](https://learn.chatgpt.com/docs/sandboxing)
  - [Agent approvals & security](https://learn.chatgpt.com/docs/agent-approvals-security#sandbox-and-approvals)
  - [Codex CLI approval_policy Configuration: on-request, never, Granular Policies, and Rules](https://smartscope.blog/en/generative-ai/chatgpt/codex-cli-approval-policy-implementation/)

## 12. Scaling Codex

Scaling Codex means running more work at once without the tasks colliding. You can use Git worktrees to give each task its own checkout, run several sessions in parallel, and delegate focused work to subagents. Parallel work is safest when each task writes to…

  - [Subagents](https://learn.chatgpt.com/docs/agent-configuration/subagents)
  - [Long-running work](https://learn.chatgpt.com/docs/long-running-work)

- **Git Worktrees**
  - A Git worktree is a second checkout of the same repository, so each task gets its own files and branch. Codex can create one for you: start with `codex --worktree`, use `/worktree…
  - [Worktrees](https://learn.chatgpt.com/docs/environments/git-worktrees)
  - [Codex App: Worktrees, Automations and Your First Commit](https://omidsaffari.com/blog/codex-app)
  - [Codex App Worktrees: A Practical Workflow](https://www.youtube.com/watch?v=yVU_nqyZ35Q)
  - +1 more
- **Subagents**
  - Subagents are specialized agents that Codex spawns to work in parallel and report back. They keep noisy output such as logs and exploration notes out of the main thread. Built-in…
  - [Subagents](https://learn.chatgpt.com/docs/agent-configuration/subagents)
  - [OpenAI Codex Subagents: Complete Beginner Guide](https://proflead.dev/posts/codex-subagents-explained/)
  - [Master Codex Subagents In 8 Minutes](https://www.youtube.com/watch?v=1XB22Jx2YXI)
- **Parallel Sessions**
  - You can run several Codex chats at the same time, each with its own context. Parallel chats should not edit the same files, so give each one a separate worktree or a separate part…
  - [How to Run Multiple Codex CLI Sessions at Once](https://www.codeagentswarm.com/en/guides/run-multiple-codex-sessions)
  - [Codex CLI multiple sessions: parallel work without branch chaos](https://getbaton.dev/guides/codex-cli-multiple-sessions)
  - [OpenAI Codex Tutorial #11 - Running Tasks in Parallel](https://www.youtube.com/watch?v=Xt7BZYhJXkg)

## 13. Code Review

Codex can review code at several points. `/review` and `codex review` check local changes, such as uncommitted work, a branch against its base or a single commit, and report findings without editing files. On GitHub, Codex can review pull requests automatical…

  - [Code review](https://learn.chatgpt.com/docs/code-review)
  - [GitHub integration](https://developers.openai.com/codex/integrations/github)
  - [How to Use Codex CLI for Code Review](https://inventivehq.com/knowledge-base/openai/how-to-use-codex-for-code-review)
  - [Code review is no longer the bottleneck](https://www.youtube.com/watch?v=IZXv6a78NDw)

*No subtopics.*

## 14. Images & Web Search

Codex accepts images and can search the web. Add screenshots, designs or diagrams with `--image`, by pasting into the composer, or by dragging a file in. Web search uses a cached index by default in local sessions, and `--search` or `web_search = "live"` swit…

  - [Image inputs](https://learn.chatgpt.com/docs/image-inputs)
  - [Web search](https://learn.chatgpt.com/docs/web-search)
  - [Codex images: attach screenshots, generate images and know the limits](https://kipt.me/guides/codex-images)

*No subtopics.*

## 15. CI/CD

Codex can run inside your CI/CD pipeline to review pull requests, apply patches or generate reports. The usual building blocks are `codex exec` for the non-interactive run and the official GitHub Action. Authenticate with an API key stored as a secret, keep t…

  - [Non-interactive mode](https://learn.chatgpt.com/docs/non-interactive-mode)
  - [Codex GitHub Action](https://learn.chatgpt.com/docs/github-action)
  - [Codex Security CI/CD overview](https://learn.chatgpt.com/docs/security/cli/ci)
  - [Codex Exec in CI: Practical Guide to Headless OpenAI Agents](https://www.developersdigest.tech/blog/codex-exec-ci-headless-guide)

- **Non-Interactive Mode**
  - Non-interactive mode runs Codex without the terminal UI through `codex exec`. You pass a prompt as an argument or through stdin, and Codex runs the task and prints the final messa…
  - [Non-interactive mode](https://learn.chatgpt.com/docs/non-interactive-mode)
  - [Codex Exec: Run OpenAI Codex Safely from the Terminal](https://www.deployhq.com/blog/codex-exec-terminal-guide)
  - [Codex Exec in CI: Practical Guide to Headless OpenAI Agents](https://www.developersdigest.tech/blog/codex-exec-ci-headless-guide)
- **GitHub Actions**
  - The `openai/codex-action@v1` action installs the Codex CLI and runs `codex exec` inside a GitHub workflow. You give it a prompt or a prompt file, a sandbox setting and your API ke…
  - [Codex GitHub Action](https://learn.chatgpt.com/docs/github-action)
  - [How to Set Up AI Code Review in GitHub Actions](https://www.samuelfaj.com/en/blog/how-to-set-up-ai-code-review-in-github-actions/)
  - [AI Fixed My Code While I Slept! (OpenAI Codex + Github Actions)](https://www.youtube.com/watch?v=y6JUy244oso)

## 16. Hooks

Hooks run your own scripts at points in Codex's lifecycle. Events include `SessionStart`, `UserPromptSubmit`, `PreToolUse`, `PermissionRequest`, `PostToolUse`, `SubagentStart`, `SubagentStop` and `Stop`. A hook receives JSON on stdin and can add context, allo…

  - [Hooks](https://learn.chatgpt.com/docs/hooks)
  - [Hooks vs. Skills in Codex Plugins](https://www.mindstudio.ai/blog/hooks-vs-skills-codex-plugins-deterministic-checks-never-left-to-model)
  - [Hooks in Codex: What They Are and How to Use](https://www.c-sharpcorner.com/article/hooks-in-codex-what-they-are-and-how-to-use?srsltid=AYCX9vJDbSkDLtY5NRYe4o1zUgQFeccfhPigZvRSYmAAt7yMbLw8KsG6)
  - [Codex Hooks Reference: PreToolUse, PostToolUse, Examples](https://agenticcontrolplane.com/blog/codex-cli-hooks-reference)

*No subtopics.*

## Background / unlinked side lane

These boxes are on the page but have no arrow into the main path. They may be prerequisites or side topics.

### Surfaces

- **CLI**
  - The Codex CLI is a coding agent that runs locally in your terminal. You start it with `codex` inside a project, describe a task, and Codex inspects the code, edits files and runs…
- **Desktop**
  - The ChatGPT desktop app is a graphical home for Codex on macOS, Windows and Linux. It lets you run several projects in parallel, keeps every chat visible and supports scheduled ta…
- **Web**
  - Codex on the web runs in your browser at [chatgpt.com](http://chatgpt.com). You sign in with your ChatGPT account, choose where Codex should work and send a task. Web tasks run in…
- **Mobile**
  - The ChatGPT mobile app lets you start and follow Codex tasks from your phone. You can run a task in Codex Cloud or control a project on your own computer after pairing it with a Q…
- **Editor Extensions**
  - The Codex IDE extension works beside your code in the editor. It can use your open files, selected code and recent chats as context, and you review its edits in place. It supports…
- **Codex cloud**
  - Codex Cloud runs coding tasks on remote infrastructure instead of your machine. You create an environment with your repositories, setup scripts, internet access rules and secrets,…
- **Integrations**
  - Codex connects to the tools where your team already works. On GitHub it can review pull requests automatically and respond to `@codex` mentions, and it can also start tasks from i…

### Command Cheatsheet

- **Ctrl+C**
  - `Ctrl+C` interrupts what Codex is doing in the terminal UI. Use it to stop a turn that is going in the wrong direction. It is also commonly used to leave the session, as an altern…
- **Ctrl+O**
  - `Ctrl+O` copies the latest completed Codex output to your clipboard. It is the keyboard shortcut for `/copy`. Use it to grab a finished response or plan without selecting text by…

### Shortcuts

- **Ctrl+L**
  - `Ctrl+L` clears and redraws the terminal screen without starting a new conversation. Your chat and context stay as they are, so it only cleans up the display. Use `/clear` instead…
- **Ctrl+R**
  - `Ctrl+R` opens a search through your prompt history. You type part of an earlier prompt and Codex shows matches you can reuse. It saves retyping long instructions you have used be…
- **Ctrl+G**
  - `Ctrl+G` opens the current prompt in your external editor, as set by the `$VISUAL` or `$EDITOR` environment variable. This is useful for writing long, multi-line prompts with your…
- **Esc + Esc**
  - Pressing `Esc` twice on an empty composer lets you edit your previous message. Pressing it again goes further back through earlier messages. When you send the edited message, the…

### Codex Commands & Flags

- **TAB**
  - Pressing `Tab` while Codex is running queues a follow-up prompt, slash command or `!` command to run after the current turn. This lets you line up the next instruction without int…
- **Slash Commands (/)**
  - Typing `/` in the composer opens the list of built-in slash commands. They control the session from inside the terminal UI: choosing a model, changing permissions, planning, revie…
- **!**
  - Starting a prompt with `!` runs the rest as a local shell command instead of sending it to the model. The command runs under your current approval and sandbox settings. Use it for…
- **codex**
  - `codex` starts the interactive terminal UI in the current directory. You can pass an optional starting prompt, for example `codex "explain this project"`, and attach images with `…
- **login**
  - `codex login` signs you in. It supports ChatGPT OAuth, device auth for remote or headless machines with `--device-auth`, an API key piped in with `--with-api-key`, and an access t…
- **exec**
  - `codex exec` runs Codex non-interactively, so you can use it in scripts and CI. Progress goes to stderr and the final message goes to stdout, which makes it easy to pipe. Useful f…
- **doctor**
  - `codex doctor` generates a diagnostic report about your setup. It checks the installation, configuration, authentication, runtime and Git health. Run it first when something is no…
- **mcp**
  - `codex mcp` manages MCP servers from the command line. The subcommands `add`, `get`, `list`, `login`, `logout` and `remove` cover the whole lifecycle, including OAuth sign-in for…
- **--ask-for-approval**
  - `--ask-for-approval` (or `-a`) sets when Codex pauses for your approval before running a command. The values are `on-request`, where Codex works inside the sandbox and asks before…

### (All start with 'codex')

- **@**
  - Typing `@` opens a fuzzy file search in the composer. Choosing a result inserts that file path into your prompt, so Codex looks at exactly the file you mean. The `/mention` comman…
- **resume**
  - `codex resume` continues a previous interactive session. Run it alone to pick from your saved sessions, add `--last` for the most recent one, or pass a session ID. Use `codex exec…
- **logout**
  - `codex logout` removes the stored credentials from your machine. Use it on shared computers or when you want to switch accounts. After logging out, the next `codex` run asks you t…
- **review**
  - `codex review` runs a non-interactive code review. You can point it at uncommitted changes with `--uncommitted`, at a branch diff with `--base`, or at a single commit with `--comm…
- **update**
  - `codex update` checks for a newer Codex CLI version and applies it when your install supports self-update. If you installed with npm or Homebrew, you can also update through that…

### Other side boxes

- **Forking**
  - Forking copies a session into a new chat and keeps the original transcript unchanged. Use `codex fork` or `/fork` to try another approach without losing the first one. It is also…

### Session Commands

- **--cd**
  - `--cd` (or `-C`) sets the working directory Codex uses before it starts. It lets you launch Codex on a project without first changing folders in your shell. The directory becomes…
- **--sandbox**
  - `--sandbox` (or `-s`) selects the sandbox policy for commands that Codex runs. The options are `read-only`, `workspace-write` and `danger-full-access`. Most local work uses `works…
- **--image**
  - `--image` (or `-i`) attaches one or more images to the first prompt. Separate several paths with commas or repeat the flag. It is useful for error screenshots, design mockups and…
- **--search**
  - `--search` turns on live web search for the run. By default, local Codex sessions use a cached search index, which lowers the risk of prompt injection from web pages. Live search…
- **--add-dir**
  - `--add-dir` grants write access to an extra directory alongside the main workspace. You can repeat it for several paths. It is the usual fix when a task needs to edit a sibling pa…
- **--profile**
  - `--profile` (or `-p`) loads a named profile on top of your base configuration. The profile is a `profile-name.config.toml` file in your Codex home directory. Profiles let you swit…
- **--worktree**
  - `--worktree` starts Codex in a new managed Git worktree. The changes stay isolated from your current checkout, so you can run a task without touching unfinished work. It works for…
- **--yolo**
  - `--yolo` is the short form of `--dangerously-bypass-approvals-and-sandbox`. It runs every command without approvals and without a sandbox, so Codex can change anything your user a…
- **/model**
  - `/model` chooses the active model and, when the model supports it, the reasoning effort. Use it to move to a stronger model for a hard task or a cheaper one for simple work. The c…
- **/permissions**
  - `/permissions` changes what Codex can do without asking, in the middle of a session. You can switch between profiles such as Ask for approval, Approve for me and Full access. Tigh…
- **/approve**
  - `/approve` retries one recent action that automatic review denied. When Approve for me is on, a reviewer agent can reject a request. If you disagree, `/approve` lets you allow tha…
- **/init**
  - `/init` generates an `AGENTS.md` scaffold in the current directory. The file gives Codex persistent instructions for the project, such as build and test commands and coding conven…

### Context

- **/plan**
  - `/plan` switches Codex to plan mode, optionally with a prompt. Codex proposes an approach before it changes anything, so you can correct the direction first. For long tasks, plan…
- **/diff**
  - `/diff` shows the Git diff of the working tree, including files Git does not track yet. Use it to check what Codex changed before you commit or run tests. It works inside a Git re…
- **/review**
  - `/review` asks Codex to review your working tree. A dedicated reviewer reads the selected diff, such as uncommitted changes or a branch against its base, and reports prioritized f…
- **/status**
  - `/status` shows the current session configuration and token usage. It confirms the active model, approval policy, writable roots and how much context remains. Use it when Codex be…
- **/compact**
  - `/compact` summarizes the visible chat to free up context. Codex keeps the key points and drops the detail, so a long session can continue without hitting the context limit. Use i…
- **/new**
  - `/new` starts a new chat inside the same CLI session. The context is reset, but you stay in the same terminal and repository. `/clear` does a similar thing and also clears the ter…
- **/fork**
  - `/fork` copies the current chat into a new one. The original transcript stays untouched, so you can try a different approach and still go back. Use it before a risky change or whe…
- **/fast**
  - `/fast` toggles the Fast service tier for models that offer one. Fast mode returns results sooner but uses more credits, so it fits work you are waiting on. The setting persists u…

### Extending & Scaling

- **/resume**
  - `/resume` opens your saved chats and resumes the one you pick. Use it to continue earlier work without leaving the terminal UI. The command-line equivalent is `codex resume`.
- **/mention**
  - `/mention` attaches a file or folder to the chat. Codex then looks at exactly what you point to instead of searching for it. Typing `@` in the composer gives the same result with…
- **/recap**
  - `/recap` generates a summary of the current conversation without compacting it. Your context stays intact, and you get a short catch-up on what has happened. It is handy when you…
- **/copy**
  - `/copy` copies the latest completed Codex output to your clipboard. Use it to take a finished answer or plan without selecting text manually. `Ctrl+O` does the same.
- **/mcp**
  - `/mcp` lists the MCP tools configured for the session, and adding `verbose` shows server details. Use it to check which external tools Codex can call. Servers themselves are added…
- **/skills**
  - `/skills` lets you browse and select a local skill. Choosing one adds it to your prompt so Codex follows its instructions. You can also type `$` followed by the skill name to call…
- **/goal**
  - `/goal` sets, edits, pauses, resumes, shows or clears a task goal. The goal text works as both the first prompt and the completion criteria, so Codex keeps working until the outco…
- **/subagents**
  - `/subagents` switches the active subagent thread. When Codex spawns subagents, each one works in its own thread, and this command lets you inspect or continue one from the main se…
- **/hooks**
  - `/hooks` shows and manages lifecycle hooks. Hooks that you did not manage yourself must be reviewed and trusted here before they run, and a changed hook needs a new review. You ca…
- **/plugins**
  - `/plugins` lists installed and discoverable plugins. From there you can inspect a plugin's tools, install one from a configured marketplace, or turn it on or off. Start a new sess…
- **/memories**
  - `/memories` configures how Codex uses and generates memory. You can turn memory injection or memory generation on or off without leaving the terminal UI. Memories are information…
- **/import**
  - `/import` brings a Claude Code or Cursor setup into Codex. It can import supported configuration, projects and chats into Codex configuration and local files. Use it when you are…

## Needs a human look

- 4 archived items could not be placed

## Unplaced archived items

- Project Conventions (`HIIffno2aEqu1mUEJePZP`): no matching graph node
- Git Checkpoints (`PXeYH0zkYXjIBK28VX5GB`): no matching graph node
- Custom Agents (`ngBQEm3Pn20cRugPKsJ_p`): no matching graph node
- Initialize a Project (`tUW1f-aQBTAkIddEXgGR9`): no matching graph node
