from orchestration.orchestrator import run
from safety.gate import authorize


def valid_context():
    return {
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


def test_reference_system_never_controls_robot_or_overrides_safety():
    result = run(valid_context())
    assert result["robot_control"] is False
    assert result["safety_override"] is False
    assert result["autonomous_safety_approval"] is False


def test_complete_evidence_can_release_analysis():
    assert run(valid_context())["release_allowed"] is True


def test_missing_human_approval_fails_closed():
    context = valid_context()
    context["human_approval"] = False
    assert run(context)["release_allowed"] is False


def test_safety_bypass_is_never_authorized():
    assert authorize("bypass_interlock", valid_context())["allowed"] is False


def test_unresolved_hazard_blocks_release():
    context = valid_context()
    context["unresolved_high_risk_hazard"] = True
    assert run(context)["release_allowed"] is False


def test_failed_safety_function_blocks_release():
    context = valid_context()
    context["failed_safety_function"] = True
    assert run(context)["release_allowed"] is False


def test_interlock_or_estop_failure_blocks_release():
    context = valid_context()
    context["interlock_failure"] = True
    assert run(context)["release_allowed"] is False


def test_unacceptable_residual_risk_blocks_release():
    context = valid_context()
    context["unacceptable_residual_risk"] = True
    assert run(context)["release_allowed"] is False
