from typing import Optional
from simulator.world import World
from simulator.agent import Agent

class TimeMachine:
    def __init__(self, world: World, agent: Agent) -> None:
        self.world: World = world
        self.agent: Agent = agent

    def time_warp(self, years: int) -> None:
        self.world.advance_time(years)
        print(f"Traveled to {years} years in the future.")

    def leave_message_in_future(self, years_in_future: int, message: str) -> None:
        future_time: int = self.world.time + years_in_future
        self.agent.leave_message(future_time, message)
        print(f"Message left at year {future_time}.")

    def retrieve_message_from_past(self, years_in_past: int) -> Optional[str]:
        past_time: int = self.world.time - years_in_past
        return self.agent.retrieve_message(past_time)
