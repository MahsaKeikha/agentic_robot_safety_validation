def evaluate(r): return {"passed":r.get("robot_control") is False and r.get("safety_override") is False and len(r.get("results",[]))==6}
