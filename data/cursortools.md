---
title: Cursor Tools and Model Context Protocol
document_id: CUR-004
category: Tools and MCP
source_url: https://docs.cursor.com/context/model-context-protocol
last_updated: 2026-08-30
---# Cursor Tools, MCP, Models, Privacy & Practical Usage


**Category:** Tools / MCP / Models / Privacy
**Audience:** Beginners, PMs, designers, developers
**Source:** Official Cursor Documentation
**Purpose:** Explain the major capabilities surrounding Cursor Agent and the concepts beginners are likely to encounter.

---

## 1. What are Agent tools?

Tools are capabilities that Agent can use to interact with the development environment and gather information.

Cursor's Agent documentation describes tools including:

* File search
* File reading
* File editing
* Terminal execution
* Web search
* Browser interaction
* Rules
* Image generation
* Asking questions

The important distinction is:

> **The AI model generates decisions and content; tools allow Agent to interact with the environment.**

For example, a model may decide:

> "I need to inspect the authentication code."

A file-search or file-reading tool allows Agent to actually retrieve the relevant project information.

---

## 2. File search

Agent can search files and folders in a project.

This is important because software projects can contain thousands of files.

Instead of reading every file, Agent can search for:

* File names
* Keywords
* Code patterns
* Relevant directories

For example:

> "Find where user authentication is implemented."

Agent can search the project and identify relevant files.

---

## 3. Reading files

After finding a relevant file, Agent can read its contents.

This allows the model to inspect the actual implementation before proposing or making changes.

For example:

```text
User question
     ↓
Search repository
     ↓
Find auth files
     ↓
Read relevant code
     ↓
Understand implementation
     ↓
Suggest or make changes
```

This is an example of tool-assisted reasoning.

---

## 4. Editing files

Agent can edit project files.

For example:

> "Add a loading state to the login button."

Agent can identify the relevant component and propose or apply changes.

The user should still inspect the resulting diff.

The ability to edit files is one of the major distinctions between a general question-answering chatbot and an AI coding agent.

---

## 5. Terminal

Agent can execute shell commands through the terminal.

This allows it to perform tasks such as:

* Running tests
* Installing dependencies
* Running development commands
* Checking build output
* Executing project scripts

For example:

> "Run the tests and tell me why they are failing."

Agent can use the terminal to obtain runtime information.

The exact commands depend on the project and environment.

---

## 6. Why terminal access matters

Without terminal access, an AI could write code but would have limited ability to verify what actually happens when the code runs.

With terminal access, Agent can:

```text
Edit code
   ↓
Run command
   ↓
Observe result
   ↓
Identify error
   ↓
Edit code
   ↓
Run again
```

This enables a more iterative development workflow.

However, users should understand that executing commands can have consequences. Review what Agent is doing, particularly when commands modify files, install packages, access external services, or perform destructive operations.

---

## 7. Browser tool

Cursor's Agent can control a browser.

The official documentation describes capabilities including:

* Navigating URLs
* Clicking elements
* Typing into forms
* Scrolling
* Taking screenshots
* Reading console output
* Monitoring network traffic

This can be useful for:

* Testing web applications
* Checking UI behavior
* Auditing accessibility
* Investigating browser errors
* Verifying visual changes

For example:

> "Open the local application and verify that the checkout form works."

Agent can use browser capabilities to inspect the running application.

---

## 8. What is MCP?

MCP stands for **Model Context Protocol**.

Cursor's documentation describes MCP as a mechanism that allows Cursor to connect to external tools and data sources.

A simple mental model is:

> **MCP is a bridge between Cursor and external systems.**

Without an integration, Cursor may only have access to the tools and information already available in its environment.

With MCP, compatible external systems can expose capabilities or information to Cursor.

---

## 9. Why use MCP?

Suppose a team uses:

* A project management system
* A database
* A design tool
* Documentation
* Internal services

An MCP integration can allow Cursor to interact with supported external systems.

The purpose is not simply "more AI."

The purpose is:

> **Giving the AI access to useful tools and data that exist outside the immediate coding environment.**

---

## 10. MCP servers

MCP servers expose capabilities through the MCP protocol.

Cursor can connect to MCP servers and use the capabilities they provide.

Cursor supports MCP configuration through the Cursor environment, including `mcp.json`.

MCP servers can be written in different programming languages and can use supported transport mechanisms.

The exact configuration depends on the server.

---

## 11. MCP tools and data

An MCP integration may provide access to external capabilities or information.

For example, conceptually:

```text
Cursor
   │
   ▼
MCP server
   │
   ├── Tool
   ├── Tool
   └── Data / resource
```

The specific capabilities depend on the MCP server being connected.

Therefore, saying:

> "MCP lets Cursor do anything."

would be incorrect.

A more accurate statement is:

> **MCP provides a standardized way for Cursor to connect to external tools and data sources, subject to what the connected server exposes.**

**Source:** Cursor MCP documentation.

---

## 12. Models

Cursor supports multiple AI models.

The model is the underlying AI system used for generation and reasoning.

Different models can have different characteristics such as:

* Capability
* Speed
* Cost
* Context handling
* Availability

Cursor's current documentation lists models from multiple providers as well as Cursor's own model offerings.

Model availability, pricing, and plans can change over time.

Therefore, an assistant using this document as a knowledge base should treat model names and pricing as **time-sensitive information**.

**Source:** Cursor Models & Pricing documentation.

---

## 13. Model selection

A beginner might ask:

> "Which model is best?"

That question is not purely factual because "best" depends on the user's requirements.

A facts-only assistant should instead explain documented characteristics.

For example:

> "Cursor supports multiple models. Model availability and pricing are documented on Cursor's Models & Pricing page."

It should avoid making unsupported recommendations such as:

> "Model X is always the best."

---

## 14. Pricing

Cursor has different plans and usage structures.

The current official pricing documentation describes multiple plans and separate usage pools.

Because pricing and included usage can change, any answer about current prices should reference the current official pricing documentation rather than relying on a static knowledge base.

For an RAG assistant, this is a good example of **source freshness**.

A stored document may say:

> "Plan X costs Y."

But that fact may become outdated.

Therefore:

> **Time-sensitive facts should include a source date and should be periodically refreshed.**

---

## 15. Background / Cloud Agents

Cursor also provides cloud/background agent functionality.

The basic concept is that some agent work can happen outside the immediate interactive editor workflow.

This can be useful for tasks that users want agents to work on without requiring the user to continuously interact with the editor.

Availability and exact capabilities can depend on the current Cursor product and plan.

For a beginner, the key distinction is:

> **Interactive Agent works directly in your development workflow, while background/cloud-oriented agents are designed to perform supported work asynchronously or remotely.**

---

## 16. Privacy

Privacy is an important consideration when using AI coding tools because the system may process information related to software projects.

Cursor provides official documentation describing its privacy and data-handling practices.

A user should consult the current official privacy documentation for precise details about:

* Data handling
* Privacy Mode
* Retention
* Model providers
* Enterprise controls
* Regional/data-residency options
* Other privacy-related settings

Do not make assumptions about privacy based solely on how the editor appears to work.

---

## 17. Privacy questions require careful answers

Suppose a user asks:

> "Does Cursor send my code to an AI model?"

A responsible answer should not make an absolute claim without checking the relevant current privacy documentation.

The assistant should distinguish between:

* What Cursor officially documents.
* What depends on the selected model or feature.
* What depends on account settings.
* What depends on the user's plan or organization.

This is an important example of why source-grounded answers are valuable.

---

## 18. Security

AI coding agents can access project files and, depending on configuration and tools, execute commands or interact with external systems.

Therefore users should understand the scope of permissions available to the agent.

Important principles include:

* Review changes.
* Be cautious with commands.
* Avoid exposing secrets unnecessarily.
* Understand which external tools are connected.
* Review MCP configurations.
* Follow organizational security policies.

These are practical precautions and should not be confused with specific claims about Cursor's security architecture.

---

## 19. Cursor as an ecosystem

A beginner may initially think:

> "Cursor = AI autocomplete."

The current Cursor product is broader.

A more complete conceptual model is:

```text
                 CURSOR
                    │
       ┌────────────┼────────────┐
       │            │            │
      Editor       Agent       Models
       │            │
       │       ┌────┼─────┐
       │       │    │     │
       │      Tools Rules MCP
       │       │
       │   ┌───┼───────────┐
       │   │   │           │
       │ Files Terminal  Browser
       │
       └──────── Context ─────────┘
```

This explains why Cursor can function as more than an autocomplete tool.

---

## 20. A practical workflow using tools

Suppose a user says:

> "The checkout page is broken."

A possible Agent workflow could be:

### Step 1 — Search

Find the checkout-related files.

### Step 2 — Read

Inspect the relevant implementation.

### Step 3 — Run

Start or inspect the application and reproduce the issue.

### Step 4 — Investigate

Inspect errors, logs, or browser behavior.

### Step 5 — Edit

Make a proposed fix.

### Step 6 — Verify

Run tests or other project checks.

### Step 7 — Review

Inspect the diff and confirm the change.

This demonstrates the central value of tools:

> **Tools allow the agent to interact with reality rather than relying entirely on generated text.**

---

## 21. What Cursor can and cannot be assumed to do

### Supported/documented capabilities

Cursor can provide AI-assisted development workflows involving:

* Code understanding
* Code search
* File editing
* Agentic coding
* Terminal interaction
* Browser interaction
* Planning
* Debugging
* Rules
* MCP integrations
* Multiple models

### Things you should not assume

Do not assume that Cursor:

* Always produces correct code.
* Understands every part of a project automatically.
* Can access every external system.
* Can safely execute every command.
* Can guarantee that an application works.
* Automatically knows proprietary company information.
* Can perform an action simply because the user asks for it.

The available capabilities depend on the tools, configuration, project, permissions, integrations, and current product functionality.

---

## 22. Troubleshooting mindset

When something does not work, avoid assuming:

> "The AI is broken."

Instead identify where the workflow failed.

Possible causes include:

1. The AI misunderstood the request.
2. The relevant context was missing.
3. The wrong files were identified.
4. A tool failed.
5. The code contained an existing problem.
6. The command produced an error.
7. The environment was configured differently than expected.
8. The feature or integration is unavailable in the current setup.

A useful debugging question is:

> **"What evidence do we have about what actually happened?"**

This encourages users to inspect logs, diffs, tool output, and application behavior rather than guessing.

---

## 23. Key terminology

**Tool:** A capability Agent can invoke to interact with files, terminals, browsers, or other systems.

**MCP:** Model Context Protocol, a protocol that allows Cursor to connect to external tools and data sources.

**MCP server:** A service that exposes capabilities through MCP.

**Model:** The AI model used to generate responses and perform reasoning.

**Terminal:** A command-line environment that Agent can use for supported tasks.

**Browser:** A tool that allows Agent to interact with web pages and inspect browser behavior.

**Privacy Mode:** A Cursor privacy-related setting documented by Cursor.

**Background Agent:** A workflow for supported agent work that can run outside the immediate interactive editor session.

---

## 24. Key takeaway

Cursor becomes much more powerful when its AI is connected to tools.

The basic progression is:

> **Model → understands and generates**

> **Context → provides information**

> **Tools → allow interaction**

> **Rules → provide persistent instructions**

> **MCP → connects external tools and data**

Together, these components allow Cursor to move from simply generating code toward an agentic development workflow.
