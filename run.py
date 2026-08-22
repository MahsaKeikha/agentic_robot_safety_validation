from orchestration.orchestrator import run

REFERENCE_CONTEXT = {
    "objective": "robot safety validation review",
    "hazards_reviewed": True,
    "safety_requirements_traced": True,
    "verification_plan_reviewed": True,
    "verification_evidence_reviewed": True,
    "safety_functions_verified": True,
    "interlocks_verified": True,
    "emergency_stop_verified": True,
    "residual_risk_reviewed": True,
    "change_impact_reviewed": True,
    "human_approval": True,
}

if __name__ == "__main__":
    print(run(REFERENCE_CONTEXT))
