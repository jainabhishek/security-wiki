# How GitHub's agentic security principles make our AI agents as secure as possible — GitHub Blog (raw capture)

> Source: https://github.blog/ai-and-ml/github-copilot/how-githubs-agentic-security-principles-make-our-ai-agents-as-secure-as-possible/
> Publisher: GitHub Blog · Date: 2025-11-25
> Captured: 2026-12-16 via `tools/fetch_text.py` (HTTP 200, full text read) (condensed).

Author: Rahul Zhade. Reading time 6 minutes.

## Introduction (no heading)

- GitHub wrote a set of guidelines so that every agent design keeps a human in the loop. The more "agentic" a product is, the more it can do, and the greater the risk and impact.
- GitHub built its hosted agents to maximize interpretability, minimize autonomy, and reduce anomalous behavior. The post covers the threat model for Copilot coding agent and the controls.

## Security concerns

Three classes of risk:

1. Data exfiltration. An agent with Internet access can leak context data, for example send repository data to a bad site, or leak a write-access GitHub token to a malicious endpoint.
2. Impersonation and action attribution. It can be unclear whose permissions an agent uses and who gave the directive. Example: when someone assigns Copilot coding agent to an issue, is the directive from the issue author or the assigner? Incidents also need traceability.
3. Prompt injection. Agents act for the initiating user, who must know what the agent will do. Agents take prompts from GitHub Issues, repository files, and more. Attackers can hide directives and trick maintainers into running agents with bad directives.

## Rules for agentic products

1. Ensure all context is visible.
   - Example attack: an issue with invisible Unicode that carries prompt injection. A maintainer assigns Copilot and does not see the directive.
   - Control: GitHub shows the files that context comes from. It tries to remove invisible or masked content (Unicode, HTML tags) before the text reaches the agent.
2. Firewall the agent.
   - Copilot coding agent has a firewall that limits access to harmful external resources. Users can configure the agent's network access.
   - Trade-off: GitHub automatically lets MCP interactions bypass the firewall.
   - Copilot Chat does not run code automatically. HTML output shows as code first, and a user must turn on rich preview to run it.
3. Limit access to sensitive information.
   - Give the agent only what it needs. CI secrets and files outside the current repository do not pass to agents automatically.
   - The GitHub token for the coding agent is revoked when the session ends.
4. Prevent irreversible state changes without a human.
   - The coding agent can only create pull requests. It cannot commit to the default branch.
   - Pull requests that Copilot creates do not run CI automatically. A human must review and run GitHub Actions by hand.
   - In Copilot Chat, MCP interactions ask for approval before each tool call.
5. Attribute actions to both initiator and agent.
   - Pull requests from the coding agent are co-committed by the initiating user. They use the Copilot identity to show they are AI-generated.
6. Gather context only from authorized users.
   - Agents work under the permissions of the user who started them.
   - Only users with write access to the repository can assign the coding agent to an issue.
   - For public repositories especially, the agent reads issue comments only from users with write access.

## Closing

- GitHub says the principles apply to any new AI product, from code agents to chat. It points to the public docs for Copilot coding agent.
