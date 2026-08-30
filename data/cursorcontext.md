---
title: Cursor Context and Rules
category: Context and Rules
source_url: https://docs.cursor.com/context/rules
last_updated: 2026-08-30
---# Context, @ Symbols, Rules & Customization in Cursor

**Document ID:** CUR-003
**Category:** Context / Customization
**Audience:** Beginners, PMs, designers, developers
**Source:** Official Cursor Documentation
**Purpose:** Explain how users provide information and persistent instructions to Cursor.

---

## 1. What does "context" mean?

In an AI coding environment, context is the information available to the model when it generates a response or performs a task.

Context can include information such as:

* User instructions
* Relevant source code
* Files
* Project structure
* Rules
* Tool results
* Other information retrieved during the task

Context matters because an AI cannot make an accurate decision about information it does not have access to.

For example, asking:

> "Fix the authentication bug."

is less informative than:

> "The login request returns a 401 after password reset. Investigate the authentication flow and identify the relevant files."

The second request provides more information about the problem.

---

## 2. Why does context matter?

Consider a project containing:

```text
frontend/
backend/
database/
tests/
docs/
```

If you ask:

> "Change the button."

Cursor may need additional information.

Which button?

Which page?

What behavior?

What design system?

What files?

The user can provide more context through the conversation and Cursor's context mechanisms.

Good context reduces unnecessary searching and helps the model understand what the user actually means.

---

## 3. @ Symbols

Cursor provides @-symbol functionality for referencing context.

Users can use @ mentions to point Cursor toward relevant information.

Depending on the available context type, this can help reference:

* Files
* Folders
* Code
* Documentation
* Other supported project context

The purpose is simple:

> **Instead of describing everything manually, point Cursor toward the relevant information.**

For example:

> "Review @login.ts and explain why authentication can fail."

This is more precise than:

> "Look through my project and find something related to login."

---

## 4. Context and retrieval

A useful mental model is:

> **The user provides a question → Cursor determines or receives relevant context → the AI generates an answer or performs an action.**

This resembles a retrieval process because the system needs relevant information before making a useful response.

For a large repository, searching the entire project blindly for every request would be inefficient.

Cursor therefore provides mechanisms for finding and supplying relevant project information.

---

## 5. What are Cursor Rules?

Rules are persistent instructions that guide Agent.

A normal prompt might say:

> "Use TypeScript for this task."

A rule can make a preference persistent so the user does not have to repeat it every time.

Examples:

> "Use TypeScript for new files."

> "Prefer functional React components."

> "Keep components under 200 lines."

> "Use the repository pattern for database access."

Rules can therefore encode:

* Coding conventions
* Project architecture
* Team preferences
* Workflows
* Formatting requirements
* Other persistent instructions

Cursor describes Rules as system-level instructions for Agent.

---

## 6. Why use Rules?

Without rules, a user may repeatedly tell the AI the same thing.

For example:

> "Use TypeScript."

> "Use TypeScript."

> "Remember that we use TypeScript."

A project rule can encode that preference once.

The benefit is consistency.

Rules can also be shared with a development team when they are stored in the project and version-controlled.

---

## 7. Project Rules

Project Rules are stored in:

```text
.cursor/rules/
```

They are version-controlled with the project.

This makes them useful for team-level coding conventions.

For example:

```text
.cursor/
└── rules/
    ├── frontend.mdc
    ├── backend.mdc
    └── testing.mdc
```

A frontend rule might specify:

* Use TypeScript.
* Follow existing component patterns.
* Use the project's styling approach.

A backend rule might specify:

* Follow the existing API structure.
* Use the repository pattern.
* Add tests for new endpoints.

---

## 8. Different ways Project Rules can apply

Cursor supports several application behaviors for project rules.

### Always Apply

The rule is included in every relevant Agent conversation.

Use this for instructions that should consistently apply.

### Apply Intelligently

Agent determines whether the rule is relevant based on its description.

This is useful when a rule applies only to certain types of work.

### Apply to Specific Files

A rule can be associated with file patterns.

For example, a frontend rule could apply to:

```text
*.tsx
```

### Apply Manually

The user can explicitly reference the rule in chat.

These different mechanisms allow rules to be scoped rather than applying every instruction everywhere.

**Source:** Cursor Rules documentation.

---

## 9. User Rules

User Rules are global preferences.

They apply across projects rather than being tied to one specific repository.

Examples include communication preferences such as:

> "Reply concisely."

or coding preferences that the user wants to use across projects.

User Rules are configured through Cursor's customization/settings experience.

An important distinction:

> **Project Rules belong to a project. User Rules represent global preferences.**

---

## 10. Team Rules

Cursor also supports Team Rules for teams using supported team or enterprise functionality.

Team rules allow organizations to define instructions centrally for team members.

This can help standardize workflows and coding practices.

The exact availability of team functionality depends on the Cursor plan and organization setup.

---

## 11. AGENTS.md

Cursor also supports `AGENTS.md` as a markdown-based way of providing agent instructions.

A project can contain an `AGENTS.md` file with instructions such as:

```markdown
# Project instructions

- Use TypeScript for new files.
- Follow the repository pattern for data access.
- Add tests for new API endpoints.
```

This provides a simpler alternative to more structured `.cursor/rules` configurations.

Nested `AGENTS.md` files can also provide instructions for more specific parts of a project.

---

## 12. Rules vs prompts

A useful distinction:

### Prompt

A prompt gives instructions for a particular interaction.

Example:

> "Use TypeScript for this component."

### Rule

A rule provides reusable instructions intended to persist across relevant Agent interactions.

Example:

> "All new frontend components must use TypeScript."

So:

> **Prompt = instruction for this interaction**

> **Rule = reusable instruction for future Agent work**

---

## 13. Rules do not mean the AI has permanent memory

Rules provide persistent instructions by including their contents in the model's context when applicable.

They should not be confused with the model permanently learning new knowledge.

For example, if a rule says:

> "Use Tailwind CSS."

that does not train the AI to permanently know your preference.

Instead, the instruction is supplied to the Agent when the rule applies.

---

## 14. Writing effective rules

Good rules should be:

### Specific

Bad:

> "Write good code."

Better:

> "Use TypeScript for all new frontend files."

### Actionable

Bad:

> "Make the application maintainable."

Better:

> "Keep API handlers thin and place business logic in the service layer."

### Focused

Avoid putting every possible instruction into one huge rule.

Cursor's documentation recommends keeping rules focused and splitting large rules into smaller files.

### Relevant

Only add a rule when it represents a real recurring requirement.

---

## 15. Example: Product team's rules

Imagine a startup has these requirements:

```text
Frontend:
- TypeScript
- React
- Existing component patterns

Backend:
- FastAPI
- Service layer
- Automated tests

Database:
- PostgreSQL
- Existing migration system
```

Instead of repeatedly explaining these requirements to Agent, the team can encode appropriate project instructions.

Now a developer can ask:

> "Add a user profile page."

Agent has persistent project guidance available when relevant.

---

## 16. What are Skills?

Cursor also provides Skills as part of its customization system.

Skills are designed to package reusable capabilities or workflows for Agent.

This differs conceptually from a simple rule:

> **Rule = instructions**

> **Skill = reusable capability/workflow**

The exact implementation and available Skills can evolve as Cursor's customization system changes.

---

## 17. What are Plugins?

Cursor's customization system also includes plugins.

Plugins can package capabilities for particular workflows and can work alongside other customization mechanisms such as Skills and MCP.

The Customize area brings several of these mechanisms together.

Users can manage customization at different scopes depending on their setup.

---

## 18. Context management for beginners

A beginner does not need to understand every internal detail of context.

A useful rule is:

> **Give Cursor the information it needs, but avoid overwhelming it with irrelevant information.**

For a specific task:

1. Explain the desired outcome.
2. Identify relevant files if you know them.
3. Mention important constraints.
4. Let Cursor search for additional information.
5. Review what it proposes.

For example:

> "Update the checkout button in the payment page. Keep the existing design system and don't change payment logic."

This gives the AI:

* The target
* The constraint
* The desired outcome

---

## 19. Common mistakes

### Mistake 1: Confusing context with memory

Context is information available to the model for a task. It is not necessarily permanent memory.

### Mistake 2: Creating huge rules

Large, unfocused rules can become difficult to maintain.

### Mistake 3: Making every rule always apply

Some instructions are relevant only to specific files or tasks.

### Mistake 4: Giving contradictory instructions

If different instructions conflict, the resulting behavior may not match expectations.

### Mistake 5: Assuming @-mentioning solves everything

Context references help the AI access relevant information, but the user still needs to communicate the desired outcome clearly.

---

## 20. Key takeaway

Think of Cursor customization as layers:

```text
Prompt
   ↓
"This is what I want now."

Context
   ↓
"This is the information relevant to the task."

Rules
   ↓
"These are the instructions I want Agent to follow repeatedly."

Skills / Plugins / MCP
   ↓
"These extend what Cursor can do and how it can work."
```

The goal is not to give the AI as much information as possible.

The goal is to provide the **right information and instructions at the right time**.
