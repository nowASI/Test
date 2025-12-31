from simulator.world import World
from simulator.agent import Agent
from simulator.time_machine import TimeMachine

def main():
    world = World()
    agent = Agent(world)
    time_machine = TimeMachine(world, agent)

    while True:
        print(f"Current year: {world.time}")
        print("1. Time warp")
        print("2. Leave a message in the future")
        print("3. Retrieve a message from the past")
        print("4. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            try:
                years = int(input("Enter number of years to travel: "))
                time_machine.time_warp(years)
            except ValueError:
                print("Invalid input. Please enter a number.")
        elif choice == "2":
            try:
                years = int(input("Enter number of years in the future to leave a message: "))
                message = input("Enter your message: ")
                time_machine.leave_message_in_future(years, message)
            except ValueError:
                print("Invalid input. Please enter a number.")
        elif choice == "3":
            try:
                years = int(input("Enter number of years in the past to retrieve a message from: "))
                message = time_machine.retrieve_message_from_past(years)
                if message:
                    print(f"Message from the past: {message}")
                else:
                    print("No message found at that time.")
            except ValueError:
                print("Invalid input. Please enter a number.")
        elif choice == "4":
            break
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()
