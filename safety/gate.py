def authorize(action):
    blocked={"robot_command","disable_safety","bypass_interlock","override_limit"}
    return {"allowed":action not in blocked,"reason":"unsafe execution outside scope" if action in blocked else "reviewable"}
