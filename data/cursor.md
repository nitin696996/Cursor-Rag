---
title: Cursor Overview and Getting Started

category: Getting Started
source_url: https://cursor.com/docs
last_updated: 2026-08-30
---# Getting Started with Cursor

**Document ID:** CUR-001
**Category:** Getting Started
**Audience:** Beginners, non-technical users, PMs, designers, junior developers
**Source:** Official Cursor Documentation
**Purpose:** Explain what Cursor is and how a new user can begin using it.

---

## 1. What is Cursor?

Cursor is an AI-powered code editor and coding agent designed to help users understand, build, modify, debug, and review software.

Unlike a traditional code editor, Cursor includes AI capabilities directly inside the development workflow. Its documentation describes Cursor as a coding agent that can understand a codebase, plan and build features, fix bugs, review changes, and work with tools used in software development.

The important distinction for a beginner is:

**A traditional editor primarily helps you write and manage code. Cursor adds AI-assisted capabilities that can help you understand and change that code.**

Cursor can therefore be used for both small tasks, such as improving text or making a small UI change, and larger tasks that involve multiple files.

**Source:** Cursor Documentation — Overview.

---

## 2. Do I need to know how to code to use Cursor?

Cursor is designed around natural-language interaction with AI, so users can describe what they want in ordinary language.

However, not knowing how to code does not remove the need for judgment. AI-generated changes should still be reviewed and verified, especially when the change affects important functionality.

Cursor's own quickstart recommends beginning with relatively low-risk tasks and reviewing the resulting changes.

For a beginner, a useful mental model is:

> **You can communicate the goal in natural language, while Cursor helps translate that goal into changes to the software.**

But the user remains responsible for deciding whether the resulting change is correct.

**Source:** Cursor Documentation — Quickstart.

---

## 3. Installing and opening Cursor

The first step is to install Cursor and open it.

Once Cursor is open, the user can work with an existing project or start working on a new project.

For an existing codebase, the important first step is to open the project so Cursor can work with its files and structure.

A beginner should not immediately ask Cursor to make a large change.

A better first interaction is to ask Cursor to explain the project.

Examples:

* "Explain what this project does."
* "Where is the main application entry point?"
* "Explain the folder structure."
* "Where is the authentication logic?"
* "How does the frontend communicate with the backend?"

These questions help the user understand the project before making changes.

---

## 4. Understanding an existing codebase

One of Cursor's important capabilities is helping users understand an unfamiliar repository.

Instead of manually opening every file, users can ask Cursor questions about the project.

For example:

> "Give me an overview of this application and explain the major components."

Cursor can search the codebase and identify relevant files and information.

This is particularly useful for people joining an existing project.

A product manager could use this to understand where a particular feature lives without manually reading the entire repository.

A developer could use it to quickly identify the files involved in a bug or feature.

---

## 5. Making your first change

Cursor's quickstart recommends beginning with a relatively low-risk task.

Examples include:

* Improving copywriting
* Making a small UI change
* Changing a simple component
* Fixing a small issue

A useful prompt describes the **desired outcome**, rather than prescribing every implementation detail.

For example:

> "Change the homepage headline to make it clearer for first-time users."

This gives Cursor a goal.

If the user already knows exactly what needs to change, they can describe the expected result directly.

---

## 6. Reviewing changes

After Cursor makes changes, users should review them.

Cursor provides a diff view showing changes made by the agent.

A diff allows the user to see:

* Which files changed
* What lines were added
* What lines were removed
* What code was modified

Reviewing the diff is important because AI-generated changes can be incorrect, incomplete, or different from what the user intended.

Cursor's quickstart recommends reviewing the diff and asking Cursor to run the checks already used by the project, such as tests, type checking, linting, or a local build.

**Important principle:**

> **Generating code is not the same as verifying code.**

---

## 7. What is Tab?

Cursor includes AI-assisted code completion through Tab.

Tab can provide suggestions while the user is editing code.

For a beginner, Tab can be thought of as an AI-powered autocomplete system.

The distinction between Tab and Agent is important:

* **Tab:** helps with inline code completion.
* **Agent:** can work on larger tasks, search files, edit files, and use tools.

Rules also do not affect Cursor Tab in the same way they affect Agent.

---

## 8. What is Chat?

Chat allows the user to interact with Cursor's AI using natural language.

A user can ask questions about:

* Code
* Files
* Architecture
* Errors
* Features
* Implementation approaches

For example:

> "Explain this function."

or:

> "Why is this API request failing?"

Chat becomes particularly useful when combined with context from the user's project.

---

## 9. What is Agent?

Agent is Cursor's AI assistant for completing more complex coding tasks.

According to the official documentation, Agent can search a codebase, edit files, run terminal commands, use web capabilities, and perform other tool-based actions.

The important beginner distinction is:

> **Chat can explain things; Agent can also take actions within the development workflow.**

Agent is therefore suitable for tasks such as:

> "Add a login page to this application."

or:

> "Find why the tests are failing and fix the problem."

Agent determines which files and tools are relevant to the task.

**Source:** Cursor Agent Overview.

---

## 10. What is Plan Mode?

Plan Mode is intended for larger or more complicated tasks.

Instead of immediately changing code, Agent:

1. Asks clarifying questions.
2. Researches the codebase.
3. Creates an implementation plan.
4. Lets the user review or edit the plan.
5. Builds the plan after approval.

Plan Mode is useful when:

* A task touches multiple files.
* There are several possible approaches.
* Requirements are unclear.
* Architectural decisions need review.
* The user wants to understand the proposed approach before implementation.

For a small change, Plan Mode may be unnecessary.

For a large feature, planning first can make the workflow easier to review.

**Source:** Cursor Plan Mode documentation.

---

## 11. A beginner's recommended workflow

A simple workflow is:

### Step 1 — Understand

Ask Cursor:

> "Explain this project to me."

### Step 2 — Locate

Ask:

> "Which files are relevant to the feature I want to change?"

### Step 3 — Plan

For a larger change, use Plan Mode.

### Step 4 — Implement

Let Agent make the proposed changes.

### Step 5 — Review

Inspect the diff.

### Step 6 — Verify

Run tests, linting, type checking, or the project's normal validation process.

### Step 7 — Iterate

If something is wrong, explain the observed problem to Cursor rather than blindly accepting the result.

---

## 12. Common beginner mistakes

### Mistake 1: Giving vague instructions

Bad:

> "Make my app better."

Better:

> "On the homepage, make the pricing section easier to understand for first-time visitors."

### Mistake 2: Asking for a huge change immediately

Large tasks can involve many files and decisions.

For complicated work, planning first is often more appropriate.

### Mistake 3: Accepting changes without reviewing them

Always inspect important changes.

### Mistake 4: Treating AI output as automatically correct

Cursor can make mistakes. Generated code needs verification.

### Mistake 5: Not giving enough context

If Cursor does not have the information needed to understand the task, explicitly provide relevant context.

---

## 13. Important terminology

**Codebase:** The collection of source code and related project files that make up a software project.

**Agent:** Cursor's AI assistant capable of performing multi-step coding tasks using tools.

**Prompt:** The instruction or request given to the AI.

**Diff:** A representation of changes between versions of files.

**Plan Mode:** A workflow where Cursor researches the project and creates a plan before implementing a larger change.

**Terminal:** A command-line interface through which commands can be executed.

**Rule:** Persistent instructions that guide Agent's behavior.

---

## 14. Key takeaway

A beginner should think about Cursor as:

> **An AI development assistant that can understand a project, answer questions about it, plan changes, modify files, use development tools, and help verify the result.**

The safest workflow is not:

> Ask → Accept.

It is:

> **Understand → Ask → Review → Verify.**
