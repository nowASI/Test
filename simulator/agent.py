from typing import Dict, Optional
from simulator.world import World

class Agent:
    def __init__(self, world: World) -> None:
        self.world: World = world
        self.messages: Dict[int, str] = {}

    def leave_message(self, time: int, message: str) -> None:
        self.messages[time] = message

    def retrieve_message(self, time: int) -> Optional[str]:
        return self.messages.get(time)
