# Participant update: contractual coverage and portable setup

## Complete SQL and independent continuation

The main guide now includes the complete step 11.1 SQL and links to `exercises/find_related_requests.solution.sql`. The original exercise template is unchanged so local participant solutions remain distinct. The new [continuation walkthrough](continue_testing.md) provides Windows/PowerShell and macOS/Linux setup, safe update/backup instructions, personal OCI renewal, direct tool checks, agent registration/reuse, sequential manual questions, evidence/metrics review and separate human case/memory approvals. It also explains home-network ACL failures and the shared-database shutdown boundary.

The participant CLI now reports only sanitized DPY/DPI/ORA/TNS codes alongside the existing numeric code, so `database_code=0` need not hide ORA-12506. Raw driver messages, endpoints and credential values are not printed by that diagnostic. Publishing this release does not run SQL in OCI, read credentials, restart the database or invoke a model.

This update improves the existing Workshop 3 participant code. It does not recreate your cloud identity, database schema, managed memory, credentials, model profile or corpus vectors. Keep your assigned private package and calibrated session. Follow the [participant guide](participant_step_by_step.md) for the full journey.

## What changes

- The known approved seed memory has a reviewed Spanish reading translation and a collapsed English original. Its stored content and provenance remain unchanged. Other memory revisions keep their actual original text.
- Semantic filtering still uses the assigned calibrated threshold and the same top three candidates. A semantically accepted v2 payload-comparison clause can explicitly link its approved different-payload rule from that same candidate set and canonical document/version. The rule retains its measured distance and is labeled as a contract dependency, not as passing the semantic threshold.
- Escalation proposals require literal citations covering the complete v2 rejection and preservation/escalation rule. Missing policy context or incomplete action citations stops the result without a case proposal.
- Read-only revalidation of a completed response replays that same explicit linked-source policy. Stored text/hash, version, corpus, original trace, scores and threshold must still match; this does not waive the threshold for arbitrary sources.
- The guide covers the portable private-package installer, the generated assignment/evidence paths, a new exercise terminal and macOS/Linux setup. Restore both private paths after restarting Streamlit; the default evidence directory may differ from your assignment.

A Windows participant rehearsal verified setup, the corrected live investigation, separate human case/lesson approvals, persistence after reconnection and read-only uniqueness/idempotency checks. Local regression and distribution checks also pass. A fresh installation of the eventual published update, broader questions, Linux runtime and multi-participant concurrency remain separate acceptance gates. Obtain the facilitator's current authorization before paid calls; updating code does not provide a new inference allowance.

## Existing local installations

Stop your own local Streamlit process before updating. From your repository root inspect:

```powershell
git status --short
```

If it reports local work, preserve it and ask the facilitator to help update before continuing. Completed SQL exercises must be retained. For a clean checkout, after the facilitator confirms publication of this release:

```powershell
git pull --ff-only
python -m pip install -e ".[dev,lab03-agent]"
python -m pip check
python -m pytest labs/lab03_payment_agent/tests -q
python -m streamlit run labs/lab03_payment_agent/ui/app.py --server.address 127.0.0.1 --server.port 8503 --server.fileWatcherType none
```

Use your project-local Python 3.11.9 virtual environment. On macOS/Linux activate `.venv/bin/activate` and use the equivalent shell syntax in the guide. Reconnect with your installed session path, its evidence directory and your two private credentials. Inspect an existing registered team instead of creating the same six objects again.

Keep previous reports unchanged: this update cannot make an earlier model answer cite a source it did not receive. A new paid investigation requires explicit facilitator authorization. Review the actual new answer and citations before independently approving a case and a procedural lesson.
