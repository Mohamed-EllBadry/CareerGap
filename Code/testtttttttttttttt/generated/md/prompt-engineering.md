# Prompt & Context Engineering

**Track:** `prompt-engineering`
**Type:** skill
**Source stats:** 70 content boxes, 30 content edges, 10 solid edges

**How to read this:** solid arrows first, then vertical layout. Side branches and checklists are shown alongside the sequence. `(layout)` means no direct arrow was found.

## 1. Introduction

Prompt engineering is the practice of writing inputs that get useful, reliable outputs from a large language model. It involves clear instructions, examples, output formats and reasoning techniques such as chain of thought. Context engineering widens the view…

  - [What is prompt engineering?](https://www.ibm.com/think/topics/prompt-engineering)
  - [What is context engineering?](https://www.ibm.com/think/topics/context-engineering)
  - [What Is Prompt Engineering? | Introduction to Prompt Engineering In 6 Minutes | Simplilearn](https://www.youtube.com/watch?v=BzIF4hrEgyk)
  - [Context engineering explained: What every AI developer should know](https://www.youtube.com/watch?v=BBPQYtR7oUk)

- **Prompt vs Context Eng.**
  - Prompt engineering focuses on the wording and structure of the instructions you send to a model. Context engineering decides what information goes into the model's context window…
  - [Context Engineering vs. Prompt Engineering - DataHub](https://datahub.com/blog/context-engineering-vs-prompt-engineering/)
  - [Context engineering vs. prompt engineering - Elastic](https://www.elastic.co/search-labs/blog/context-engineering-vs-prompt-engineering)
  - [Beyond Prompting: The Power of Context Engineering - Towards Data Science](https://towardsdatascience.com/beyond-prompting-the-power-of-context-engineering/?utm_source=roadmap&utm_medium=Referral&utm_campaign=TDS+roadmap+integration)
  - +1 more

## 2. LLM Basics

An LLM generates text by predicting the next token from all the tokens before it, then repeating the process. Base models are trained on raw text and simply continue it, while instruct models get extra training to follow instructions and hold conversations. M…

  - [How Transformer LLMs Work - DeepLearning.AI](https://www.deeplearning.ai/short-courses/how-transformer-llms-work/)
  - [New to LLMs? Start Here - Towards Data Science](https://towardsdatascience.com/new-to-llms-start-here/?utm_source=roadmap&utm_medium=Referral&utm_campaign=TDS+roadmap+integration)
  - [What are large language models (LLMs)? - IBM](https://www.ibm.com/think/topics/large-language-models)
  - [How Large Language Models Work](https://www.youtube.com/watch?v=5sLYAQS9sWQ)

- **Open vs Closed Models**
  - Closed models, such as GPT, Claude and Gemini, are used through a provider's API and their weights are not public. Open-weights models, such as Llama, Qwen, DeepSeek and Mistral,…
  - [Open Source vs Closed Source LLMs: Which to Choose (2026)](https://aicomparison.ai/open-source-vs-closed-source-llms/)
  - [Open Source vs Closed LLMs Guide - HatchWorks](https://hatchworks.com/blog/gen-ai/open-source-vs-closed-llms-guide/)
  - [Open Source vs Closed AI: LLMs, Agents & the AI Stack Explained](https://www.youtube.com/watch?v=_QfxGZGITGw)
- **Model Size & Cost**
  - Models come in different sizes, from small and fast ones to large frontier models. Larger models are usually more capable but cost more per token and respond more slowly. Many app…
  - [Choosing the right model - BentoML](https://bentoml.com/llm/getting-started/choosing-the-right-model)
  - [Beyond vibes: How to properly select the right LLM for the right task - AWS](https://aws.amazon.com/blogs/machine-learning/beyond-vibes-how-to-properly-select-the-right-llm-for-the-right-task/)
  - [The LLM Inference Trilemma: Throughput, Latency, Cost - DigitalOcean](https://www.digitalocean.com/blog/llm-inference-tradeoffs)
  - +2 more
- **Model Differences**

## 3. What is a Prompt?

A prompt is the input you give a model to get a response. It usually combines an instruction, optional background or data, examples and a description of the output format you want. Clearer and more specific prompts produce more predictable results.

  - [Prompt engineering: overview and guide](https://cloud.google.com/discover/what-is-prompt-engineering)
  - [Basics of Prompting - DAIR.AI](https://www.promptingguide.ai/introduction/basics)
  - [Introduction to Prompting](https://emergent.sh/glossary/prompt)
  - [What is Prompt Engineering? - AWS](https://aws.amazon.com/what-is/prompt-engineering/)

- **Delimiters & XML Tags**
  - Delimiters are markers such as triple backticks, quotes or headings that separate one part of a prompt from another. XML tags like `<document>` and `<instructions>` do the same jo…
  - [Use XML tags to structure your prompts - Anthropic](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/use-xml-tags)
  - [Delimiters and Separators in Prompts (Why They Matter)](https://prompt-architects.com/blog/397-delimiters-and-separators-in-prompts-why-they-matter)
  - [Prompting best practices - Anthropic](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices)
  - +1 more
- **Prompt Templates**
  - A prompt template is a prompt with placeholders, such as `{{customer_name}}`, that your code fills in at run time. It keeps the fixed instructions separate from the changing input…
  - [Prompt templates](https://developers.cloudflare.com/style-guide/how-we-docs/how-we-ai/prompt-templates/)
  - [Elements of a Prompt - DAIR.AI](https://www.promptingguide.ai/introduction/elements)
  - [Prompt Templates: The Secret Sauce for Smarter AI Prompts 🚀](https://raghunitb.medium.com/blog-6-prompt-templates-the-secret-sauce-for-smarter-ai-prompts-e28475ff651b)

## 4. Prompt Structure

Prompt structure is how you organize the parts of a prompt so the model can tell them apart. A common layout puts the role or task first, then the context or data, then the output requirements. Separating sections clearly reduces confusion, especially when th…

  - [Prompting best practices - Anthropic](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices)
  - [Prompt Structure and Key Parts - LearnPrompting](https://learnprompting.org/docs/basics/prompt_structure)
  - [Elements of a Prompt - DAIR.AI](https://www.promptingguide.ai/introduction/elements)
  - [Google's 9 Hour AI Prompt Engineering Course In 20 Minutes](https://www.youtube.com/watch?v=p09yRj47kNM&t=20s)

*No subtopics.*

## 5. Prompting Approaches

Prompting approaches are the basic ways of shaping a request to a model. They differ in how many examples you give and where the instructions and background sit. The most common are zero-shot, few-shot, system, role and contextual prompting. Most real prompts…

  - [Prompt engineering overview - Anthropic](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/overview)
  - [Prompting Techniques - DAIR.AI](https://www.promptingguide.ai/techniques)

- **Zero-Shot**
  - Zero-shot prompting means asking the model to do a task with no examples, relying only on the instruction. It works well for common tasks such as summarizing, translating or answe…
  - [Zero-Shot Prompting - DAIR.AI](https://www.promptingguide.ai/techniques/zeroshot)
  - [Introduction to Zero-Shot Techniques - LearnPrompting](https://learnprompting.org/docs/advanced/zero_shot/introduction)
  - [What is zero-shot prompting? - IBM](https://www.ibm.com/think/topics/zero-shot-prompting)
  - +1 more
- **One-Shot / Few-Shot**
  - One-shot and few-shot prompting include one or several worked examples in the prompt before the real input. The model copies the pattern, which helps with output format, tone and…
  - [Few-Shot Prompting - DAIR.AI](https://www.promptingguide.ai/techniques/fewshot)
  - [Few-Shot Prompting - LearnPrompting](https://learnprompting.org/docs/basics/few_shot)
  - [What is few shot prompting? - IBM](https://www.ibm.com/think/topics/few-shot-prompting)
  - +1 more
- **System Prompting**
  - A system prompt is a set of instructions given before the conversation that sets the model's behavior, rules and output format. It usually holds the role, constraints, tone and ba…
  - [What is a System Prompt?](https://coursiv.io/blog/what-is-a-system-prompt)
  - [What is a system prompt?](https://hsph.harvard.edu/advanced-learning-academy/news/system-prompt/)
  - [User prompts vs. system prompts: What's the difference? - Regie.ai](https://www.regie.ai/blog/user-prompts-vs-system-prompts)
  - +1 more

## 6. Reasoning Techniques

Reasoning techniques are prompting methods that help a model work through problems step by step or check its own answers. Some change how the model reasons, such as chain of thought, while others improve reliability by comparing or reviewing several outputs.…

  - [Reasoning LLMs Guide - DAIR.AI](https://www.promptingguide.ai/guides/reasoning-llms)
  - [Prompting Techniques - DAIR.AI](https://www.promptingguide.ai/techniques)
  - [What Are Large Reasoning Models (LRMs)? Smarter AI Beyond LLMs](https://www.youtube.com/watch?v=enLbj0igyx4)

*No subtopics.*

## 7. Tools & Agents

Tools let a model act beyond generating text, for example by searching, querying a database or running code. Agents use tools in a loop and decide their own steps. Prompting for them means describing tools clearly, setting limits and keeping the context focus…

  - [Tool use overview - Anthropic](https://platform.claude.com/docs/en/agents-and-tools/tool-use/overview)
  - [Building effective agents - Anthropic](https://www.anthropic.com/engineering/building-effective-agents)
  - [Function Calling in AI Agents](https://www.promptingguide.ai/agents/function-calling)
  - [What is Tool Calling? Connecting LLMs to Your Data](https://www.youtube.com/watch?v=h8gMhXYAv1k)

*No subtopics.*

## 8. Controlling Outputs

Controlling outputs means shaping the format, length, style and variability of a model's response. Some controls are written in the prompt, such as asking for JSON. Others are API settings, such as maximum tokens or temperature. Applications that read the out…

  - [LLM Settings (Temperature, Top-K, Top-P) - DAIR.AI](https://www.promptingguide.ai/introduction/settings)
  - [Mastering Prompt Engineering: Format, Length, and Audience - Techlasi](https://techlasi.com/savvy/mastering-prompt-engineering-format-length-and-audience-examples-for-2024/)

- **Structured Outputs**
  - Structured outputs are responses in a fixed format such as JSON, XML or a table, so code can read them reliably. You can request them in the prompt by describing the fields and sh…
  - [Structured Output - Google Gemini API](https://ai.google.dev/gemini-api/docs/structured-output)
  - [Structured Outputs - Anthropic](https://platform.claude.com/docs/en/build-with-claude/structured-outputs)
  - [Generating Structured Outputs from LLMs - Towards Data Science](https://towardsdatascience.com/generating-structured-outputs-from-llms/?utm_source=roadmap&utm_medium=Referral&utm_campaign=TDS+roadmap+integration)
- **Output Limits**
  - Output limits control how much a model writes and where it stops. They keep responses short enough for your use case and keep cost and latency down. The main tools are a maximum t…
  - [Increase Output Consistency - Anthropic](https://platform.claude.com/docs/en/test-and-evaluate/strengthen-guardrails/increase-consistency)
  - [General Tips for Designing Prompts - DAIR.AI](https://www.promptingguide.ai/introduction/tips)
- **Sampling Parameters** `(layout)`
  - Sampling parameters control how a model picks the next token from its probability distribution. They set how random or repetitive the output is. The main ones are temperature, top…
  - [LLM Settings (Temperature, Top-K, Top-P) - DAIR.AI](https://www.promptingguide.ai/introduction/settings)
  - [LLM Parameters Explained: A Practical Guide with Examples - LearnPrompting](https://learnprompting.org/blog/llm-parameters)
  - [Temperature vs Top-P vs Top-K (and Models That Ignore Them)](https://prompt-architects.com/blog/48-temperature-top-p-top-k-explained)

## 9. Multimodal Inputs

Multimodal inputs let a model work with images, PDFs, audio and sometimes video, as well as text. Prompts should say what to look at and what to extract, for example "list the line items and totals from this invoice." Check results on small or low-quality det…

  - [How to Write Multimodal Prompts for Images, Video, Audio, and Files](https://promptessor.com/blog/multimodal-prompting-guide)
  - [Multimodal Prompts: Concepts & Applications](https://www.emergentmind.com/topics/multimodal-prompts)
  - [Multimodal text and image prompting](https://developers.google.com/solutions/ai-images)
  - [What is Multimodal AI? How LLMs Process Text, Images, and More](https://www.youtube.com/watch?v=J51oZYcNvP8)

*No subtopics.*

## 10. Anatomy of Context

The context is everything the model sees in one request. It usually includes the system prompt, tool definitions, retrieved documents, memory, the conversation history and the latest user message. Each part uses tokens from the same window. Knowing what is in…

  - [What is context engineering?](https://www.ibm.com/think/topics/context-engineering)
  - [Effective context engineering for AI agents - Anthropic](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)
  - [Context Engineering Clearly Explained](https://www.youtube.com/watch?v=jLuwLJBQkIs)
  - [Context engineering explained: What every AI developer should know](https://www.youtube.com/watch?v=BBPQYtR7oUk)

- **Context Sources**
  - Context sources are the places where information in the context comes from. Common ones are user input, documents, databases, APIs, tool results, previous conversations and stored…
  - [What is context engineering?](https://www.youtube.com/watch?v=BBPQYtR7oUk)
  - [The Context Layer for AI: What Enterprises Get Wrong - DataHub](https://datahub.com/blog/context-layer-for-ai/)
  - [Most devs don't understand how context windows work](https://www.youtube.com/watch?v=-uW5-TaVXu4)
- **Context Failure Modes**
  - Context failure modes are common ways that context causes bad output. Poisoning is when a wrong fact enters the context and keeps being reused. Distraction is when too much detail…
  - [How Long Contexts Fail - Drew Breunig](https://www.dbreunig.com/2025/06/22/how-contexts-fail-and-how-to-fix-them.html)
  - [The 4 Failure Modes of Agent Context in Production](https://redis.io/blog/the-4-failure-modes-of-agent-context/)
  - [RAG Failure Patterns, Explained](https://www.youtube.com/watch?v=1nI0hX9dvD4)
  - +1 more
- **What is a Context Layer?**

## 11. Managing Context

Managing context means choosing what goes into the context window, in what order, and what to remove as a task goes on. The goal is to give the model what it needs for the current step and nothing more. Techniques include retrieval, memory, compaction, isolat…

  - [Effective context engineering for AI agents - Anthropic](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)
  - [Context Engineering as Your Competitive Edge](https://towardsdatascience.com/context-engineering-as-your-competitive-edge/)
  - [Context Engineering Guide](https://www.promptingguide.ai/guides/context-engineering-guide)
  - [Context Engineering Clearly Explained](https://www.youtube.com/watch?v=jLuwLJBQkIs)

*No subtopics.*

## 12. Prompt Evaluation

Prompt evaluation is measuring how well a prompt performs on a set of test cases. Instead of judging a few outputs by eye, you run the prompt on many inputs and score the results. It shows whether a change really helps and where the prompt fails.

  - [LLM evaluation: a beginner's guide - Evidently AI](https://www.evidentlyai.com/llm-guide/llm-evaluation)
  - [Define success criteria and build evaluations - Anthropic](https://platform.claude.com/docs/en/test-and-evaluate/develop-tests)
  - [What is prompt evaluation? How to test prompts with metrics and judges](https://www.braintrust.dev/articles/what-is-prompt-evaluation)
  - [Welcome to the LLM evaluation course](https://www.youtube.com/watch?v=rHs0sP7b5fM&list=PL9omX6impEuMgDFCK_NleIB0sMzKs2boI)

- **Building Eval Sets**
  - An eval set is a collection of test inputs, often with expected outputs or scoring criteria. Good sets include typical cases, edge cases and past failures. They start small, with…
  - [Define success criteria and build evaluations - Anthropic](https://platform.claude.com/docs/en/test-and-evaluate/develop-tests)
  - [Demystifying evals for AI agents - Anthropic](https://www.anthropic.com/engineering/demystifying-evals-for-ai-agents)
  - [AI Evaluation Design Guide: Building Evals That Actually Measure What Matters](https://www.institutepm.com/knowledge-hub/ai-evaluation-design-guide)
  - +1 more
- **LLM-as-Judge**
  - LLM-as-judge uses a model to score another model's outputs against criteria, such as accuracy, tone or completeness. It scales to many outputs where human review would be slow. Ju…
  - [LLM as a Judge: What It Is, How It Works, and Best Practices](https://roadmap.sh/ai-engineer/llm-as-a-judge)
  - [LLM-as-a-judge vs. human evaluation: Why together is better - SuperAnnotate](https://www.superannotate.com/blog/llm-as-a-judge-vs-human-evaluation)
  - [LLM as a Judge: Scaling AI Evaluation Strategies](https://www.youtube.com/watch?v=trfUBIDeI1Y)
- **Regression Testing**
  - Regression testing reruns your eval set every time a prompt, model or context setup changes. It catches cases where a change that fixes one problem breaks something that used to w…
  - [Automated Regression Testing: The Complete 2026 Guide](https://roadmap.sh/ai-engineer/automated-regression-testing)
  - [Watch the language: A tutorial on regression testing for LLMs - Evidently AI](https://www.evidentlyai.com/blog/llm-regression-testing-tutorial)
  - [Regression Testing for LLMs: Golden Datasets Explained](https://www.youtube.com/watch?v=7vqU_Yj5kUc)

## 13. Context Evaluation

Context evaluation checks whether the information given to the model is good, separately from the prompt. For RAG systems this means asking whether retrieval found the right documents, and whether the answer is supported by them. Measuring these two parts sep…

  - [4 RAG Metrics to Improve Retrieval and Generation](https://www.splunk.com/en_us/blog/artificial-intelligence/rag-metrics.html)
  - [AI Agent Context Evaluation: How to Test a Context Change](https://alignbase.com/blogs/ai-agent-context-evaluation/)
  - [AI Agent Evaluation - Machine Learning Mastery](https://machinelearningmastery.com/effective-context-engineering-for-ai-agents-a-developers-guide/)
  - [RAGAS: How to Evaluate a RAG Application](https://www.youtube.com/watch?v=5fp6e5nhJRk)

*No subtopics.*

## 14. Prompt Management

Prompt management is how a team stores, versions, reviews and monitors the prompts used in a product. Prompts are treated like code: they have owners, history and tests. This makes changes safe and easy to roll back, and shows how a prompt performs in product…

  - [What is Prompt Management?](https://jfrog.com/learn/mlops/prompt-management/)
  - [Prompt Management 101 - Full Guide for AI Engineers](https://www.youtube.com/watch?v=Qddc_DNo9qY)

- **Prompt Versioning**
  - Prompt versioning means keeping a history of each prompt change, with the date, the reason and its evaluation results. When quality drops, you can compare versions and roll back.…
  - [What is prompt versioning? Best practices for iteration without breaking production](https://www.braintrust.dev/articles/what-is-prompt-versioning)
  - [What Is Prompt Versioning? A Complete Guide for Engineering Teams in 2026](https://www.truefoundry.com/blog/what-is-prompt-versioning)

## Background / unlinked side lane

These boxes are on the page but have no arrow into the main path. They may be prerequisites or side topics.

### Common Terminology

- **LLM**
  - A large language model (LLM) is a neural network trained on very large amounts of text to predict the next token. From this one skill it can write, summarize, translate, answer qu…
- **Tokens**
  - Tokens are the pieces of text a model reads and writes, usually word fragments a few characters long. A word can be one token or several, and in English a token averages roughly t…
- **Context Window**
  - The context window is the maximum number of tokens a model can process in one request. It includes the prompt, the conversation history, any retrieved material and the model's own…
- **Embeddings**
  - Embeddings are lists of numbers that represent the meaning of a piece of text, so texts with similar meaning end up close together. Systems use them for semantic search: embed the…

### Prompt Strucutre

- **Fine-Tuning vs Prompt Eng.**
  - Fine-tuning trains a model further on your own examples to change its behavior, while prompt engineering changes only the input. Prompting is faster, cheaper and easy to iterate o…
- **RAG & Dynamic Filters**
  - RAG retrieves relevant documents and adds them to the prompt. Dynamic filters narrow the search with metadata such as date, source, user or document type, so the results are relev…
- **Agent**
  - An agent is a system where an LLM decides its own next steps in a loop. It calls tools, reads the results and continues until the goal is reached. This differs from a fixed workfl…
- **Hallucination**
  - A hallucination is when a model produces false or unsupported information in a confident tone. It happens because models generate likely text and do not check facts. Grounding ans…

### Model Types

- **Reasoning Models**
  - Reasoning models spend extra tokens thinking through a problem before they give a final answer. This makes them stronger at math, logic, coding and multi-step planning, but slower…

### Step-by-Step Reasoning

- **Chain of Thought (CoT)**
  - Chain of thought prompting asks the model to write out its reasoning steps before giving the final answer, for example by adding "think step by step" or by showing worked examples…
- **Tree of Thoughts (ToT)**
  - Tree of thoughts lets a model explore several reasoning paths, evaluate them and go back when one fails, instead of following a single chain. It suits planning and puzzle problems…

### Improving Reliability

- **Self-Evaluation**
  - Self-evaluation asks a model to review its own output against criteria and then fix problems. A typical pattern is draft, critique, revise. It can catch obvious errors and improve…
- **Tool Calling**
  - Tool calling, also called function calling, lets a model request that your code run a function with specific arguments. You describe each tool with a name, a purpose and a JSON Sc…
- **MCP**
  - The Model Context Protocol (MCP) is an open standard for connecting AI applications to tools and data sources. A tool is exposed once as an MCP server and can then be used by any…
- **Writing Tool Descriptions**
- **Effort Levels**
  - Effort levels control how much a reasoning model thinks before it answers. Providers expose this as a level such as low, medium or high, or as a token budget for thinking, and the…
- **Spec-Driven Prompts**
  - Spec-driven prompts are structured inputs that rely on predefined schemas, such as JSON, XML, or YAML, to dictate the format and constraints of an AI's output. By providing a form…

### Retrieval

- **Prompt Chaining**
  - Prompt chaining splits a large task into a sequence of smaller prompts, where the output of one step becomes the input of the next. Each step is simpler, easier to test and easier…
- **Classification & Routing**
  - Classification and routing use a first model call to decide what a request is, then send it to the right prompt, model or tool. The prompt lists the options with clear description…
- **Grounding**
  - Grounding means tying the model's answer to supplied sources. The prompt tells the model to answer only from the provided text, to say when the answer is not there and to quote or…
- **Agentic Search**

### Memory

- **Just-in-Time Retrieval**

### Keeping Context Lean

- **Memory & State**
  - State is the information a system tracks within one session, such as the current task and recent steps. Memory is what it keeps across sessions, such as user preferences or past d…
- **CLAUDE.md & AGENTS.md**
  - CLAUDE . md and AGENTS . md are markdown files kept in a project that coding agents read at the start of each session. They hold standing instructions such as build and test comma…
- **Context Compaction**
  - Context compaction shortens the context when it grows too long. The usual method is to summarize older conversation turns or tool results and keep only the important facts, decisi…

### Context Across Agents

- **Context Rot**
  - Context rot is the drop in output quality as the context gets longer, even when it is within the window limit. Models can miss or misuse information buried in the middle of long i…
- **Context Isolation**
  - Context isolation gives each sub-task or sub-agent its own separate context. A sub-agent does a focused job, such as searching or reviewing, and returns only a short result to the…
- **Briefing Subagents**

### Attacks

- **Prompt Injection**
  - Prompt injection is an attack where text in the input makes the model ignore its original instructions. It can be typed directly by a user, or hidden in content the model reads, s…

### Defenses

- **Indirect Prompt Injection**
- **Jailbreaks**
  - A jailbreak is a prompt that gets a model to break its own safety rules and produce content it would normally refuse. Common methods include role-play scenarios, encoded text and…
- **Output Validation**
  - Output validation checks a model's response before it is shown to a user or passed to another system. Checks include validating JSON against a schema, filtering unsafe or off-topi…
- **Agent & Tool Security**
  - Agent and tool security limits what an agent can do if it is misled or makes a mistake. Practices include giving each tool the least permissions it needs, running code in a sandbo…
- **Context Security**
  - Context security protects the information that goes into the context window. It deals with untrusted retrieved content, poisoned documents, and secrets or personal data that shoul…

### Cost & Latency

- **Multi-Agent Context Sharing**
  - In multi-agent systems, context sharing decides what information passes between agents. Sharing too little leaves an agent without what it needs, while sharing too much brings bac…
- **Prompt Caching**
  - Prompt caching lets a provider reuse the processed form of a repeated prompt prefix between requests. It lowers cost and latency when the beginning of the prompt stays the same, s…
- **Context Budgeting**
  - Context budgeting is deciding how many tokens each part of the context gets. System prompt, tools, retrieved documents, history and the model's reply all compete for the same wind…

## Needs a human look

- only 77% of content items matched to graph nodes
- 19 archived items could not be placed

## Unplaced archived items

- Self-Consistency (`1EzqCoplXPiHjp9Z-vqn-`): no matching graph node
- Contextual Prompting (`5TNK1KcSzh9GTKiEJnM-y`): no matching graph node
- Output Format (`7Rzq-AoAPqC-TsAvRXzFk`): no matching graph node
- JSON Schema (`AJ9eomfgXsA1k-I55AnZ_`): no matching graph node
- Top-K & Top-P (`FF8ai1v5GDzxXLQhpwuPj`): no matching graph node
- Prompt Ensembling (`HOqWHqAkxLX8f2ImSmZE7`): no matching graph node
- Long-Context vs RAG (`Hwvyt7mXkmXPIG_kckqbw`): no matching graph node
- Calibrating LLMs (`P5nDyQbME53DOEfSkcY6I`): no matching graph node
- Role Prompting (`XHWKGaSRBYT4MsCHwV-iR`): no matching graph node
- Repetition Controls (`YIVNjkmTOY61VmL0md9Pj`): no matching graph node
- Automatic Prompt Engineering (`diHNCiuKHeMVgvJ4OMwVh`): no matching graph node
- RAG (`gxydtFKmnXNY9I5kpTwjP`): no matching graph node
- Temperature (`iMwg-I76-Tg5dhu8DGO6U`): no matching graph node
- Prompt Tuning (`kxBXSmd9AI3KLAg01QZ5J`): no matching graph node
- ReAct Prompting (`m5mPdgQ4wqMj3Tiea0hQD`): no matching graph node
- Improving Prompts (`tvo31r6f1pkRrsZpShkJO`): no matching graph node
- Stop Sequences (`v3CylRlojeltcwnE76j8Q`): no matching graph node
- Max Tokens (`vK9Gf8dGu2UvvJJhhuHG9`): no matching graph node
- Model Weights / Parameters (`yfsjW1eze8mWT0iHxv078`): no matching graph node
