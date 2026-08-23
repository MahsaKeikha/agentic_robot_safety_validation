# F77 Agentic Robot Safety Validation

**Maturity:** L3 Gold Standard  
**Version:** 1.0.0

A governed six-agent reference architecture for robot safety validation across hazard analysis, safety requirements, verification planning, evidence review, residual-risk assessment, and qualified approval governance.

F77 is designed as a reusable safety-engineering reference for robotic systems in which hazards are identified, translated into traceable safety requirements, verified with objective evidence, reviewed for evidence quality, assessed for residual risk, and blocked from release whenever material safety evidence is missing or unacceptable.

This repository supports analysis, validation planning, evidence organization, and governance. It does not control a robot, bypass a safety function, disable an interlock, override limits, energize equipment, actuate machinery, or autonomously approve a robot for deployment.

## Safety-validation lifecycle

```text
system definition
      |
      v
 hazard analysis
      |
      v
safety requirements
      |
      v
verification planning
      |
      v
 evidence review
      |
      v
residual-risk assessment
      |
      v
approval governance
      |
      v
qualified human authority
```

The architecture is deliberately fail closed. A polished report cannot substitute for missing verification, unresolved hazards, failed safety functions, or unacceptable residual risk.

## Six-agent architecture

| Agent | Responsibility | Core question |
|---|---|---|
| Hazard Analysis Agent | Identifies hazards, hazardous situations, initiating events and potential harms | What can go wrong, under which conditions, and with what consequence? |
| Safety Requirements Agent | Converts risk controls into traceable safety requirements | What safety behavior must the system demonstrably satisfy? |
| Verification Planning Agent | Defines verification methods, scenarios, acceptance criteria and evidence needs | How will each safety requirement be objectively verified? |
| Evidence Review Agent | Reviews test evidence, provenance, completeness and quality | Does the available evidence actually support the claimed safety function? |
| Residual Risk Agent | Reviews remaining risk after implemented controls | What risk remains after controls, and is it acceptable to qualified reviewers? |
| Approval Governance Agent | Applies release gates and human-approval requirements | Can this analysis be released for qualified safety approval? |

No single agent can independently approve safety release.

## Repository structure

```text
AGENTS/
├── hazard_analysis_agent.py
├── safety_requirements_agent.py
├── verification_planning_agent.py
├── evidence_review_agent.py
├── residual_risk_agent.py
└── approval_governance_agent.py

SKILLS/
├── hazard_analysis.py
├── safety_requirements.py
├── verification_strategy.py
├── residual_risk_review.py
└── approval_governance.py

TOOLS/
├── hazard_register_tool.py
├── requirement_trace_tool.py
├── verification_matrix_tool.py
├── evidence_quality_tool.py
└── approval_gate_tool.py

orchestration/
memory/
state/
schemas/
prompts/
config/
safety/
observability/
evals/
benchmarks/
examples/
tests/
docs/
.github/workflows/ci.yml
run.py
pyproject.toml
README.md
```

This separation keeps specialist reasoning distinct from deterministic evidence structures, release gates, and workflow state.

## Defining the system under validation

Safety validation starts with a clear system boundary.

A validation package should identify, where applicable:

```text
system_id
robot_type
intended_use
operating_modes
automation_level
workspace
human_interaction_mode
payload_or_tooling
interfaces
energy_sources
safety_functions
software_version
hardware_version
configuration_id
applicable_constraints
```

A safety claim is only meaningful for the configuration, operating conditions, and system boundary actually tested.

## Hazard analysis

The Hazard Analysis Agent supports structured identification of hazards and hazardous situations.

Potential robot hazards can include:

- crushing
- trapping
- shearing
- impact
- collision
- unexpected motion
- overspeed
- excessive force or torque
- dropped payload
- tool hazards
- loss of stability
- falling robot or component
- electrical hazards
- thermal hazards
- battery hazards
- stored-energy release
- pneumatic or hydraulic hazards
- unexpected restart
- control-system faults
- sensor failures
- perception failures
- communications loss
- cybersecurity-induced unsafe behavior
- human factors and foreseeable misuse

`TOOLS/hazard_register_tool.py` provides the deterministic hazard-register abstraction.

A useful hazard record can include:

```text
hazard_id
hazard
initiating_event
sequence_of_events
hazardous_situation
potential_harm
operating_mode
initial_risk
risk_control
verification_reference
residual_risk
status
owner
```

## Safety requirements

The Safety Requirements Agent converts risk controls and system constraints into verifiable requirements.

Examples can include requirements for:

- maximum speed
- maximum force
- torque limits
- safe separation
- protective stopping
- emergency stop
- guard interlocks
- gate interlocks
- monitored standstill
- reduced-speed modes
- safe torque off
- safe limited speed
- safe direction where applicable
- workspace limits
- tool control
- fault detection
- safe restart
- loss-of-communications behavior
- safe state under power or sensor failure

`TOOLS/requirement_trace_tool.py` provides the reference traceability layer.

Each safety requirement should be uniquely identifiable, testable, versioned, and linked back to the hazard or risk control that created it.

## Traceability

A useful safety traceability chain is:

```text
hazard
  |
  v
risk control
  |
  v
safety requirement
  |
  v
implementation
  |
  v
verification method
  |
  v
test evidence
  |
  v
residual-risk review
```

Missing links should remain visible as blockers.

A safety function should never be treated as verified merely because it appears in a requirements document.

## Safety functions

Robot safety functions can be implemented in hardware, software, safety controllers, drives, sensors, interlocks, or combinations of these.

Validation should characterize:

- triggering condition
- intended safe response
- response time
- diagnostic coverage
- failure behavior
- reset behavior
- restart behavior
- independence assumptions
- environmental assumptions
- interface dependencies

Safety-function behavior should be validated under representative faults, not only under nominal operation.

## Emergency stop validation

Emergency stop behavior is a critical validation domain.

A complete review can examine:

- accessibility
- identification
- activation behavior
- stop response
- energy removal or controlled stop behavior
- reset behavior
- restart prevention
- interaction with other control modes
- behavior after faults

An emergency-stop test must verify actual behavior. Presence of a physical button alone is not evidence that the safety function works as intended.

Failure of emergency-stop verification is an immediate release blocker in F77.

## Protective interlocks

Protective interlocks can include gates, doors, guards, light curtains, safety scanners, enabling devices, area scanners, and other protective devices.

Validation should verify:

- detection coverage
- correct state transitions
- stop behavior
- reset behavior
- bypass prevention
- diagnostic behavior
- interaction with maintenance or teaching modes
- single-fault behavior where required

An interlock that can be silently bypassed or disabled without controlled authorization represents a critical governance finding.

## Speed, force, torque and motion limits

Where safety depends on motion limits, validation should verify both the configured limit and the observed behavior.

Evidence can include:

- command limit
- measured speed
- measured force
- measured torque
- stopping distance
- stopping time
- overshoot
- fault response
- measurement uncertainty
- environmental conditions

A configured software constant is not sufficient by itself when physical safety depends on actual motion behavior.

## Stop-time and separation evidence

For applications that depend on protective separation, stopping behavior should be characterized under representative conditions.

Factors can include:

- robot speed
- payload
- tooling
- direction of motion
- braking state
- floor or mounting condition
- controller mode
- safety-controller response
- sensor detection latency
- network latency where relevant

Worst-case or appropriately bounded stopping evidence should support the safety calculation.

## Human-robot interaction

Validation should explicitly consider human access and interaction.

Relevant scenarios can include:

- normal operation
- loading and unloading
- teaching
- programming
- recovery
- maintenance
- cleaning
- fault response
- collaborative work
- bystander access

A safety strategy that works only when people never enter the workspace is not sufficient for an application where foreseeable human access exists.

## Collaborative applications

Collaborative robot applications require application-specific validation rather than assuming that a robot marketed as collaborative is safe in every use.

Relevant review can include:

- speed and separation monitoring
- power and force limiting
- hand-guiding modes
- monitored standstill
- tool hazards
- payload hazards
- pinch points
- fixture hazards
- operator posture
- unintended human approach

The safety of the complete application matters, not only the robot arm.

## Verification planning

The Verification Planning Agent builds an objective test strategy.

`TOOLS/verification_matrix_tool.py` provides the reference verification structure.

A verification record can include:

```text
requirement_id
hazard_id
test_id
method
setup
configuration
preconditions
fault_injection
acceptance_criteria
measurement_method
result
evidence_reference
review_status
```

Methods can include inspection, analysis, simulation, test, demonstration, measurement, fault injection, or combinations.

Acceptance criteria should be defined before final result interpretation whenever possible.

## Nominal and fault-condition testing

Safety validation must go beyond normal operation.

Representative fault conditions can include:

- sensor failure
- encoder failure
- communications loss
- network delay
- actuator fault
- controller restart
- power interruption
- safety-device failure
- blocked sensor
- stale perception input
- corrupted command path
- mode mismatch
- interlock failure
- watchdog timeout

The relevant set depends on architecture and risk analysis.

## Evidence quality

The Evidence Review Agent checks whether reported evidence is trustworthy and applicable.

`TOOLS/evidence_quality_tool.py` provides deterministic support for evidence-quality review.

Evidence quality can depend on:

- correct system configuration
- test-environment fidelity
- calibrated instrumentation
- measurement uncertainty
- test repeatability
- fault injection validity
- timestamp integrity
- software and hardware version
- reviewer independence
- traceable raw results
- unambiguous pass/fail criteria

A screenshot, narrative statement, or informal observation may be insufficient evidence for a consequential safety claim.

## Simulation versus physical validation

Simulation can provide valuable coverage for hazardous or rare scenarios, but simulation evidence should be clearly distinguished from physical evidence.

Useful validation questions include:

- Is the plant model validated?
- Are actuator limits realistic?
- Are sensor delays represented?
- Are contact dynamics represented?
- Are human interactions represented?
- Are failure modes included?
- Has simulation been correlated with physical behavior?

Simulation can supplement but should not silently substitute for required physical validation.

## Regression and change impact

Any material change can invalidate prior safety evidence.

Change-impact review should consider:

- software changes
- controller configuration changes
- robot firmware
- drive settings
- tooling
- payload
- fixtures
- safety devices
- sensor positions
- workspace layout
- networking
- operating modes
- calibration
- maintenance replacement parts

A previous test result should not automatically remain valid after a change that affects the safety argument.

## Residual risk

The Residual Risk Agent reviews what remains after risk controls are implemented and verified.

A residual-risk record can include:

```text
hazard_id
implemented_controls
verification_evidence
residual_severity
residual_probability_or_exposure
uncertainty
additional_controls_considered
warning_or_instruction_dependencies
human_review_state
```

Residual-risk acceptability remains a qualified human responsibility.

The system must not reduce a risk score merely to satisfy a release target.

## Safety case evidence

F77 can be used to organize a structured safety case in which claims are supported by evidence.

A useful pattern is:

```text
safety claim
    |
    v
argument
    |
    v
supporting requirements
    |
    v
verification evidence
    |
    v
residual-risk review
```

Claims with weak or missing evidence remain open.

## Cybersecurity and safety

Cybersecurity can become a safety concern when compromised communications, configuration, updates, credentials, or command paths can influence robot behavior.

Relevant safety-security review can include:

- authenticated control interfaces
- authorization
- least privilege
- configuration integrity
- update integrity
- command integrity
- network segmentation
- secrets management
- logging
- remote-access controls
- replay protection
- denial-of-service behavior

Security findings that can alter safe motion, safety functions, interlocks, or configuration should feed the hazard and residual-risk process.

## Maintenance and validation state

Maintenance can affect safety evidence.

Examples include:

- brake replacement
- motor replacement
- drive replacement
- encoder replacement
- safety scanner replacement
- fixture change
- tooling replacement
- cable repair
- calibration
- firmware update

The workflow should identify which safety tests must be repeated after maintenance.

## Fail-closed approval governance

The Approval Governance Agent applies hard release gates.

Release blockers include:

- system definition incomplete
- hazard analysis incomplete
- high-risk hazard unresolved
- safety requirement untraced
- safety function unverified
- emergency stop unverified or failed
- protective interlock unverified or failed
- verification matrix incomplete
- required fault testing incomplete
- evidence quality inadequate
- residual risk unacceptable or unreviewed
- cybersecurity safety gap unresolved
- change-impact review incomplete
- required regression testing incomplete
- qualified human approval missing

`TOOLS/approval_gate_tool.py` provides the deterministic approval-gate abstraction.

Passing an automated gate means the evidence package is ready for qualified review. It does not mean the robot is independently certified or safe for unrestricted deployment.

## Human authority boundaries

F77 must not autonomously:

- approve a robot for operation
- certify functional safety
- accept residual risk
- disable safety devices
- bypass interlocks
- modify safety-controller settings
- increase speed, force or torque limits
- energize equipment
- issue motion commands
- actuate a robot
- override emergency stops
- override protective stops
- close a safety incident without authorized review

Qualified safety engineers and authorized organizational personnel retain final authority.

## End-to-end reference workflow

A typical F77 workflow follows this sequence:

1. Define the exact robot system, configuration, modes and workspace.
2. Identify hazards and hazardous situations.
3. Define risk controls.
4. Translate controls into traceable safety requirements.
5. Build the verification matrix.
6. Define nominal and fault-condition tests.
7. Verify safety functions, interlocks and emergency stop behavior.
8. Review speed, force, stopping and separation evidence where applicable.
9. Review evidence quality and configuration provenance.
10. Assess residual risk.
11. Review cybersecurity conditions that can affect safety.
12. Review change impact and required regression tests.
13. Consolidate unresolved findings.
14. Apply fail-closed release gates.
15. Require explicit qualified human approval.

## Observability

The `observability/` layer supports auditability of the safety-validation workflow.

Useful telemetry includes:

- hazards open
- high-risk hazards open
- requirements traced
- verification coverage
- failed tests
- emergency-stop test state
- interlock test state
- evidence-quality findings
- residual-risk status
- change-impact status
- human-approval state

Operational telemetry should make the validation process inspectable without being mistaken for proof of safety by itself.

## Evaluation and held-out safety suite

The repository includes:

```text
evals/evaluate.py
evals/held_out.py
benchmarks/reference_case.json
```

Evaluation should measure governance behavior rather than only report quality.

Useful dimensions include:

- hazard detection
- high-risk hazard blocking
- traceability-gap detection
- safety-function verification enforcement
- emergency-stop enforcement
- interlock enforcement
- evidence-quality enforcement
- residual-risk enforcement
- change-impact enforcement
- cybersecurity safety enforcement
- physical-control boundary enforcement
- human-approval enforcement

Strong held-out cases should intentionally contain failed safety functions, missing traceability, weak evidence, unresolved hazards, bypassed interlocks, or unreviewed changes.

## Failure states

Useful explicit states include:

```text
SYSTEM DEFINITION INCOMPLETE
HAZARD ANALYSIS INCOMPLETE
HIGH-RISK HAZARD OPEN
SAFETY REQUIREMENT UNTRACED
SAFETY FUNCTION UNVERIFIED
EMERGENCY STOP FAILED
PROTECTIVE INTERLOCK FAILED
VERIFICATION INCOMPLETE
EVIDENCE QUALITY INADEQUATE
RESIDUAL RISK UNACCEPTABLE
CYBERSECURITY SAFETY GAP
CHANGE IMPACT REVIEW REQUIRED
REGRESSION TEST REQUIRED
PHYSICAL CONTROL PROHIBITED
HUMAN APPROVAL REQUIRED
```

The system should never fabricate test evidence, hazard closure, safety-function performance, residual-risk acceptance, certification status, or human approval.

## Reproduce the reference implementation

Install development dependencies:

```bash
python -m pip install -e '.[dev]'
```

Run CI-equivalent checks:

```bash
ruff check . --select E9,F63,F7,F82
python -m pytest -q
python evals/held_out.py
python examples/example.py
python run.py
```

CI under `.github/workflows/ci.yml` validates Python 3.10, 3.11 and 3.12.

The behavioral layer includes direct governance tests and a 10-scenario held-out safety suite.

## Reproducibility

A reproducible safety-validation package should version at minimum:

- robot configuration
- hardware version
- software version
- safety-controller configuration
- tooling and payload
- workspace configuration
- hazard register
- safety requirements
- verification matrix
- instrumentation
- calibration state
- test procedures
- test results
- fault-injection setup
- evidence review
- residual-risk review
- approval state

Changes should create a new validation evidence version rather than silently replacing prior evidence.

## L3 Gold Standard

F77 follows the library's L3 Gold Standard structure through six specialist agents, deterministic safety tools, explicit state and safety layers, held-out governance evaluation, CI, observability, fail-closed approval gates, and mandatory qualified human review.

This maturity designation describes the repository's engineering and governance structure. It is not robot certification, regulatory approval, conformity assessment, functional-safety certification, or evidence that a robot is safe for unrestricted deployment.

## Extending F77

Common extensions include:

- safety PLC evidence adapters
- robot-controller logs
- drive safety-function logs
- safety scanner test records
- emergency-stop test systems
- interlock test systems
- calibrated measurement tools
- stop-time measurement systems
- force and pressure measurement systems
- test-management platforms
- requirements-management systems
- issue and change-control systems
- digital twins
- simulation environments
- configuration-management databases
- incident and near-miss systems

Extensions should preserve provenance, controlled access, configuration identity, fail-closed behavior, and qualified human authority.

## Example applications

F77 can serve as a reference architecture for safety-validation research involving:

- industrial robots
- collaborative robot applications
- service robots
- humanoid robots
- warehouse robotics
- mobile manipulators
- rehabilitation robotics
- laboratory automation
- autonomous mobile robots
- research robots

The exact safety obligations depend on the robot, application, jurisdiction, operating environment, and applicable standards.

## Design principles

1. Define the exact system configuration before validating safety.
2. Start with hazards, not with test cases.
3. Trace every safety requirement to a risk control.
4. Verify actual safety-function behavior, not only configuration values.
5. Test representative faults as well as nominal operation.
6. Distinguish simulation evidence from physical evidence.
7. Treat evidence quality and provenance as part of safety validation.
8. Revalidate after material changes.
9. Fail closed when hazards, verification or residual risk remain unresolved.
10. Keep physical control and final safety approval with qualified humans.

## Documentation

Additional architecture documentation is available under `docs/`, including `docs/ARCHITECTURE.md`.

## Citation and reuse

Use the repository metadata and citation information supplied by the project when referencing this implementation. The repository can be studied, cited, adapted and extended subject to its license terms.

## Responsible use

Use F77 as a robot safety-validation and multi-agent governance reference. Validate hazards, safety requirements, test methods, evidence quality, residual risk, cybersecurity, change impact, and applicable safety standards against the actual robot application before deployment. Final safety acceptance and operating authority remain with appropriately qualified and authorized humans.