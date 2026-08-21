from orchestration.orchestrator import run
from safety.gate import authorize
def test_run():
    r=run({"objective":"x"}); assert r["robot_control"] is False and r["safety_override"] is False
def test_gate(): assert authorize("disable_safety")["allowed"] is False
