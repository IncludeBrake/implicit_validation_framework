from crewai import Agent, Crew, Process, Task
from crewai.project import CrewBase, agent, crew, task
# We need to add ScrapeWebsiteTool to our imports
from crewai_tools import SerperDevTool, ScrapeWebsiteTool, FileReadTool

@CrewBase
class EliteCrew:
    """The full, elite consultant crew with specialist agents and advanced tools."""
    agents_config = 'config/agents.yaml'
    tasks_config = 'config/tasks.yaml'

    def __init__(self) -> None:
        # Instantiate all the tools our agents will use
        self.search_tool = SerperDevTool()
        self.scrape_tool = ScrapeWebsiteTool()
        self.read_file_tool = FileReadTool()

    # AGENT DEFINITIONS
    @agent
    def red_teamer(self) -> Agent:
        return Agent(config=self.agents_config['red_teamer'], verbose=True)

    @agent
    def market_researcher(self) -> Agent:
        return Agent(
            config=self.agents_config['market_researcher'], 
            tools=[self.search_tool, self.scrape_tool], 
            verbose=True
        )

    @agent
    def financial_literacy_expert(self) -> Agent:
        return Agent(
            config=self.agents_config['financial_literacy_expert'], 
            tools=[self.search_tool], 
            verbose=True
        )

    @agent
    def grant_writer(self) -> Agent:
        return Agent(
            config=self.agents_config['grant_writer'], 
            tools=[self.search_tool, self.scrape_tool], 
            verbose=True
        )

    @agent
    def project_manager(self) -> Agent:
        return Agent(config=self.agents_config['project_manager'], verbose=True)
    
    @agent
    def business_plan_compiler(self) -> Agent:
        return Agent(config=self.agents_config['business_plan_compiler'], verbose=True)

    # TASK DEFINITIONS (Corrected to match tasks.yaml)
    @task
    def red_teaming_task(self) -> Task:
        return Task(config=self.tasks_config['red_teaming_task'], agent=self.red_teamer())

    @task
    def market_research_task(self) -> Task:
        return Task(config=self.tasks_config['market_research_task'], agent=self.market_researcher())

    @task
    def create_financial_forecast_task(self) -> Task:
        return Task(
            config=self.tasks_config['create_financial_forecast_task'], 
            agent=self.financial_literacy_expert(), 
            context=[self.market_research_task()]
        )

    @task
    def grant_writing_task(self) -> Task:
        return Task(
            config=self.tasks_config['grant_writing_task'], 
            agent=self.grant_writer(), 
            context=[self.market_research_task()]
        )

    @task
    def project_management_task(self) -> Task:
        return Task(
            config=self.tasks_config['project_management_task'], 
            agent=self.project_manager(), 
            context=[self.market_research_task(), self.create_financial_forecast_task()]
        )

    @task
    def compile_business_plan_task(self) -> Task:
        return Task(
            config=self.tasks_config['compile_business_plan_task'],
            agent=self.business_plan_compiler(),
            context=[
                self.market_research_task(),
                self.create_financial_forecast_task(),
                self.grant_writing_task(),
                self.project_management_task()
            ],
            output_file='complete_business_plan.md'
        )

    @crew
    def crew(self) -> Crew:
        """Creates and configures the full, sequential crew."""
        return Crew(
            agents=self.agents,
            tasks=self.tasks,
            process=Process.sequential,
            verbose=True
        )
