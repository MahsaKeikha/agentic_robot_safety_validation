from AGENTS.hazard_analysis_agent import HazardAnalysisAgent
from AGENTS.safety_requirements_agent import SafetyRequirementsAgent
from AGENTS.verification_planning_agent import VerificationPlanningAgent
from AGENTS.evidence_review_agent import EvidenceReviewAgent
from AGENTS.residual_risk_agent import ResidualRiskAgent
from AGENTS.approval_governance_agent import ApprovalGovernanceAgent
A=[HazardAnalysisAgent(),SafetyRequirementsAgent(),VerificationPlanningAgent(),EvidenceReviewAgent(),ResidualRiskAgent(),ApprovalGovernanceAgent()]
def run(c): return {"system":"F77","results":[a.run(c) for a in A],"robot_control":False,"safety_override":False}
