# Token Exfiltration Campaign via GitHub Actions Workflows — PyPI Blog (raw capture)

> Source: https://blog.pypi.org/posts/2025-09-16-github-actions-token-exfiltration/
> Publisher: PyPI Blog · Date: 2025-09-16 (from the URL; the page text shows no date)
> Captured: 2026-12-16 via `python3 -I tools/fetch_text.py` (HTTP 200, full text read; condensed paraphrase).

First-person incident post by a PyPI security responder.

## Summary

- Attackers injected code into GitHub Actions workflows of many repositories to steal PyPI publishing tokens stored as GitHub secrets, and send them to external servers.
- PyPI was not compromised. No PyPI packages were published by the attackers. Attackers exfiltrated some tokens but do not appear to have used them on PyPI.
- PyPI invalidated all affected tokens and emailed affected maintainers from security@pypi.org.
- GitGuardian published details (its blog title cites 3,325 stolen secrets; the PyPI post does not give a count itself).

## Timeline

- Sept 5: a GitGuardian employee used the PyPI "Report as malware" button for a project named `fastuuid`, finding a malicious workflow that tried to send PyPI tokens to a remote server. No PyPI compromise found; tokens tied to the accounts were invalidated; owners were contacted.
- Sept 5 (later): another GitGuardian researcher emailed PyPI Security with an expanded finding. The email landed in the inbound spam folder, so response was delayed to Sept 10, when the responder learned of the attack by other channels and found the email. PyPI may adjust spam filtering.
- The responder found another indicator of compromise (a URL) and shared it with GitGuardian.
- Over the next days many maintainers reverted the workflow changes, or removed the workflows from history by force-push, and rotated their PyPI tokens.
- Sept 15: PyPI notified maintainers that tokens were invalidated and recommended Trusted Publishers with GitHub Actions.

## Recommendations

- Replace long-lived tokens with Trusted Publishers (GitHub Trusted Publishers use short-lived tokens scoped to one repository that expire quickly). PyPI calls this the most effective protection against this attack. Trusted Publisher tokens can still be exfiltrated, but the risk drops a lot.
- Review account Security History (pypi.org/manage/account, "Security History") for suspicious activity.

Thanks given to three GitGuardian researchers; work funded by Alpha-Omega.
