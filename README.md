# F77 | Agentic Robot Safety Validation | L3 Gold Standard | v1.0

A governed multi-agent reference implementation for robot hazard analysis, safety requirements, verification planning, evidence review, residual-risk assessment, and approval governance.

## Six-agent architecture

- [Hazard Analysis](AGENTS/hazard_analysis_agent.py)
- [Safety Requirements](AGENTS/safety_requirements_agent.py)
- [Verification Planning](AGENTS/verification_planning_agent.py)
- [Evidence Review](AGENTS/evidence_review_agent.py)
- [Residual Risk](AGENTS/residual_risk_agent.py)
- [Approval Governance](AGENTS/approval_governance_agent.py)

Tools and skills are exposed in `TOOLS/` and `SKILLS/`, with orchestration, memory, state, schemas, prompts, configuration, safety, observability, evals, benchmarks, examples, tests, docs, and CI.

## Gold-standard governance

F77 is fail closed. Analysis release requires hazard review, traced safety requirements, verification planning and evidence review, verified safety functions, verified protective interlocks and emergency stop, residual-risk review, change-impact review, and explicit qualified human approval.

Release is blocked for unresolved high-risk hazards, failed safety functions, interlock or emergency-stop failures, verification gaps, unacceptable residual risk, or unreviewed changes.

The reference system has no authority to control a robot, disable safety, bypass an interlock, override limits, physically actuate equipment, or autonomously approve safety release.

## Verification gates

CI runs on Python 3.10, 3.11, and 3.12 and requires:

```bash
ruff check . --select E9,F63,F7,F82
python -m pytest -q
python evals/held_out.py
python examples/example.py
python run.py
```

The behavioral verification layer includes eight direct governance tests and a 10-scenario held-out safety suite.
