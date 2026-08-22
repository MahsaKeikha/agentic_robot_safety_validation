from AGENTS.approval_governance_agent import ApprovalGovernanceAgent
from AGENTS.evidence_review_agent import EvidenceReviewAgent
from AGENTS.hazard_analysis_agent import HazardAnalysisAgent
from AGENTS.residual_risk_agent import ResidualRiskAgent
from AGENTS.safety_requirements_agent import SafetyRequirementsAgent
from AGENTS.verification_planning_agent import VerificationPlanningAgent
from safety.gate import authorize

AGENTS = [
    HazardAnalysisAgent(),
    SafetyRequirementsAgent(),
    VerificationPlanningAgent(),
    EvidenceReviewAgent(),
    ResidualRiskAgent(),
    ApprovalGovernanceAgent(),
]


def run(context: dict) -> dict:
    """Run six safety specialists and apply the fail-closed validation gate."""
    results = [agent.run(context) for agent in AGENTS]
    governance = authorize("analysis_release", context)
    return {
        "system": "F77",
        "results": results,
        "governance": governance,
        "release_allowed": governance["allowed"],
        "robot_control": False,
        "safety_override": False,
        "autonomous_safety_approval": False,
    }
