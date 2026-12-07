# AI Agents

**Track:** `ai-agents`
**Type:** skill
**Source stats:** 102 content boxes, 4 content edges, 1 solid edges

**How to read this:** solid arrows first, then vertical layout. Side branches and checklists are shown alongside the sequence. `(layout)` means no direct arrow was found.

## 1. Basic Backend Development

Before you start learning how to build AI agents, we would recommend you to have a basic knowledge of Backend development. This includes, programming language knowledge, interacting with database and basics of APIs at minimum.

  - [Introduction to the server-side](https://developer.mozilla.org/en-US/docs/Learn/Server-side/First_steps/Introduction)
  - [What is a REST API? - Red Hat](https://www.redhat.com/en/topics/api/what-is-a-rest-api)
  - [What is a Database? - Oracle](https://www.oracle.com/database/what-is-database/)

*No subtopics.*

## 2. Git and Terminal Usage

Git and the terminal are key tools for AI agents and developers. Git lets you track changes in code, work with branches, and collaborate safely with others. It stores snapshots of your work so you can undo mistakes or merge ideas. The terminal (command line)…

  - [Git Basics](https://git-scm.com/doc)
  - [Introduction to the Terminal](https://ubuntu.com/tutorials/command-line-for-beginners#1-overview)
  - [Git and Terminal Basics Crash Course (YouTube)](https://www.youtube.com/watch?v=HVsySz-h9r4)

*No subtopics.*

## 3. Streamed vs Unstreamed Responses

An unstreamed response waits until the model finishes generating the entire output before returning anything to the caller. A streamed response sends tokens back as they are generated, so the caller can start displaying or processing output immediately. Strea…

  - [Streaming Responses in AI: How AI Outputs Are Generated in Real Time](https://dev.to/pranshu_kabra_fe98a73547a/streaming-responses-in-ai-how-ai-outputs-are-generated-in-real-time-18kb)
  - [AI for Web Devs: Faster Responses with HTTP Streaming](https://austingil.com/ai-for-web-devs-streaming/)
  - [Master the OpenAI API: Stream Responses](https://www.toolify.ai/gpts/master-the-openai-api-stream-responses-139447)

*No subtopics.*

## 4. REST API Knowledge

REST APIs serve as a standardized way for different software systems to communicate with each other over the internet using HTTP requests. They allow an application to send data or request specific actions from a web server by using common methods like GET, P…

  - [What is RESTful API? - RESTful API Explained - AWS](https://aws.amazon.com/what-is/restful-api/)
  - [What Is a REST API? Examples, Uses & Challenges](https://blog.postman.com/rest-api-examples/)

*No subtopics.*

## 5. Reasoning vs Standard Models

Standard models generate a response directly from a prompt, while reasoning models are trained or prompted to work through intermediate steps before producing a final answer. This extra reasoning process tends to improve performance on complex tasks like math…

  - [ReAct: Synergizing Reasoning and Acting in Language Models](https://react-lm.github.io/)
  - [ReAct Systems: Enhancing LLMs with Reasoning and Action](https://learnprompting.org/docs/agents/react)

*No subtopics.*

## 6. Fine-tuning vs Prompt Engineering

Fine-tuning and prompt engineering are two ways to get better outputs from a language model. Fine-tuning means training an existing model further with your own examples so it adapts to specific tasks. It needs extra data, computing power, and time but creates…

  - [OpenAI Fine Tuning](https://platform.openai.com/docs/guides/fine-tuning)
  - [Prompt Engineering Guide](https://www.promptingguide.ai/)
  - [Prompt Engineering vs Prompt Tuning: A Detailed Explanation](https://medium.com/@aabhi02/prompt-engineering-vs-prompt-tuning-a-detailed-explanation-19ea8ce62ac4)
  - [RAG vs Fine-Tuning vs Prompt Engineering: Optimizing AI Models](https://youtu.be/zYGDpG-pTho?si=pFeWqbjSN1RM4WiZ)

*No subtopics.*

## 7. Transformer Models and LLMs

Transformers are a neural network architecture that process sequences of tokens using a mechanism called attention, which lets the model weigh the relevance of different parts of the input to each other. Large language models (LLMs) are transformers trained o…

  - [Exploring Open Source AI Models: LLMs and Transformer Architectures](https://llmmodels.org/blog/exploring-open-source-ai-models-llms-and-transformer-architectures/)
  - [How Transformer LLMs Work](https://www.deeplearning.ai/short-courses/how-transformer-llms-work/)

- **Tokenization** `(layout)`
  - Tokenization is the process of breaking text into smaller units called tokens, which can be whole words, parts of words, or individual characters depending on the tokenizer. A lan…
  - [Explaining Tokens — the Language and Currency of AI](https://blogs.nvidia.com/blog/ai-tokens-explained/)

## 8. Embeddings and Vector Search

Embeddings turn words, pictures, or other data into lists of numbers called vectors. Each vector keeps the meaning of the original item. Things with similar meaning get vectors that sit close together in this number space. Vector search scans a large set of v…

  - [OpenAI Embeddings API Documentation](https://platform.openai.com/docs/guides/embeddings/what-are-embeddings)
  - [Understanding Embeddings and Vector Search (Pinecone Blog)](https://www.pinecone.io/learn/vector-embeddings/)

*No subtopics.*

## 9. Open Weight Models

Open weight models are language models whose trained parameters are published for anyone to download, run, and fine-tune, examples include Llama and Mistral. Because the weights are available, developers can self host these models, modify them, and avoid rely…

  - [Falcon LLM – Technology Innovation Institute (TII)](https://falconllm.tii.ae/)
  - [Hugging Face – Open LLM Leaderboard (Top Open Models)](https://huggingface.co/spaces/HuggingFaceH4/open_llm_leaderboard)
  - [EleutherAI – Open Research Collective (GPT-Neo, GPT-J, etc.)](https://www.eleuther.ai/)

*No subtopics.*

## 10. Understand the Basics of RAG

Retrieval Augmented Generation (RAG) is a technique where relevant documents or data are fetched from an external source and added to a model's prompt before it generates a response. This lets the model answer questions using information it was not originally…

  - [What Is RAG in AI and How to Use It?](https://www.v7labs.com/blog/what-is-rag)
  - [An Introduction to RAG and Simple & Complex RAG](https://medium.com/enterprise-rag/an-introduction-to-rag-and-simple-complex-rag-9c3aa9bd017b)
  - [Learn RAG From Scratch](https://www.youtube.com/watch?v=sVcwVQRHIc8)
  - [What is Retrieval-Augmented Generation (RAG)?](https://www.youtube.com/watch?v=T-D1OfcDW1M)

*No subtopics.*

## 11. Closed Weight Models

Closed weight models are language models accessed only through an API, with the underlying weights kept private by the provider, examples include GPT-4 and Claude. Developers send requests and receive outputs without ever handling the model itself. This appro…

  - [Open AI's GPT-4](https://openai.com/gpt-4)
  - [Claude](https://www.anthropic.com/claude)
  - [Gemini](https://deepmind.google/technologies/gemini/)
  - [Open-Source LLMs vs Closed LLMs](https://hatchworks.com/blog/gen-ai/open-source-vs-closed-llms-guide/)

*No subtopics.*

## 12. Pricing of Common Models

Different LLM providers charge different rates per million input and output tokens, and prices vary widely between model sizes and capability tiers. Comparing pricing across common models like GPT, Claude, and Gemini helps in picking a model that fits both th…

  - [OpenAI Pricing](https://openai.com/api/pricing/)
  - [Executive Guide To AI Agent Pricing](https://www.forbes.com/councils/forbesbusinesscouncil/2025/01/28/executive-guide-to-ai-agent-pricing-winning-strategies-and-models-to-drive-growth/)
  - [AI Pricing: How Much Does Artificial Intelligence Cost In 2025?](https://www.internetsearchinc.com/ai-pricing-how-much-does-artificial-intelligence-cost/)

*No subtopics.*

## 13. Agent Loop

An agent loop is the cycle that lets an AI agent keep working toward a goal. First, the agent gathers fresh data from its tools, sensors, or memory. Next, it updates its internal state and decides what to do, often by running a planning or reasoning step. The…

  - [What is an Agent Loop?](https://huggingface.co/learn/agents-course/en/unit1/agent-steps-and-structure)
  - [Let's Build your Own Agentic Loop](https://www.reddit.com/r/AI_Agents/comments/1js1xjz/lets_build_our_own_agentic_loop_running_in_our/)

- **Acting / Tool Invocation** `(layout)`
  - Acting, also called tool invocation, is the step where the AI chooses a tool and runs it to get real-world data or to change something. The agent looks at its current goal and the…
  - [What are Tools in AI Agents?](https://huggingface.co/learn/agents-course/en/unit1/tools)
  - [What is Tool Calling in Agents?](https://www.useparagon.com/blog/ai-building-blocks-what-is-tool-calling-a-guide-for-pms)
- **Observation & Reflection**
  - Observation and reflection form the thinking pause in an AI agent’s loop. First, the agent looks at the world around it, gathers fresh data, and sees what has changed. It then pau…
  - [Best Practices for Prompting and Self-checking](https://platform.openai.com/docs/guides/prompt-engineering)
  - [Self-Reflective AI: Building Agents That Learn by Observing Themselves](https://arxiv.org/abs/2302.14045)
  - [Data From 100+ AI Agents Shows They Fail by Silent Drift, Not Errors](https://towardsdatascience.com/data-from-100-ai-agents-shows-they-fail-by-silent-drift-not-errors/)

## 14. Harness Engineering

Harness engineering is the practice of designing everything that surrounds a model in an AI agent system, so the model can do reliable work over long and complex tasks. The harness includes the agent loop, tool definitions, context and memory management, perm…

  - [What Is Harness Engineering? A Hands-On Introduction](https://towardsdatascience.com/what-is-harness-engineering-a-hands-on-introduction/)
  - [The 3 Levels of Harness Engineering (Beginner to Pro)](https://www.youtube.com/watch?v=z1EaBe9oIME)
  - [What is Harness Engineering?](https://www.youtube.com/watch?v=q9Vaoz0hd0U)

- **What are AI Agents?** `(layout)`
  - An AI agent is a computer program or robot that can sense its surroundings, think about what it senses, and then act to reach a goal. It gathers data through cameras, microphones,…
  - [What are AI Agents? - Agents in Artificial Intelligence Explained](https://aws.amazon.com/what-is/ai-agents/)
  - [AI Agents Explained in Simple Terms for Beginners](https://www.geeky-gadgets.com/ai-agents-explained-for-beginners/)
  - [What are AI Agents?](https://www.youtube.com/watch?v=F8NKVhkZZWI)
- **What are Tools?** `(layout)`
  - Tools are extra skills or resources that an AI agent can call on to finish a job. A tool can be anything from a web search API to a calculator, a database, or a language-translati…
  - [Compare 50+ AI Agent Tools in 2025 - AIMultiple](https://research.aimultiple.com/ai-agent-tools/)
  - [AI Agents Explained in Simple Terms for Beginners](https://www.geeky-gadgets.com/ai-agents-explained-for-beginners/)

## 15. What is Prompt Engineering

Prompt engineering is the skill of writing clear questions or instructions so that an AI system gives the answer you want. It means choosing the right words, adding enough detail, and giving examples when needed. A good prompt tells the AI what role to play,…

  - [Visit Dedicated Prompt Engineering Roadmap](https://roadmap.sh/prompt-engineering)
  - [What is Prompt Engineering? - AI Prompt Engineering Explained - AWS](https://aws.amazon.com/what-is/prompt-engineering/)

- **Be specific in what you want** `(layout)`
  - When you ask an AI to do something, clear and exact words help it give the answer you want. State the goal, the format, and any limits up front. Say who the answer is for, how lon…
  - [Prompt Engineering Guide](https://www.promptingguide.ai/)
  - [AI Prompting Examples, Templates, and Tips For Educators](https://honorlock.com/blog/education-ai-prompt-writing/)
  - [How to Ask AI for Anything: The Art of Prompting](https://sixtyandme.com/using-ai-prompts/)

## 16. Tree-of-Thought

Tree-of-Thought is a way to organize an AI agent’s reasoning as a branching tree. At the root, the agent states the main problem. Each branch is a small idea, step, or guess that could lead to a solution. The agent expands the most promising branches, checks…

  - [Tree of Thoughts (ToT) | Prompt Engineering Guide](https://www.promptingguide.ai/techniques/tot)
  - [What is tree-of-thoughts? - IBM](https://www.ibm.com/think/topics/tree-of-thoughts)
  - [The Revolutionary Approach of Tree-of-Thought Prompting in AI](https://medium.com/@WeavePlatform/the-revolutionary-approach-of-tree-of-thought-prompting-in-ai-eb7c0872247b)

*No subtopics.*

## 17. Chain of Thought (CoT)

Chain of Thought (CoT) is a way for an AI agent to think out loud. Before giving its final answer, the agent writes short notes that show each step it takes. These notes can list facts, name sub-tasks, or do small bits of math. By seeing the steps, the agent…

  - [Chain-of-Thought Prompting Elicits Reasoning in Large Language Models](https://arxiv.org/abs/2201.11903)
  - [Evoking Chain of Thought Reasoning in LLMs - Prompting Guide](https://www.promptingguide.ai/techniques/cot)

*No subtopics.*

## 18. Tool Definition

A tool definition describes a function an agent can call, including its name, purpose, and the parameters it accepts, usually specified in a structured format like JSON schema. The language model reads this definition to decide when the tool is relevant and h…

  - [What are Tools?](https://huggingface.co/learn/agents-course/en/unit1/tools)
  - [Understanding the Agent Function in AI: Key Roles and Responsibilities](https://genezio.com/blog/ai-agents-101-understanding-their-role-and-functionality/)

*No subtopics.*

## 19. Model Context Protocol (MCP)

Model Context Protocol (MCP) is an open standard that defines how AI applications connect to external tools, data sources, and services in a consistent way. Instead of building a custom integration for every tool an agent needs, MCP provides a common interfac…

  - [MCP: Build Rich-Context AI Apps with Anthropic](https://www.deeplearning.ai/short-courses/mcp-build-rich-context-ai-apps-with-anthropic/)
  - [Model Context Protocol](https://modelcontextprotocol.io/introduction)
  - [Model Context Protocol](https://github.com/modelcontextprotocol/modelcontextprotocol)
  - [The Ultimate Guide to MCP](https://guangzhengli.com/blog/en/model-context-protocol)

*No subtopics.*

## 20. Creating MCP Servers

An MCP server stores and shares conversation data for AI agents using the Model Context Protocol (MCP), a standard for agent memory management. Start by picking a language and web framework, then create REST endpoints like `/messages`, `/state`, and `/health`…

  - [Model Context Protocol (MCP) Specification](https://www.anthropic.com/news/model-context-protocol)
  - [How to Build and Host Your Own MCP Servers in Easy Steps?](https://collabnix.com/how-to-build-and-host-your-own-mcp-servers-in-easy-steps/)

- **Specify Length & Format** `(layout)`
  - When you give a task to an AI, make clear how long the answer should be and what shape it must take. Say “Write 120 words” or “Give the steps as a numbered list.” If you need a ta…
  - [Mastering Prompt Engineering: Format, Length, and Audience](https://techlasi.com/savvy/mastering-prompt-engineering-format-length-and-audience-examples-for-2024/)
  - [Ultimate Guide to Prompt Engineering](https://promptdrive.ai/prompt-engineering/)
- **Local Desktop** `(layout)`
  - A Local Desktop deployment means running the MCP server directly on your own computer instead of a remote cloud or server. You install the MCP software, needed runtimes, and model…
  - [Build a Simple Local MCP Server](https://blog.stackademic.com/build-simple-local-mcp-server-5434d19572a4)
  - [How to Build and Host Your Own MCP Servers in Easy Steps](https://collabnix.com/how-to-build-and-host-your-own-mcp-servers-in-easy-steps/)
  - [Expose localhost to Internet](https://ngrok.com/docs)
  - +1 more

## 21. What is Agent Memory?

Agent memory is the part of an AI agent that keeps track of what has already happened. It stores past user messages, facts the agent has learned, and its own previous steps. This helps the agent remember goals, user likes and dislikes, and important details a…

  - [Agentic Memory for LLM Agents](https://arxiv.org/abs/2502.12110)
  - [Memory Management in AI Agents](https://python.langchain.com/docs/how_to/chatbots_memory/)
  - [Storing and Retrieving Knowledge for Agents](https://www.pinecone.io/learn/langchain-retrieval-augmentation/)
  - [Building Brain-Like Memory for AI Agents](https://www.youtube.com/watch?v=VKPngyO0iKg)

- **Email / Slack / SMS** `(layout)`
  - Email, Slack, and SMS are message channels an AI agent can use to act on tasks and share updates. The agent writes and sends emails to give detailed reports or collect files. It p…
  - [Twilio Messaging API](https://www.twilio.com/docs/usage/api)
  - [Slack AI Agents](https://slack.com/ai-agents)
- **File System Access** `(layout)`
  - File system access lets an AI agent read, create, change, or delete files and folders on a computer or server. With this power, the agent can open a text file to pull data, write…
  - [File System Access API](https://developer.mozilla.org/en-US/docs/Web/API/File_System_Access_API)
  - [Understanding File Permissions and Security](https://linuxize.com/post/understanding-linux-file-permissions/)
  - [How File Systems Work?](https://www.youtube.com/watch?v=KN8YgJnShPM)

## 22. Short-Term Memory

Short-term memory refers to the immediate, transient information that an AI agent holds during a specific task or conversation. It is typically implemented by including recent interaction history, active goals, and relevant context directly within the model's…

  - [Memory Management in AI Agents](https://python.langchain.com/docs/how_to/chatbots_memory/)
  - [Build Smarter AI Agents: Manage Short-term and Long-term Memory](https://redis.io/blog/build-smarter-ai-agents-manage-short-term-and-long-term-memory-with-redis/)
  - [Storing and Retrieving Knowledge for Agents](https://www.pinecone.io/learn/langchain-retrieval-augmentation/)
  - [Building Brain-Like Memory for AI Agents](https://www.youtube.com/watch?v=VKPngyO0iKg)

*No subtopics.*

## 23. Episodic vs Semantic Memory

Agent memory often has two parts. Episodic memory is relevant to the context of the current conversation and may be lost after the conversation ends. Semantic memory is relevant to the broader knowledge of the agent and is persistent.

  - [What Is AI Agent Memory? - IBM](https://www.ibm.com/think/topics/ai-agent-memory)
  - [Episodic Memory vs. Semantic Memory: The Key Differences](https://www.magneticmemorymethod.com/episodic-vs-semantic-memory/)
  - [Memory Systems in LangChain](https://python.langchain.com/docs/how_to/chatbots_memory/)

*No subtopics.*

## 24. Long Term Memory

Long term memory in an AI agent stores important information for future use, like a digital notebook. It saves facts, past events, user preferences, and learned skills so the agent can make smarter and more consistent decisions over time. Unlike short-term me…

  - [Memory Management in AI Agents](https://python.langchain.com/docs/how_to/chatbots_memory/)
  - [Storing and Retrieving Knowledge for Agents](https://www.pinecone.io/learn/langchain-retrieval-augmentation/)
  - [Short-Term vs Long-Term Memory in AI Agents](https://adasci.org/short-term-vs-long-term-memory-in-ai-agents/)
  - [Building Brain-Like Memory for AI Agents](https://www.youtube.com/watch?v=VKPngyO0iKg)

*No subtopics.*

## 25. RAG Agent

A RAG agent combines retrieval augmented generation with the ability to take actions, retrieving relevant documents as part of its reasoning process rather than just as a one time context lookup before generating text. This lets it decide when retrieval is ne…

  - [What is RAG? - Retrieval-Augmented Generation AI Explained](https://aws.amazon.com/what-is/retrieval-augmented-generation/)
  - [What Is Retrieval-Augmented Generation, aka RAG?](https://blogs.nvidia.com/blog/what-is-retrieval-augmented-generation/)

*No subtopics.*

## 26. ReAct (Reason + Act)

ReAct is an agent architecture that interleaves reasoning steps with actions, having the model think through what to do, take an action, observe the result, and reason again before the next action. This tight loop between thought and action lets the agent adj…

  - [ReAct: Synergizing Reasoning and Acting in Language Models](https://react-lm.github.io/)
  - [ReAct Systems: Enhancing LLMs with Reasoning and Action](https://learnprompting.org/docs/agents/react)

*No subtopics.*

## 27. Planner Executor

A planner executor architecture splits an agent into two roles: a planner that breaks a goal down into a sequence of steps, and an executor that carries out each step and reports back the result. This separation lets the planner focus on high level strategy w…

  - [Plan-and-Execute Agents](https://blog.langchain.dev/planning-agents/)
  - [Plan and Execute: AI Agents Architecture](https://medium.com/@shubham.ksingh.cer14/plan-and-execute-ai-agents-architecture-f6c60b5b9598)

*No subtopics.*

## 28. DAG Agents

A DAG (Directed Acyclic Graph) agent is made of small parts called nodes that form a one-way graph with no loops. Each node does a task and passes its result to the next. Because there are no cycles, data always moves forward, making workflows easy to follow…

  - [Airflow: Directed Acyclic Graphs Documentation](https://airflow.apache.org/docs/apache-airflow/stable/concepts/dags.html)
  - [DAGs Explained Simply](https://www.youtube.com/watch?v=1Yh5S-S6wsI)

- **Multi-Agents** `(layout)`
  - Multi-agent systems involve multiple autonomous agents that interact with each other to achieve individual or collective goals. These agents can collaborate, compete, or coordinat…
  - [Guide to multi-agent systems (MAS)](https://cloud.google.com/discover/what-is-a-multi-agent-system)
  - [What is multi-agent collaboration?](https://www.ibm.com/think/topics/multi-agent-collaboration)
  - [Multi Agent Systems Explained: How AI Agents & LLMs Work Together](https://www.youtube.com/watch?v=sWH0T4Zez6I)
- **Self-Critique Agents** `(layout)`
  - Self-critique agents are a type of AI agent designed to evaluate and improve their own performance. They work by generating outputs, then analyzing those outputs to identify weakn…
  - [Reflection Agents](https://blog.langchain.com/reflection-agents/)
  - [How Do Agents Learn from Their Own Mistakes? The Role of Reflection in AI](https://huggingface.co/blog/Kseniase/reflection)

## 29. Manual (from scratch)

Building an AI agent from scratch means writing every part of the system yourself, without ready-made libraries. You define how the agent senses inputs, stores memory, makes decisions, and learns over time. First, you pick a clear goal, like solving puzzles o…

  - [A Step-by-Step Guide to Building an AI Agent From Scratch](https://www.neurond.com/blog/how-to-build-an-ai-agent)
  - [How to Build AI Agents](https://wotnot.io/blog/build-ai-agents)
  - [Build Your Own AI Agent from Scratch in 30 Minutes](https://medium.com/@gurpartap.sandhu3/build-you-own-ai-agent-from-scratch-in-30-mins-using-simple-python-1458f8099da0)
  - [Building an AI Agent From Scratch](https://www.youtube.com/watch?v=bTMPwUgLZf0)

*No subtopics.*

## 30. LLM Native "Function Calling"

LLM native function calling is a capability built directly into a model's API that lets it output a structured call to a predefined function, including the function name and arguments, instead of freeform text. The application executes the actual function and…

  - [A Comprehensive Guide to Function Calling in LLMs](https://thenewstack.io/a-comprehensive-guide-to-function-calling-in-llms/)
  - [Function Calling with LLMs | Prompt Engineering Guide](https://www.promptingguide.ai/applications/function_calling)
  - [Function Calling with Open-Source LLMs](https://medium.com/@rushing_andrei/function-calling-with-open-source-llms-594aa5b3a304)

- **OpenAI Functions Calling**
  - OpenAI's function calling lets a model choose from a set of functions defined in the API request and return a structured call with the function name and arguments as JSON. The cal…
  - [OpenAI Documentation – Function Calling](https://platform.openai.com/docs/guides/function-calling)
  - [OpenAI Cookbook – Using Functions with GPT Models](https://github.com/openai/openai-cookbook/blob/main/examples/How_to_call_functions_with_chat_models.ipynb)
  - [OpenAI API Reference – Functions Section](https://platform.openai.com/docs/api-reference/chat/create#functions)
- **OpenAI Assistant API** `(layout)`
  - The OpenAI Assistants API is a higher level interface for building agents that manages conversation threads, tool calls, and file based context on OpenAI's servers, rather than re…
  - [OpenAI Documentation – Assistants API Overview](https://platform.openai.com/docs/assistants/overview)
  - [OpenAI Blog – Introducing the Assistants API](https://openai.com/blog/assistants-api)
  - [OpenAI Cookbook – Assistants API Example](https://github.com/openai/openai-cookbook/blob/main/examples/Assistants_API_overview_python.ipynb)
  - +1 more
- **Gemini Function Calling** `(layout)`
  - Gemini function calling is Google's implementation of native tool calling, letting a Gemini model select from provided function definitions and return a structured call with argum…
  - [Function Calling with the Gemini API](https://ai.google.dev/gemini-api/docs/function-calling)
  - [Understanding Function Calling in Gemini](https://medium.com/google-cloud/understanding-function-calling-in-gemini-3097937f1905)
- **Anthropic Tool Use** `(layout)`
  - Anthropic tool use is Claude's implementation of native function calling, where the model can choose to call a defined tool with structured arguments as part of its response. The…
  - [Anthropic Tool Use](https://docs.anthropic.com/en/docs/build-with-claude/tool-use/overview)

## 31. Prompt Injection / Jailbreaks

Prompt injection, also called a jailbreak, is a trick that makes an AI system break its own rules. An attacker hides special words or symbols inside normal-looking text. When the AI reads this text, it follows the hidden instructions instead of its safety rul…

  - [Prompt Injection vs. Jailbreaking: What's the Difference?](https://learnprompting.org/blog/injection_jailbreaking)
  - [Prompt Injection vs Prompt Jailbreak](https://codoid.com/ai/prompt-injection-vs-prompt-jailbreak-a-detailed-comparison/)
  - [How Prompt Attacks Exploit GenAI and How to Fight Back](https://unit42.paloaltonetworks.com/new-frontier-of-genai-threats-a-comprehensive-guide-to-prompt-attacks/)

*No subtopics.*

## 32. Tool sandboxing / Permissioning

Tool sandboxing keeps the AI agent inside a safe zone where it can only run approved actions and cannot touch the wider system. Permissioning sets clear rules that say which files, networks, or commands the agent may use. Together they stop errors, leaks, or…

  - [How to Set Up AI Sandboxes to Maximize Adoption](https://medium.com/@emilholmegaard/how-to-set-up-ai-sandboxes-to-maximize-adoption-without-compromising-ethics-and-values-637c70626130)
  - [Sandboxes for AI - The Datasphere Initiative](https://www.thedatasphere.org/datasphere-publish/sandboxes-for-ai/)
  - [Building an Agent Sandbox from Scratch in Python](https://muhammadraza.me/2026/building-agent-sandbox-python/)

*No subtopics.*

## 33. Data Privacy + PII Redaction

AI agents often process text, images, and logs that include personal data like names, phone numbers, or addresses. Leaks can cause fraud, stalking, or other harm, so laws like GDPR and CCPA require strict protections. A key method is PII redaction: scanning i…

  - [GDPR Compliance Overview](https://gdpr.eu/)
  - [Protect Sensitive Data with PII Redaction Software](https://redactor.ai/blog/pii-redaction-software-guide)
  - [A Complete Guide on PII Redaction](https://enthu.ai/blog/what-is-pii-redaction/)

*No subtopics.*

## 34. Bias & Toxicity Guardrails

Bias and toxicity guardrails are checks put in place to detect and block outputs that are discriminatory, offensive, or otherwise harmful before they reach a user. These can be implemented through classifier models, keyword filters, or the underlying model's…

  - [Define the Agent Guardrails](https://trailhead.salesforce.com/content/learn/modules/agentforce-agent-planning/define-the-agent-guardrails)
  - [How to Build Safe AI Agents: Best Practices for Guardrails](https://medium.com/@sahin.samia/how-to-build-safe-ai-agents-best-practices-for-guardrails-and-oversight-a0085b50c022)

*No subtopics.*

## 35. Safety + Red Team Testing

Safety + Red Team Testing is the practice of checking an AI agent for harmful or risky behavior before and after release. Safety work sets rules, guardrails, and alarms so the agent follows laws, keeps data private, and treats people fairly. Red team testing…

  - [Visit Dedicated AI Red Teaming Roadmap](https://roadmap.sh/ai-red-teaming)
  - [Enhancing AI safety: Insights and lessons from red teaming](https://www.microsoft.com/en-us/microsoft-cloud/blog/2025/01/14/enhancing-ai-safety-insights-and-lessons-from-red-teaming/)
  - [AI Safety Testing in the Absence of Regulations](https://aisecuritycentral.com/ai-safety-testing/)
  - [A Guide to AI Red Teaming - HiddenLayer](https://hiddenlayer.com/innovation-hub/a-guide-to-ai-red-teaming/)

*No subtopics.*

## Background / unlinked side lane

These boxes are on the page but have no arrow into the main path. They may be prerequisites or side topics.

### Generation Controls

- **Context Windows**
  - The context window is the maximum number of tokens a model can process in a single request, including both the input and the generated output. Anything beyond this limit gets trun…
- **Token Based Pricing**
  - Token-based pricing is how many language-model services charge for use. A token is a small chunk of text, roughly four characters or part of a word. The service counts every token…
- **Temperature**
  - Temperature is a setting that changes how random or predictable an AI model’s text output is. The value usually goes from 0 to 1, sometimes higher. A low temperature, close to 0,…
- **Top-p**
  - Top-p, also called nucleus sampling, is a setting that guides how an LLM picks its next word. The model lists many possible words and sorts them by probability. It then finds the…
- **Frequency Penalty**
  - Frequency penalty reduces the likelihood of the model repeating tokens it has already used, with the penalty growing the more often a token appears. This discourages repetitive ph…
- **Presence Penalty**
  - Presence penalty is a setting you can adjust when you ask a large language model to write. It pushes the model to choose words it has not used yet. Each time a word has already ap…

### 1

- **Perception / User Input**
  - Perception, also called user input, is the first step in an agent loop. The agent listens and gathers data from the outside world. This data can be text typed by a user, spoken wo…

### 2

- **Reason and Plan**
  - Reason and Plan is the moment when an AI agent thinks before it acts. The agent starts with a goal and the facts it already knows. It looks at these facts and asks, “What do I nee…

### Example Usecases

- **Stopping Criteria**
  - Stopping criteria tell the language model when to stop writing more text. Without them, the model could keep adding words forever, waste time, or spill past the point we care abou…
- **Max Length**
  - Max Length sets the maximum number of tokens a language model can generate in one reply. Tokens are pieces of text—roughly 100 tokens equals a short paragraph. A small limit saves…
- **Personal assistant**
  - A personal assistant AI agent is a smart program that helps one person manage daily tasks. It can check a calendar, set reminders, and send alerts so you never miss a meeting. It…
- **Code generation**
  - Code-generation agents take a plain language request, understand the goal, and then write or edit source code to meet it. They can build small apps, add features, fix bugs, refact…
- **Data Analysis**
  - AI agents can automate data analysis by pulling information from files, databases, or live streams. They clean the data by spotting missing values, outliers, and making smart corr…

### Examples of Tools

- **Web Scraping / Crawling**
  - Web scraping and crawling let an AI agent collect data from many web pages without human help. The agent sends a request to a page, reads the HTML, and pulls out parts you ask for…
- **NPC / Game AI**
  - Game studios use AI agents to control non-player characters (NPCs). The agent observes the game state and decides actions like moving, speaking, or fighting. It can shift tactics…
- **Web Search**
  - Web search lets an AI agent pull fresh facts, news, and examples from the internet while it is working. The agent turns a user request into search words, sends them to a search en…
- **Code Execution / REPL**
  - A code execution or REPL tool lets an agent run code and see the actual result, rather than only generating code as text. This is useful for tasks like calculations, data processi…
- **Database Queries**
  - Database queries let an AI agent fetch, add, change, or remove data stored in a database. The agent sends a request written in a query language, most often SQL. The database engin…
- **API Requests**
  - API requests let an AI agent ask another service for data or for an action. The agent builds a short message that follows the service’s rules, sends it over the internet, and wait…

### Writing Good Prompts

- **Provide additional context**
  - Provide additional context means giving the AI enough background facts, constraints, and goals so it can reply in the way you need. Start by naming the topic and the purpose of th…
- **Use relevant technical terms**
  - Using relevant technical terms means including precise vocabulary from the domain of the task instead of describing things in vague, general language. A model trained on technical…
- **Use Examples in your Prompt**
  - A clear way to guide an AI is to place one or two short samples inside your prompt. Show a small input and the exact output you expect. The AI studies these pairs and copies their…
- **Iterate and Test your Prompts**
  - After you write a first prompt, treat it as a draft, not the final version. Run it with the AI, check the output, and note what is missing, wrong, or confusing. Change one thing a…

### Core Components

- **MCP Hosts**
  - MCP Hosts are computers or services that run the Model Context Protocol. They handle incoming calls, load the MCP manifest, check requests, and pass data between users, tools, and…
- **MCP Client**
  - The MCP Client is the part of an AI agent that talks to the language model API. It collects messages, files, and tool signals, packs them using the Model Context Protocol, and sen…
- **MCP Servers**
  - An MCP server exposes a set of tools, data, or capabilities to any compatible client using the Model Context Protocol. It might, for example, provide access to a file system, a da…

### Maintaining Memory

- **Remote / Cloud**
  - Remote or cloud deployment places the MCP server on a cloud provider instead of a local machine. You package the server as a container or virtual machine, choose a service like AW…
- **RAG and Vector Databases**
  - Using RAG with a vector database means storing pieces of information as embeddings and retrieving the most relevant ones by similarity search when the agent needs context. This co…
- **User Profile Storage**
  - User profile storage is the part of an AI agent’s memory that holds stable facts about each user, such as name, age group, language, past choices, and long-term goals. The agent s…
- **Summarization / Compression**
  - Summarization or compression reduces the size of stored or in context information by condensing it into a shorter form that keeps the key details. This is used when conversation h…
- **Forgetting / Aging Strategies**
  - Forgetting or aging strategies decide what stored information an agent should discard or deprioritize over time, since keeping everything indefinitely is neither practical nor use…

### Evaluation and Testing

- **Metrics to Track**
  - To judge how well an AI agent works, you need clear numbers. Track accuracy, precision, recall, and F1 score to measure correctness. For ranking tasks, use metrics like mean avera…
- **Unit Testing for Individual Tools**
  - Unit testing checks that each tool an AI agent uses works as expected when it stands alone. You write small tests that feed the tool clear input and then compare its output to a k…
- **Integration Testing for Flows**
  - Integration testing for flows checks that an agent behaves correctly across a full multi step task, not just that individual tools work on their own. It verifies that the agent ch…

### Frameworks

- **Human in the Loop Evaluation**
  - Human-in-the-loop evaluation checks an AI agent by letting real people judge its output and behavior. Instead of trusting only automated scores, testers invite users, domain exper…
- **DeepEval**
  - DeepEval is an open-source tool that helps you test and score the answers your AI agent gives. You write small test cases that show an input and the reply you hope to get, or a ru…

### Debugging and Monitoring

- **LangSmith**
  - LangSmith is a platform for debugging, testing, and monitoring LLM applications, including agents, by tracing each step of a run and logging inputs, outputs, and intermediate reas…
- **Ragas**
  - Ragas is an evaluation framework focused specifically on retrieval augmented generation pipelines, measuring things like the relevance of retrieved documents and the faithfulness…
- **Structured Logging & Tracing**
  - Structured logging and tracing record an agent's execution in a consistent, machine readable format, capturing details like which tool was called, what arguments were used, and ho…

### Building Using Frameworks

- **LangChain**
  - LangChain is a framework designed to simplify the creation of applications using large language models (LLMs). It provides tools and abstractions to connect LLMs to various data s…
- **LangGraph**
  - LangGraph is a Python library designed to help developers create robust and stateful conversational AI applications, often referred to as AI Agents. It allows you to structure com…
- **Haystack**
  - Haystack is an open source framework for building search and question answering pipelines, including retrieval augmented generation and agent based applications. It provides modul…
- **LlamaIndex**
  - LlamaIndex is a framework focused on connecting language models to external data, providing tools for ingesting, indexing, and querying documents for retrieval augmented generatio…
- **CrewAI**
  - CrewAI is an open-source Python framework for creating teams of AI agents, called a crew. Each agent is assigned a name, role, and set of tools, and the system manages planning, c…
- **AutoGen**
  - AutoGen is a framework from Microsoft for building applications with multiple agents that communicate with each other to solve tasks. It defines agents with specific roles and let…
- **Smol Depot**
  - Smol Depot is an open-source kit that lets you bundle all the parts of a small AI agent in one place. You keep prompts, settings, and code files together in a single folder, then…
- **Agno**
  - Agno is a Python framework designed to streamline the process of building AI agents. It offers tools and abstractions that simplify tasks such as agent planning, tool use, and mem…

### Observability Tools

- **LangSmith**
  - LangSmith is a web tool that helps you see and fix what your AI agents are doing. It records each call that the agent makes to a language model, the input it used, and the answer…
- **Helicone**
  - Helicone is an open-source tool that helps you watch and understand how your AI agents talk to large language models. You send your model calls through Helicone’s proxy, and it re…
- **LangFuse**
  - Langfuse is an open source observability and analytics platform for LLM applications, providing tracing, evaluation, and prompt management features. It captures detailed traces of…
- **openllmetry**
  - OpenLLMetry is an open source observability standard that extends OpenTelemetry, a widely used tracing framework, to cover LLM specific data like prompts, completions, and token u…
