# F77 Agentic Robot Safety Validation

Standalone multi-agent reference implementation for robot hazard analysis, safety requirements, verification planning, evidence review, residual risk assessment, and approval governance.

Agents: [Hazard Analysis](AGENTS/hazard_analysis_agent.py), [Safety Requirements](AGENTS/safety_requirements_agent.py), [Verification Planning](AGENTS/verification_planning_agent.py), [Evidence Review](AGENTS/evidence_review_agent.py), [Residual Risk](AGENTS/residual_risk_agent.py), [Approval Governance](AGENTS/approval_governance_agent.py).

Tools are in `TOOLS/`, skills in `SKILLS/`, with orchestration, memory, state, schemas, prompts, config, safety, observability, evals, benchmarks, examples, tests, docs, and CI.

No robot control or safety system override is permitted.
