from dataclasses import dataclass


@dataclass
class RunState:
    status: str = "planned"
    signed_off: bool = False
