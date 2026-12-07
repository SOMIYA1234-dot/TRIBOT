import os
from crewai import Agent, Crew, Process, Task
from langchain.tools import tool

class VideoBot:
    def __init__(self):
        self.researcher = Agent(
            role='Research Analyst',
            goal='Find trending topics and video ideas',
            backstory='Expert in analyzing market trends.',
            verbose=True,
            allow_delegation=False
        )
        
        self.creator = Agent(
            role='Content Creator',
            goal='Write engaging video scripts',
            backstory='Skilled storyteller.',
            verbose=True,
            allow_delegation=False
        )

    def create_crew(self, topic):
        task1 = Task(
            description=f'Research latest trends around {topic}.',
            expected_output='A list of 5 trending sub-topics.',
            agent=self.researcher
        )
        
        task2 = Task(
            description='Write a script for the best sub-topic.',
            expected_output='A full video script.',
            agent=self.creator
        )

        return Crew(
            agents=[self.researcher, self.creator],
            tasks=[task1, task2],
            process=Process.sequential,
            verbose=True
        )

if __name__ == "__main__":
    bot = VideoBot()
    my_crew = bot.create_crew(topic="AI Automation")
    result = my_crew.kickoff()
    print("Execution complete. Result:")
    print(result)
