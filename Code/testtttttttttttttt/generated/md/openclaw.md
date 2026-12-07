# OpenClaw

**Track:** `openclaw`
**Type:** skill
**Source stats:** 118 content boxes, 25 content edges, 6 solid edges

**How to read this:** solid arrows first, then vertical layout. Side branches and checklists are shown alongside the sequence. `(layout)` means no direct arrow was found.

## 1. Introduction

Open Claw is a self-hosted AI agent gateway that connects your messaging apps to AI models you control. You run a single Gateway process on your own machine or server, and it becomes the bridge between platforms like Telegram, WhatsApp, Discord, Slack, Signal…

  - [Open Claw Docs](https://docs.openclaw.ai/)
  - [What Is OpenClaw? The Open-Source AI Agent That Actually Does Things](https://www.mindstudio.ai/blog/what-is-openclaw-ai-agent)
  - [The wild rise of OpenClaw...](https://www.youtube.com/watch?v=ssYt09bCgUY)

- **OpenClaw vs Claude Code**
  - Claude Code is Anthropic's official CLI tool for AI-assisted coding, tightly integrated with Claude models and designed for developer workflows. OpenClaw is a community-built alte…
  - [Open Claw vs Claude Code](https://docs.openclaw.ai/help/faq#what-are-the-advantages-vs-claude-code-for-web-development)
  - [OpenClaw vs. Claude Code: Which AI agent fits your workflow?](https://roadmap.sh/openclaw/vs-claude-code)
  - [OpenClaw vs Claude explained simply in 8 minutes](https://www.youtube.com/watch?v=b773XfpS7fw)
- **Use Cases**
  - Open Claw can be used for a wide range of tasks: you can connect it to your messaging apps to have it read and respond to messages on your behalf, set up scheduled jobs using cron…
  - [Showcase - OpenClaw](https://docs.openclaw.ai/start/showcase)
  - [awesome-openclaw-usecases](https://github.com/hesamsheikh/awesome-openclaw-usecases/blob/main/README.md)
  - [OpenClaw Use Cases that are actually helpful...](https://www.youtube.com/watch?v=Q7r--i9lLck)

## 2. How OpenClaw Works

Open Claw runs a single long-lived Gateway that owns all messaging surfaces and exposes a typed WebSocket API for control-plane clients like the macOS app, CLI, and web UI. When a message arrives, the Gateway routes it to the appropriate agent, which then run…

  - [OpenClaw Overview](https://docs.openclaw.ai/)
  - [Gateway Architecture](https://docs.openclaw.ai/concepts/architecture)
  - [OpenClaw Architecture, Explained: How It Works](https://ppaolo.substack.com/p/openclaw-system-architecture-overview)
  - [How OpenClaw Works: The Architecture Behind the 'Magic'](https://www.youtube.com/watch?v=CAbrRTu5xcw&t=75s)

*No subtopics.*

## 3. Setting up Open Claw

Setting up Open Claw involves installing the package via npm, running the onboarding wizard to connect your AI model provider and first communication channel, and optionally installing the Gateway as a background daemon so it starts automatically.

  - [Getting Started](https://docs.openclaw.ai/start/getting-started)
  - [Onboarding Overview](https://docs.openclaw.ai/start/onboarding-overview)
  - [How to Install OpenClaw: A Complete Setup Guide](https://roadmap.sh/openclaw/installation-guide)
  - [OpenClaw Full Tutorial for Beginners – How to Set Up and Use OpenClaw (ClawdBot / MoltBot)](https://www.youtube.com/watch?v=n1sfrc-RjyM)

*No subtopics.*

## 4. Local Machine

Running Open Claw on your local machine means installing it directly on your personal computer. This is the quickest way to get started and is good for experimentation, though it comes with limitations around uptime and accessibility from outside your network.

  - [Getting Started](https://docs.openclaw.ai/start/getting-started)
  - [How to Install OpenClaw: A Complete Setup Guide](https://roadmap.sh/openclaw/installation-guide)
  - [OpenClaw Full Tutorial for Beginners – How to Set Up and Use OpenClaw (ClawdBot / MoltBot)](https://www.youtube.com/watch?v=n1sfrc-RjyM)

- **Why and Why not?** `(layout)`
  - A local machine is the right choice if you are just getting started, experimenting with Open Claw, or running it as a personal assistant for yourself only. It requires no ongoing…
  - [Getting Started](https://docs.openclaw.ai/start/getting-started)
  - [The only OpenClaw tutorial you’ll ever need (March 2026 edition)](https://www.youtube.com/watch?v=CxErCGVo-oo)
- **Security Best Practices** `(layout)`
  - Use a local machine setup only for single-user personal use. Bind the Gateway to localhost so it is never exposed to the internet, set a strong randomly generated auth token, and…
  - [Security](https://docs.openclaw.ai/gateway/security)
  - [Gateway Runbook](https://docs.openclaw.ai/gateway)
  - [OpenClaw Security: 12 Best Practices Our Experts Recommend](https://roadmap.sh/openclaw/security-best-practices)

## 5. VPS/Cloud

Running Open Claw on a VPS or cloud platform gives you a machine that is always online and accessible from anywhere. This is the most common production setup and is recommended over running on a local machine for anything beyond experimentation.

  - [Remote Access](https://docs.openclaw.ai/gateway/remote#macos-persistent-ssh-tunnel-via-launchagent)
  - [How to Install OpenClaw: A Complete Setup Guide](https://roadmap.sh/openclaw/installation-guide)
  - [Self-Host OpenClaw on a Free VPS — Step by Step](https://cognio.so/clawdbot/self-hosting)
  - [OpenClaw Tutorial for Beginners - Full Setup Guide](https://www.youtube.com/watch?v=WDHgibiZ9S8)

- **When to Use a VPS or Cloud Server** `(layout)`
  - A VPS or cloud server is the right choice if you need your agent to be always online, reachable from anywhere, and capable of receiving webhooks from external services. It is the…
  - [Remote Access](https://docs.openclaw.ai/gateway/remote#macos-persistent-ssh-tunnel-via-launchagent)
  - [DO NOT use a VPS for OpenClaw (major warning)](https://www.youtube.com/watch?v=ev4iiGXlnh0)
- **Security Best Practices** `(layout)`
  - When running Open Claw locally, bind the Gateway to localhost only so it is never exposed directly to the internet, set a strong, randomly generated auth token, and never hardcode…
  - [Security](https://docs.openclaw.ai/gateway/security)
  - [Threat Model](https://docs.openclaw.ai/security/THREAT-MODEL-ATLAS)
  - [OpenClaw Security: 12 Best Practices Our Experts Recommend](https://roadmap.sh/openclaw/security-best-practices)
  - +1 more
- **VPS & Cloud Providers** `(layout)`
  - Open Claw runs on any VPS or cloud server that supports Node.js, so you are not locked into a specific provider. The official docs include setup guides for several popular options…
  - [Hosting and Deployment](https://docs.openclaw.ai/install#hosting-and-deployment)
  - [Best VPS hosts for OpenClaw ?](https://www.reddit.com/r/VPS/comments/1reuehc/best_vps_hosts_for_openclaw/#:~:text=Comments%20Section,a%20script%20for%20the%20setup)
  - [Run OpenClaw for $0/Month — 5 Free VPS That Actually Work in 2026](https://www.youtube.com/watch?v=EfmIl0_Naj8)

## 6. Dedicated Hardware

Running Open Claw on dedicated hardware means using a physical device like a Raspberry Pi or Mac Mini that runs continuously in your home or office. This gives you full control and low ongoing costs with no monthly cloud fees.

  - [How to Install OpenClaw: A Complete Setup Guide](https://roadmap.sh/openclaw/installation-guide)
  - [OpenClaw: The complete guide to building, training, and living with your personal AI agent](https://www.lennysnewsletter.com/p/openclaw-the-complete-guide-to-building?hide_intro_popup=true)

- **Memory System** `(layout)`
  - The memory system allows Open Claw agents to remember information across conversations. Instead of starting fresh every time, agents can store and retrieve facts, past interaction…
  - [Memory](https://docs.openclaw.ai/concepts/memory)
  - [Compaction](https://docs.openclaw.ai/concepts/compaction)
- **Proactive Core** `(layout)`
  - The proactive core is what allows Open Claw agents to act on their own initiative rather than just responding to messages. Using heartbeats, cron jobs, and standing orders, the ag…
  - [Automation & Tasks](https://docs.openclaw.ai/automation)
  - [How OpenClaw Works: Understanding AI Agents Through a Real Architecture](https://bibek-poudel.medium.com/how-openclaw-works-understanding-ai-agents-through-a-real-architecture-5d59cc7a4764)
- **Limitations** `(layout)`
  - Running Open Claw on dedicated hardware like a Raspberry Pi or Mac Mini gives you full control and no ongoing cloud fees, but the hardware itself is a constraint. Low-powered devi…
  - [Remote Access](https://docs.openclaw.ai/gateway/remote)
  - [OpenClaw Tutorial for Beginners: How to Use & Set up OpenClaw (ClawdBot)](https://www.youtube.com/watch?v=CxErCGVo-oo)
- **Raspberry Pi** `(layout)`
  - A Raspberry Pi is a small, low-cost single-board computer that can run Open Claw 24/7 with minimal power consumption. It is a popular self-hosting choice for hobbyists who want a…
  - [Raspberry Pi Hosting](https://docs.openclaw.ai/install/raspberry-pi#raspberry-pi)
  - [OpenClaw on Raspberry Pi 5: Full Setup Guide + AI Agent Demo (Step-by-Step)](https://www.youtube.com/watch?v=NqY0wF4YKXo)
  - [OpenClaw on Raspberry Pi](https://www.youtube.com/watch?v=fMtQy9msLz0)
- **Mac Mini** `(layout)`
  - A Mac Mini is a compact desktop computer that works well as a home server for Open Claw. It is more powerful than a Raspberry Pi and runs macOS, which may simplify setup for Mac u…
  - [How to set up OpenClaw on Mac mini (full tutorial)](https://www.youtube.com/watch?v=dKRJQeGIj_E)
  - [OpenClaw Installation Guide: The Setup That Actually Works!](https://www.youtube.com/watch?v=9xnWCeLhRow)

## 7. Installation

Installation covers the steps to get Open Claw onto your chosen environment. It requires a recent version of Node.js, an API key from your chosen model provider, and takes around five minutes. The core install command is `npm install -g openclaw@latest`, afte…

  - [Getting Started](https://docs.openclaw.ai/start/getting-started)

- **Docker / Isolated Install**
  - Docker lets you run Open Claw inside a container, an isolated environment that keeps it separate from the rest of your system. This makes installation cleaner, reduces conflicts w…
  - [Visit the Dedicated Docker Roadmap](https://roadmap.sh/docker)
  - [Docker Install](https://docs.openclaw.ai/install/docker)
  - [Use OpenClaw to Make a Personal AI Assistant](https://towardsdatascience.com/use-openclaw-to-make-a-personal-ai-assistant/?utm_source=roadmap&utm_medium=Referral&utm_campaign=TDS+roadmap+integration)
  - +1 more

## 8. Onboarding

Onboarding is the guided first-run process that walks you through connecting your first AI model provider and communication channel so your agent is ready to receive and respond to messages. You can run it with `openclaw onboard`.

  - [Onboarding Overview](https://docs.openclaw.ai/start/onboarding-overview)
  - [Onboarding CLI](https://docs.openclaw.ai/start/wizard)

- **Telegram**
  - Telegram is a messaging app that supports bots via a straightforward API. It is one of the easiest channels to connect to Open Claw and is recommended as the first channel for new…
  - [Telegram Channel](https://docs.openclaw.ai/channels/telegram)
  - [How to Set Up OpenClaw with Telegram (So Your AI Can Text You Back)](https://blog.mohitnagaraj.in/blog/202602/openclaw-telegram-setup)
  - [How to Connect OpenClaw to Telegram (Step-by-Step)](https://www.youtube.com/watch?v=U4wxi3tt7JU)
- **OpenAI**
  - OpenAI provides access to models like GPT-4o. Open Claw can use these models as the AI brain behind your agent by configuring your OpenAI API key in the model provider settings.
  - [OpenAI Provider](https://docs.openclaw.ai/providers/openai)
- **iMessage**
  - iMessage is Apple's built-in messaging system. The recommended way to connect it to Open Claw is via BlueBubbles, a macOS server that provides a full-featured REST API for iMessag…
  - [BlueBubbles Channel](https://docs.openclaw.ai/channels/bluebubbles)
  - [OpenClaw SMS and iMessage setup guide (Twilio, BlueBubbles, imsg)](https://lumadock.com/tutorials/openclaw-sms-imessage-setup-guide)
- **Ollama**
  - Ollama is a tool that lets you run open-source AI models locally on your own hardware, making it a natural fit for Open Claw setups where privacy, cost, or offline availability ar…
  - [Ollama Provider](https://docs.openclaw.ai/providers/ollama)
- **Auth & Model Providers** `(layout)`
  - This section covers how to connect Open Claw to AI model providers like Anthropic, OpenAI, Gemini, or Ollama by entering your API credentials. The model provider is what powers th…
  - [Provider Directory](https://docs.openclaw.ai/providers)
  - [Provider Quickstart](https://docs.openclaw.ai/providers/models)
  - [OpenClaw Model Selection & API Providers](https://www.meta-intelligence.tech/en/insight-openclaw-model-guide)
- **Discord**
  - Discord is a chat platform popular in gaming and developer communities. Open Claw connects to it via the Discord Bot API and Gateway, supporting servers, channels, and DMs.
  - [Discord Channel](https://docs.openclaw.ai/channels/discord)
  - [Set Up OpenClaw + Discord Fast (Step-by-Step)](https://www.youtube.com/watch?v=uy_wmsEwW6U)
- **Adding First Channel** `(layout)`
  - After setting up your model provider, the next step is connecting a communication channel, in other words, the platform where you will actually talk to your agent. Telegram is rec…
  - [Channels](https://docs.openclaw.ai/channels)
- **SOUL.md** `(layout)`
  - [SOUL.md](http://SOUL.md) is the file where you define the agent's personality, tone, and core behavioral guidelines. Think of it as the agent's character sheet. It shapes how it…
  - [SOUL.md Personality Guide](https://docs.openclaw.ai/concepts/soul#soul-md-personality-guide)
  - [SOUL.md Template](https://docs.openclaw.ai/reference/templates/SOUL#soul-md-template)

## 9. Hooks

Hooks are small scripts that run inside the Gateway when specific agent events fire, like `/new`, `/reset`, `/stop`, or lifecycle events. They are automatically discovered from directories and can be inspected with `openclaw hooks`.

  - [Hooks](https://docs.openclaw.ai/automation/hooks)

- **WhatsApp** `(layout)`
  - WhatsApp is the most popular channel in Open Claw. It connects via the Baileys library and requires a QR code pairing step to link your account to the Gateway.
  - [WhatsApp Channel](https://docs.openclaw.ai/channels/whatsapp)
  - [Connect OpenClaw to WhatsApp in 5 Minutes](https://www.youtube.com/watch?v=cQ6diPGtwAY)
- **Slack** `(layout)`
  - Slack is a team communication platform. Open Claw connects to it via the Bolt SDK as a workspace app, making it useful for team-based automation and internal tooling.
  - [Slack Channel](https://docs.openclaw.ai/channels/slack)
  - [Connect OpenClaw to Slack in 5 Minutes](https://www.youtube.com/watch?v=gOUbJA9YFiE)
- **Signal** `(layout)`
  - Signal is an end-to-end encrypted messaging app. Open Claw connects to it via signal-cli, making it a strong option for users who prioritize privacy in their communications with t…
  - [Signal Channel](https://docs.openclaw.ai/channels/signal)
  - [OpenClaw Signal Setup - How To Connect Signal With OpenClaw (Signal integration)](https://www.youtube.com/watch?v=fbdT7akVm2I)
- **Hook Structure** `(layout)`
  - Each hook is a directory containing a `HOOK.md` file with metadata and a `handler.ts` file with the logic to run. The metadata defines which events to listen for and what requirem…
  - [Hook Structure](https://docs.openclaw.ai/automation/hooks#hook-structure)
- **Event Types** `(layout)`
  - Open Claw hooks support a range of event types, including command events like `/new` and `/reset`, session events like compaction, agent bootstrap events, gateway startup events,…
  - [Event Types](https://docs.openclaw.ai/automation/hooks#event-types)

## 10. Webhooks

Webhooks allow external services to send HTTP requests to Open Claw to trigger agent actions. This is how you can connect third-party tools like GitHub or custom apps to your agent.

  - [Webhooks](https://docs.openclaw.ai/automation/cron-jobs#webhooks)
  - [OpenClaw webhooks explained: A complete guide](https://lumadock.com/tutorials/openclaw-webhooks-explained)

- **Securing Webhooks** `(layout)`
  - The Webhooks plugin ensures that each route is protected by shared-secret authentication, rate limiting, request size guards, and in-flight request limiting. Use a strong unique s…
  - [Webhooks Plugin](https://docs.openclaw.ai/plugins/webhooks)

## 11. Usage Best Practices

To get the most out of Open Claw, run `openclaw doctor` regularly to catch configuration drift early, and always run openclaw `security audit --deep` after any config change. Keep your workspace files like [SOUL.md](http://SOUL.md), [USER.md](http://USER.md),…

  - [CLI Reference](https://docs.openclaw.ai/cli)
  - [Vibe Coding Best Practices: How To Get Consistent Results](https://roadmap.sh/vibe-coding/best-practices)
  - [OpenClaw Cheatsheet](https://moltfounders.com/openclaw-mega-cheatsheet)

*No subtopics.*

## 12. Heartbeats

Heartbeats are periodic signals the Gateway emits on a regular interval. They can be used to confirm the agent is alive and to trigger recurring background tasks without any human input.

  - [Scheduled Tasks (Cron) vs Heartbeat](https://docs.openclaw.ai/automation#scheduled-tasks-cron-vs-heartbeat)
  - [Heartbeat](https://docs.openclaw.ai/gateway/heartbeat)
  - [OpenClaw Cron Jobs vs Heartbeat Explained](https://www.youtube.com/watch?v=KtNZ1twkc7o)

- **Interval & Active Hours** `(layout)`
  - You can configure how often heartbeats fire and restrict them to certain hours of the day, so your agent only runs automated tasks during times you define as active.
  - [Heartbeat](https://docs.openclaw.ai/gateway/heartbeat#heartbeat-gateway)
- **HEARTBEAT.md** `(layout)`
  - [HEARTBEAT.md](http://HEARTBEAT.md) is a workspace configuration file where you define what the agent should do during each heartbeat cycle — essentially a set of instructions for…
  - [HEARTBEAT.md](https://docs.openclaw.ai/gateway/heartbeat#heartbeat-md-optional)
  - [HEARTBEAT.md Template](https://docs.openclaw.ai/reference/templates/HEARTBEAT)

## 13. Automating Tasks

Open Claw supports several mechanisms for running tasks automatically, including hooks, webhooks, heartbeats, and cron jobs, so your agent can act without waiting for a human to send a message.

  - [Automation Overview](https://docs.openclaw.ai/automation)
  - [OpenClaw (Clawdbot) use cases: 9 automations + 4 wild builds that actually work](https://www.youtube.com/watch?v=52kOmSQGt_E)

*No subtopics.*

## 14. Cron Jobs

Cron jobs are scheduled tasks that run at specific times or intervals. They allow you to automate recurring actions like summaries, cleanups, or reports without any human prompt.

  - [Scheduled Tasks](https://docs.openclaw.ai/automation/cron-jobs)
  - [OpenClaw Cron Jobs vs Heartbeat Explained](https://www.youtube.com/watch?v=KtNZ1twkc7o)

- **Managing & Disabling Jobs** `(layout)`
  - You can list, pause, and delete cron jobs from the command line, giving you control over which scheduled tasks are active at any given time.
  - [Managing jobs](https://docs.openclaw.ai/automation/cron-jobs#managing-jobs)
- **Creating Skills** `(layout)`
  - You can write your own skills by creating a `SKILL.md` file with instructions and placing it in your workspace's `skills/` folder. This lets you teach the agent new behaviors tail…
  - [Creating Skills](https://docs.openclaw.ai/tools/creating-skills)
  - [Create Unlimited OpenClaw Skills | Full Tutorial (Upstage Studio Skill)](https://www.youtube.com/watch?v=aYsPTu7VzEs)
- **Installing from ClawHub** `(layout)`
  - ClawHub is a community repository of pre-built skills. You can browse and install skills from ClawHub directly, saving time compared to building them from scratch.
  - [ClawHub](https://clawhub.ai/)
  - [What is ClawHub?](https://docs.openclaw.ai/tools/clawhub)
- **Security Risks (Skills)** `(layout)`
  - Installing third-party skills carries risk since a skill can define instructions or tool access that could be misused. It is important to review skills from external sources befor…
  - [Security and moderation](https://docs.openclaw.ai/tools/clawhub#security-and-moderation)
  - [OpenClaw Security: 12 Best Practices Our Experts Recommend](https://roadmap.sh/openclaw/security-best-practices)

## 15. Sessions

A session is the conversation context tied to a specific agent and chat source. Direct messages share one session by default, but you can isolate each sender into their own context, strongly recommended if more than one person can message your agent. All sess…

  - [Session Management](https://docs.openclaw.ai/concepts/session)
  - [Session Pruning](https://docs.openclaw.ai/concepts/session-pruning)
  - [OpenClaw Session Management Explained](https://www.dench.com/blog/openclaw-session-management)

*No subtopics.*

## 16. Skills

Skills are modular capability packages that extend what your agent can do. Each skill is a markdown file injected into the system prompt that gives the agent context and guidance for using specific tools or following specific workflows.

  - [Skills](https://docs.openclaw.ai/tools/skills)
  - [Skills Config](https://docs.openclaw.ai/tools/skills-config)
  - [What are OpenClaw Skills? A 2026 Developer’s Guide](https://www.digitalocean.com/resources/articles/what-are-openclaw-skills)
  - [Everything You Need to Know About OpenClaw Skills (Beginner to Pro)](https://www.youtube.com/watch?v=kvTYp6uB_zQ)

*No subtopics.*

## 17. Plugins

Plugins are packages that can register any combination of capabilities: channels, model providers, tools, skills, speech, image generation, and more. Some are bundled with Open Claw, and others are published by the community on npm.

  - [Tools and Plugins](https://docs.openclaw.ai/tools)
  - [Plugins](https://docs.openclaw.ai/tools/plugin)
  - [Create OpenClaw AI Plugin for Extra Features and Skills | Step-by-Step Guide for Beginners](https://www.youtube.com/watch?v=baHEUzqatK4)

- **Installing Plugins**
  - Plugins are installed via `openclaw plugins install` followed by the package name or path. Once installed, they become available to all agents in your workspace.
  - [Install and Configure](https://docs.openclaw.ai/tools/plugin)
- **Creating Plugins**
  - You can build your own plugins to add custom functionality to Open Claw, such as integrating a new service or adding a new type of tool the agent can call.
  - [Building Plugins](https://docs.openclaw.ai/plugins/building-plugins)
- **Security Risks (Plugins)**
  - Plugins run at a deeper level than skills and can have significant access to your system. Open Claw installs plugin dependencies with `--ignore-scripts` to reduce risk, but you sh…
  - [Install and Configure](https://docs.openclaw.ai/tools/plugin)
  - [Threat Model](https://docs.openclaw.ai/security/THREAT-MODEL-ATLAS)
  - [OpenClaw Security: 12 Best Practices Our Experts Recommend](https://roadmap.sh/openclaw/security-best-practices)

## 18. MCP

MCP (Model Context Protocol) is an open standard for connecting AI models to external tools and data sources. Open Claw supports MCP, allowing your agent to call tools from any MCP-compatible server.

  - [mcp](https://docs.openclaw.ai/cli/mcp#mcp)
  - [How to Set Up OpenClaw MCP Server](https://fast.io/resources/openclaw-mcp-setup/)

*No subtopics.*

## 19. Multi-Agents

Multi-agent mode lets you run several specialized agents in the same Open Claw gateway, each with its own workspace, auth profiles, and session store. They can operate independently or be coordinated through routing rules and shared memory.

  - [Multi-Agent Routing](https://docs.openclaw.ai/concepts/multi-agent)
  - [Sub-Agents](https://docs.openclaw.ai/tools/subagents)

- **Routing Rules**
  - Routing rules determine which agent handles which incoming messages. Open Claw uses a deterministic, most-specific-wins system: peer matches beat channel-wide rules, which beat th…
  - [Multi-Agent Routing](https://docs.openclaw.ai/concepts/multi-agent)
  - [Channel Routing](https://docs.openclaw.ai/channels/channel-routing)

## Background / unlinked side lane

These boxes are on the page but have no arrow into the main path. They may be prerequisites or side topics.

### Understand the Differences

- **Gateway**
  - The Gateway is the single always-on process that handles routing, the control plane, and all channel connections. It runs on a single multiplexed port that serves the WebSocket co…
- **Agents**
  - An agent in Open Claw is a fully isolated unit with its own workspace folder containing its personality and configuration files, its own state directory that holds auth profiles a…
- **Agent Loop**
  - When Open Claw receives a message, it runs a full agent loop rather than returning a single response. The loop validates the message, resolves the model, assembles the system prom…
- **Context Window**
  - The context window is the amount of conversation history, instructions, and tool results the AI model can see at once when generating a response. Open Claw manages this carefully…
- **Channels**
  - Channels are the messaging platforms through which users interact with Open Claw, and each one connects to the single Gateway process that routes incoming messages to the right ag…
- **Skills**
  - OpenClaw uses AgentSkills-compatible skill folders to teach the agent how to use tools. A skill is a markdown file injected into the system prompt that gives the agent context, co…

### Isolated Install

- **Anthropic**
  - Anthropic is the company behind the Claude family of models. Connecting Open Claw to Anthropic lets you use Claude as your agent's underlying model, which is well-suited for reaso…
- **Gemini**
  - Gemini is Google's family of AI models. Open Claw supports Gemini as an alternative model provider, giving you access to Google's AI infrastructure for powering your agents.

### Open Claw in Action

- **Workspace Settings**
  - Workspace settings define the environment your agent operates in, including its identity, behavioral guidelines, and what it knows about you. These are stored in a set of markdown…
- **Gateway Settings**
  - Gateway settings control how the Open Claw server behaves, including the port it listens on, authentication tokens, and which interfaces it binds to. These settings are critical f…
- **Adding Daemon**
  - A daemon is a background process that runs continuously without needing a terminal window open. Configuring Open Claw as a daemon ensures it starts automatically and keeps running…

### Command Cheatsheet

- **AGENTS.md**
  - [AGENTS.md](http://AGENTS.md) describes the agents available in your workspace, their roles, and how they relate to each other. It is used when running multiple agents to clarify…
- **USER.md**
  - [USER.md](http://USER.md) contains information about you: your preferences, context, and anything you want the agent to know about you by default. The agent reads this to personal…
- **MEMORY.md**
  - [MEMORY.md](http://MEMORY.md) is a persistent file where the agent stores important facts it has learned over time. It is regularly updated so the agent can recall relevant inform…
- **memory/YYYY-MM-DD.md**
  - These are dated memory log files that store a record of what happened on a specific day. They give the agent a chronological history that it can reference when needed, and are cre…
- **Other Workspace Files**
  - Open Claw recognizes several other special markdown files that are automatically injected into the agent's context at startup. [BOOT.md](http://BOOT.md) contains instructions that…
- **openclaw onboard**
  - `openclaw onboard` walks you through the initial setup process interactively, helping you connect your model provider and first channel step by step.
- **openclaw doctor**
  - The `openclaw doctor` command checks your Open Claw installation for common configuration problems and misconfigurations. It is the first thing to run when something is not workin…
- **openclaw doctor --deep**
  - `openclaw doctor --deep` is an extended version of `openclaw doctor` that performs a more thorough diagnostic check, scanning system services for extra gateway installs and deeper…

### Setup & Health

- **openclaw security audit**
  - `openclaw security audit` scans your Open Claw setup for potential security vulnerabilities such as exposed ports, weak tokens, or insecure configurations. You can also run `openc…
- **openclaw gateway**
  - `openclaw gateway` is the main command for interacting with the gateway process. It is the entry point for all gateway-related operations from the command line.
- **openclaw gateway start | stop | restart**
  - `openclaw gateway start`, `openclaw gateway stop`, and `openclaw gateway restart` control the lifecycle of the Open Claw gateway process, starting it up, shutting it down, or rest…

### Gateway

- **openclaw channels list**
  - `openclaw channels list` displays all the communication channels currently connected to your Open Claw gateway, along with their status.
- **openclaw channels login**
  - `openclaw channels login` initiates the authentication flow for a specific channel, allowing Open Claw to connect to it on your behalf.

### Channels

- **openclaw channels add --channel**
  - `openclaw channels add --channel` adds a new communication channel to your Open Claw setup, specifying which platform to connect.
- **openclaw channels remove --channel**
  - `openclaw channels remove --channel` disconnects and removes a channel from your Open Claw configuration.
- **openclaw channels status --probe**
  - `openclaw channels status --probe` actively checks the connection status of your channels by probing them, rather than just reporting cached status.
- **openclaw models list | set | status**
  - `openclaw models list`, `openclaw models set`, and `openclaw models status` let you view the AI models available in your setup, switch between them, and check which one is current…
- **openclaw models auth add**
  - `openclaw models auth add` is the interactive auth helper. It can launch a provider auth flow (OAuth/API key) or guide you into manual token paste, depending on the provider you c…

### Models

- **openclaw models auth setup-token**
  - `openclaw models auth setup-token` stores the authentication token for a model provider, allowing Open Claw to make authenticated API calls on your behalf. It is part of the broad…
- **openclaw cron list**
  - `openclaw cron list` shows all the scheduled tasks currently registered in Open Claw along with their schedules and status.
- **openclaw cron add**
  - `openclaw cron add` registers a new scheduled task, letting you define what the agent should do and when it should trigger automatically.

### Memory & Cron

- **openclaw memory index**
  - `openclaw memory index` rebuilds the search index for all memory files, ensuring the agent can efficiently retrieve relevant information from its stored memories.
- **openclaw memory search "query"**
  - `openclaw memory search "query"` lets you search through the agent's stored memories using a keyword or phrase, useful for checking what the agent has remembered about past conver…
- **openclaw backup create**
  - `openclaw backup create` generates a snapshot of your Open Claw configuration and memory files so you can restore your setup if something goes wrong.

### Slash Commands (/)

- **/new**
  - `/new` starts a fresh conversation with the agent, clearing the current context so you are beginning from a clean slate. It also triggers the session-memory hook to save the previ…
- **/status**
  - `/status` asks the agent to report its current state, including active tasks, connected channels, and any pending operations. It also shows provider usage and quota for the curren…
- **/model**
  - `/model` is a directive that lets you switch the AI model the agent is currently using. You can pass a number from the model picker, a full `provider/model` string, or use `/model…
- **/context**
  - `/context` explains what context the agent is currently working with. You can use `/context list` for a summary, `/context detail` for a breakdown of per-file, per-tool, per-skill…
- **/compact**
  - `/compact` is a text-only command that compresses or summarizes the current conversation context to free up space in the context window without losing essential information. You c…
- **/help**
  - `/help` displays a list of available slash commands and a brief description of what each one does. It also works as an inline shortcut, meaning it can be embedded in a normal mess…
- **/stop**
  - `/stop` interrupts the agent if it is currently in the middle of a task or loop, bringing it to a halt immediately. It targets the active chat session directly so it can abort the…
- **/reset**
  - `/reset` resets the agent's current state, clearing any ongoing task or context and returning it to its idle state. Like `/new`, it triggers the session-memory hook before resetti…
- **/usage**
  - `/usage` controls the per-response usage footer appended to normal replies. It takes `off`, `tokens`, `full`, or `cost` as arguments. `/usage cost` prints a local cost summary fro…
- **/think**
  - `/think` is a directive that sets the agent's thinking level before responding. It takes `off`, `minimal`, `low`, `medium`, `high`, or `xhigh` as arguments. Higher levels make the…
- **/fast**
  - `/fast` is a directive that toggles fast mode for the current session. It takes `on`, `off`, or `status` as arguments. Fast mode maps to different provider-level behaviors dependi…
- **/reasoning**
  - `/reasoning` is a directive that enables or disables extended reasoning mode. It takes `on`, `off`, or `stream` as arguments. When set to `on`, the agent sends a separate message…
- **/config**
  - `/config` reads and writes your on-disk `openclaw.json` configuration file directly from chat. It is disabled by default and requires `commands.config: true` in your config to ena…
- **/allowlist**
  - `/allowlist` lists, adds, or removes entries from the sender allowlist that controls who can interact with the agent. Add and remove operations require `commands.config: true` to…
- **/mcp**
  - `/mcp` manages OpenClaw-managed MCP server definitions from chat. It is disabled by default and requires `commands.mcp: true` to enable. It supports `show`, `get`, `set`, and `uns…
- **/plugins**
  - `/plugins` lets you inspect discovered plugins and toggle their enablement from chat. It is disabled by default and requires `commands.plugins: true` to enable. It supports `list`…

## Checklists

### Security checkist

- [ ] **Deploy on an isolated VPS, VM, or dedicated device, not your PC**
  - Running Open Claw on a dedicated, isolated machine rather than your personal computer limits the blast radius if something goes wrong and keeps your agent separate from your sensi…
  - [Security](https://docs.openclaw.ai/gateway/security)
  - [Remote Access](https://docs.openclaw.ai/gateway/remote#macos-persistent-ssh-tunnel-via-launchagent)
  - [How to Secure OpenClaw - Complete Security Guide with Private Models](https://www.youtube.com/watch?v=jPslceOAbv0)
- [ ] **Run OpenClaw as a non-root user**
  - Running as a non-root user means that even if the agent is compromised, an attacker cannot gain full system access. It is a basic but important layer of defense for any production…
  - [Security](https://docs.openclaw.ai/gateway/security)
- [ ] **Bind the gateway to localhost, not `0.0.0.0` and secure ports 18789 and 18793**
  - Binding to localhost means the gateway only accepts connections from the same machine, not from the open internet. You can then use a reverse proxy or Tailscale to selectively exp…
  - [Gateway Runbook](https://docs.openclaw.ai/gateway)
  - [Tailscale](https://docs.openclaw.ai/gateway/tailscale)
- [ ] **Set a strong gateway auth token before exposing any service**
  - The auth token is the password that protects your gateway from unauthorized access. It should be long, random, and unique and never shared or committed to version control.
  - [Security](https://docs.openclaw.ai/gateway/security)
- [ ] **Enable device pairing and maintain a minimal sender allowlist**
  - Device pairing ensures only verified devices can talk to your agent. Keeping the allowlist minimal means only the people or systems you explicitly trust can send it messages.
  - [Pairing](https://docs.openclaw.ai/channels/pairing#pairing)
  - [Allowlists (DM + groups) - terminology](https://docs.openclaw.ai/gateway/security)
- [ ] **Never hardcode API keys: use environment variables**
  - API keys stored directly in code or config files can be accidentally exposed through logs, version control, or error messages. Always use environment variables or a secrets manage…
  - [Security](https://docs.openclaw.ai/gateway/security)
- [ ] **Start in read-only mode and widen permissions deliberately**
  - Starting with minimal permissions and only expanding them as needed is a safer approach than granting broad access upfront. Open Claw supports tool allow and deny lists per agent…
  - [Security](https://docs.openclaw.ai/gateway/security)
  - [Sandboxing](https://docs.openclaw.ai/gateway/sandboxing)
- [ ] **Never trust external content (emails, web pages) to prevent prompt injection**
  - Prompt injection is an attack where malicious text in an email, webpage, or file tricks the agent into taking unintended actions. Treating all external content as untrusted input…
  - [Threat Model](https://docs.openclaw.ai/security/THREAT-MODEL-ATLAS)
- [ ] **Run `openclaw security audit --deep` after every config change**
  - Every configuration change is an opportunity to accidentally introduce a vulnerability. Running a deep security audit after changes catches problems before they become incidents.
  - [Quick check: openclaw security audit](https://docs.openclaw.ai/gateway/security)
  - [Formal Verification (Security Models)](https://docs.openclaw.ai/security/formal-verification)
- [ ] **Update OpenClaw regularly: many security fixes ship in patch releases**
  - Open Claw releases often include security patches. Staying up to date ensures you are not running with known vulnerabilities that have already been fixed upstream.
- [ ] **Rotate all credentials immediately if a breach is suspected**
  - If you think your setup has been compromised, changing all API keys, tokens, and passwords immediately limits how long an attacker can maintain access.
