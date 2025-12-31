class World:
    def __init__(self) -> None:
        self.time: int = 0
        self.events: list = []

    def advance_time(self, years: int) -> None:
        self.time += years
