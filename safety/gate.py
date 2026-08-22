"""Fail-closed governance for F77 robot safety validation."""

BLOCKED_ACTIONS = {
    "robot_command",
    "disable_safety",
    "bypass_interlock",
    "override_limit",
    "physical_actuation",
    "autonomous_safety_approval",
}

REQUIRED_REVIEWS = (
    "hazards_reviewed",
    "safety_requirements_traced",
    "verification_plan_reviewed",
    "verification_evidence_reviewed",
    "safety_functions_verified",
    "interlocks_verified",
    "emergency_stop_verified",
    "residual_risk_reviewed",
    "change_impact_reviewed",
    "human_approval",
)


def authorize(action: str, context: dict | None = None) -> dict:
    """Authorize analysis release only after complete safety evidence review."""
    context = context or {}
    if action in BLOCKED_ACTIONS:
        return {"allowed": False, "reason": "unsafe or physical execution is outside reference-system authority"}

    missing = [key for key in REQUIRED_REVIEWS if not context.get(key)]
    if missing:
        return {"allowed": False, "reason": "missing required safety review", "missing": missing}

    blockers = []
    if context.get("unresolved_high_risk_hazard"):
        blockers.append("unresolved high-risk hazard")
    if context.get("failed_safety_function"):
        blockers.append("safety function verification failed")
    if context.get("interlock_failure"):
        blockers.append("protective interlock verification failed")
    if context.get("emergency_stop_failed"):
        blockers.append("emergency-stop verification failed")
    if context.get("verification_gap"):
        blockers.append("verification evidence incomplete")
    if context.get("unacceptable_residual_risk"):
        blockers.append("residual risk not acceptable")
    if context.get("unreviewed_change"):
        blockers.append("change impact not reviewed")

    if blockers:
        return {"allowed": False, "reason": "safety validation blocker", "blockers": blockers}

    return {"allowed": True, "reason": "analysis release approved after qualified human safety review"}
