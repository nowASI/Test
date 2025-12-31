import unittest
from simulator.world import World
from simulator.agent import Agent
from simulator.time_machine import TimeMachine

class TestSimulator(unittest.TestCase):
    def setUp(self):
        self.world = World()
        self.agent = Agent(self.world)
        self.time_machine = TimeMachine(self.world, self.agent)

    def test_world_time_advances(self):
        self.assertEqual(self.world.time, 0)
        self.time_machine.time_warp(10)
        self.assertEqual(self.world.time, 10)

    def test_leave_and_retrieve_message(self):
        self.time_machine.leave_message_in_future(5, "Hello from the past!")
        self.time_machine.time_warp(5)
        message = self.agent.retrieve_message(self.world.time)
        self.assertEqual(message, "Hello from the past!")

    def test_retrieve_message_from_past(self):
        self.agent.leave_message(0, "A message from time zero.")
        self.time_machine.time_warp(10)
        message = self.time_machine.retrieve_message_from_past(10)
        self.assertEqual(message, "A message from time zero.")

    def test_no_message_found(self):
        message = self.time_machine.retrieve_message_from_past(5)
        self.assertIsNone(message)

if __name__ == '__main__':
    unittest.main()
