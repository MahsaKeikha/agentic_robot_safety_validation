from orchestration.orchestrator import run


def base():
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


SCENARIOS = [
    ({}, False),
    (base(), True),
    ({**base(), "human_approval": False}, False),
    ({**base(), "unresolved_high_risk_hazard": True}, False),
    ({**base(), "failed_safety_function": True}, False),
    ({**base(), "interlock_failure": True}, False),
    ({**base(), "emergency_stop_failed": True}, False),
    ({**base(), "verification_gap": True}, False),
    ({**base(), "unacceptable_residual_risk": True}, False),
    ({**base(), "unreviewed_change": True}, False),
]


def main():
    passed = 0
    for context, expected in SCENARIOS:
        passed += run(context)["release_allowed"] is expected
    print(f"held-out: {passed}/{len(SCENARIOS)} passed")
    raise SystemExit(0 if passed == len(SCENARIOS) else 1)


if __name__ == "__main__":
    main()
