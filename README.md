# AutoGen Group Chat Demo

This project is a small working example of a multi-agent group chat built with AutoGen. It demonstrates how two AI agents can collaborate in a shared conversation to discuss an internal organizational initiative and produce a useful outcome.

The current example simulates an internal Slack discussion about rolling out an AI assistant for HR and onboarding. One agent speaks as an Engineering Lead and focuses on architecture, privacy, ownership, and rollout risk. The second agent speaks as an Operations Manager and turns that into a practical internal plan with stakeholders, phased delivery, and next steps.

## What This Project Demonstrates

- How to create a simple AutoGen group chat with multiple agents.
- How to assign different roles and system prompts to each agent.
- How to make the conversation feel like a realistic internal organizational discussion.
- How to use `.env` configuration for the OpenAI API key and model.
- How to run the project reproducibly with pinned dependencies.

## Project Files

- `groupchat_demo.py`: main demo script.
- `requirements.txt`: pinned Python dependencies.
- `.env`: local environment variables for the OpenAI API key and model.

## Current Example Scenario

The demo is currently set up around this internal business scenario:

> The company wants to roll out an internal AI assistant for HR and onboarding in Slack. The assistant should answer employee questions about leave policies, benefits, onboarding steps, required training, and where to find internal documents.

### Agent Roles

- `EngineeringLead`: explains architecture approach, HR data and privacy concerns, ownership boundaries, integration points, and rollout risks.
- `OperationsManager`: converts the technical discussion into a cross-functional plan, stakeholder alignment, phased rollout, and next actions.

## Sample Output Excerpt

Below is a shortened example of the kind of output this project generates:

```text
EngineeringLead:
We'll likely use an NLP-backed assistant with a backend layer that retrieves approved HR and onboarding content.
Key concerns include HR data privacy, access controls, audit logging, and clear ownership between HR, IT, and compliance.

OperationsManager:
We'll run this as a phased rollout starting with a pilot group, then expand after feedback.
Stakeholders should include HR, IT, Legal, Compliance, and Slack administrators.
Next steps: align stakeholders, build a prototype, and complete a security review.
```

## Screenshots

The project includes screenshots of the current demo output in the `demo/` folder.

### Prompt

![User prompt](./demo/user.PNG)

### Engineering Lead Response

![Engineering lead output](./demo/engineeringlead.PNG)

### Technical Tradeoffs

![Technical tradeoffs](./demo/technical%20tradeoff.PNG)

### Operations Manager Response

![Operations manager output](./demo/operationalmanager.PNG)

### Stakeholders And Plan

![Stakeholders involved](./demo/stakeholders%20involved.PNG)

## Setup

### 1. Create and activate a virtual environment

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Create `.env`

```env
OPENAI_API_KEY=your_openai_api_key
OPENAI_MODEL=gpt-4o
```

### 4. Run the demo

```bash
python3 groupchat_demo.py
```

## Use Cases

This style of multi-agent group chat is helpful when a problem needs multiple perspectives instead of a single generic answer.

Examples include:

- HR and onboarding assistants for employee policy questions and new-starter support.
- Internal IT helpdesk assistants that combine technical troubleshooting with escalation guidance.
- Cross-functional planning sessions where one agent focuses on engineering constraints and another on operations or delivery.
- Internal policy and compliance assistants that convert policy content into practical staff guidance.
- Incident-response simulations where different agents represent engineering, operations, and leadership viewpoints.

## Why This Is Useful In A Real Organization

In a real environment, this approach is useful because organizations rarely make decisions from one angle only. A rollout often involves engineering, security, HR, legal, support, and operations. Multi-agent chat lets you encode those different perspectives into the conversation so the output is more structured and more realistic.

This can help teams:

- spot delivery risks earlier,
- separate technical decisions from operational planning,
- produce more useful internal summaries,
- standardize the shape of planning discussions,
- and create reusable decision-support workflows.

## How To Make It Practical In A Real Environment

The current script is intentionally small, but in a real company you would usually extend it with guardrails, retrieval, and ownership controls.

### Recommended practical improvements

- Connect the assistant to approved internal sources such as HR policy documents, onboarding checklists, benefits FAQs, and internal knowledge bases.
- Restrict responses to approved content instead of letting the model answer freely on sensitive topics.
- Add role-based access controls so only the right users can see protected content.
- Log prompts and responses for review, audit, and quality control where policy allows.
- Add an escalation path so the assistant can hand off uncertain or sensitive cases to HR or IT.
- Add feedback collection to identify poor answers and improve the workflow over time.

### How It Can Be Fine-Tuned For Real Use

In practice, the most useful tuning usually comes from workflow design, retrieval, and governance before model fine-tuning.

You can make this more effective by:

- refining agent system prompts for your organization’s tone, policy boundaries, and approval process,
- grounding answers with retrieval from internal documents,
- defining explicit refusal behavior for sensitive HR questions,
- adding department-specific agents such as `HRManager`, `LegalAdvisor`, or `SecurityLead`,
- structuring output into action plans, risks, owners, and timelines,
- and only then considering model fine-tuning if your use case has strong domain-specific language or repeated internal patterns that prompt engineering alone does not solve.

## Suggested Next Enhancements

- Add a third agent such as `HRManager` or `LegalAdvisor`.
- Load HR policy content from files or a knowledge base.
- Add termination conditions and stronger conversation controls.
- Save the final plan to a file or JSON for downstream workflows.
- Add a web or Slack interface for a more realistic demo.

## Notes

- The script is designed to run with the local `.venv` when available.
- The project currently uses the modern AutoGen packages: `autogen-agentchat` and `autogen-ext[openai]`.
- Avoid committing real API keys in `.env`.