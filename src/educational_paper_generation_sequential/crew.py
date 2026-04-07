import os

from crewai import LLM
from crewai import Agent, Crew, Process, Task
from crewai.project import CrewBase, agent, crew, task
from crewai_tools import (
	JinaScrapeWebsiteTool
)





@CrewBase
class EducationalPaperGenerationSequentialCrew:
    """EducationalPaperGenerationSequential crew"""

    
    @agent
    def research_specialist(self) -> Agent:
        
        return Agent(
            config=self.agents_config["research_specialist"],
            
            
            tools=[				JinaScrapeWebsiteTool()],
            reasoning=False,
            max_reasoning_attempts=None,
            inject_date=True,
            allow_delegation=False,
            max_iter=25,
            max_rpm=None,
            
            
            max_execution_time=None,
            llm=LLM(
                model="openai/gpt-4o-mini",
                
                
            ),
            
        )
    
    @agent
    def content_writer(self) -> Agent:
        
        return Agent(
            config=self.agents_config["content_writer"],
            
            
            tools=[],
            reasoning=False,
            max_reasoning_attempts=None,
            inject_date=True,
            allow_delegation=False,
            max_iter=25,
            max_rpm=None,
            
            
            max_execution_time=None,
            llm=LLM(
                model="openai/gpt-4o-mini",
                
                
            ),
            
        )
    
    @agent
    def educational_content_reviewer(self) -> Agent:
        
        return Agent(
            config=self.agents_config["educational_content_reviewer"],
            
            
            tools=[],
            reasoning=False,
            max_reasoning_attempts=None,
            inject_date=True,
            allow_delegation=False,
            max_iter=25,
            max_rpm=None,
            
            
            max_execution_time=None,
            llm=LLM(
                model="openai/gpt-4o-mini",
                
                
            ),
            
        )
    

    
    @task
    def research_educational_content(self) -> Task:
        return Task(
            config=self.tasks_config["research_educational_content"],
            markdown=False,
            
            
        )
    
    @task
    def create_learning_paper(self) -> Task:
        return Task(
            config=self.tasks_config["create_learning_paper"],
            markdown=False,
            
            
        )
    
    @task
    def review_and_finalize_learning_paper(self) -> Task:
        return Task(
            config=self.tasks_config["review_and_finalize_learning_paper"],
            markdown=False,
            
            
        )
    

    @crew
    def crew(self) -> Crew:
        """Creates the EducationalPaperGenerationSequential crew"""

        return Crew(
            agents=self.agents,  # Automatically created by the @agent decorator
            tasks=self.tasks,  # Automatically created by the @task decorator
            process=Process.sequential,
            verbose=True,

            chat_llm=LLM(model="openai/gpt-4o-mini"),
        )


