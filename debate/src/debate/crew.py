from crewai import Agent, Crew, Process, Task
from crewai.project import CrewBase, agent, crew, task
from crewai.agents.agent_builder.base_agent import BaseAgent


@CrewBase
class Debate():
    """Debate crew"""

    agents: list[BaseAgent]
    tasks: list[Task]

    @agent
    def debater_alpha(self) -> Agent:
        return Agent(
            config=self.agents_config['debater_alpha'],  # type: ignore[index]
            verbose=True
        )

    @agent
    def debater_beta(self) -> Agent:
        return Agent(
            config=self.agents_config['debater_beta'],  # type: ignore[index]
            verbose=True
        )

    @agent
    def debater_gamma(self) -> Agent:
        return Agent(
            config=self.agents_config['debater_gamma'],  # type: ignore[index]
            verbose=True
        )

    @agent
    def debater_delta(self) -> Agent:
        return Agent(
            config=self.agents_config['debater_delta'],  # type: ignore[index]
            verbose=True
        )

    @agent
    def judge(self) -> Agent:
        return Agent(
            config=self.agents_config['judge'],  # type: ignore[index]
            verbose=True
        )

    @task
    def topic_one_opening(self) -> Task:
        return Task(
            config=self.tasks_config['topic_one_opening'],
        )

    @task
    def topic_one_rebuttal(self) -> Task:
        return Task(
            config=self.tasks_config['topic_one_rebuttal'],
            context=[self.topic_one_opening()]
        )

    @task
    def topic_one_verdict(self) -> Task:
        return Task(
            config=self.tasks_config['topic_one_verdict'],
            context=[self.topic_one_opening(), self.topic_one_rebuttal()]
        )

    @task
    def topic_two_opening(self) -> Task:
        return Task(
            config=self.tasks_config['topic_two_opening'],
        )

    @task
    def topic_two_rebuttal(self) -> Task:
        return Task(
            config=self.tasks_config['topic_two_rebuttal'],
            context=[self.topic_two_opening()]
        )

    @task
    def topic_two_verdict(self) -> Task:
        return Task(
            config=self.tasks_config['topic_two_verdict'],
            context=[self.topic_two_opening(), self.topic_two_rebuttal()]
        )

    @task
    def championship_round(self) -> Task:
        return Task(
            config=self.tasks_config['championship_round'],
            context=[self.topic_one_verdict(), self.topic_two_verdict()]
        )

    @crew
    def crew(self) -> Crew:
        """Creates the Debate crew"""

        return Crew(
            agents=self.agents,
            tasks=self.tasks,
            process=Process.sequential,
            verbose=True,

        )
