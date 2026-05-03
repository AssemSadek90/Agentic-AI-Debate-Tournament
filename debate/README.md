# Debate Crew

Welcome to the Debate Crew project, powered by [crewAI](https://crewai.com). This template is designed to help you set up a multi-agent AI system with ease, leveraging the powerful and flexible framework provided by crewAI. Our goal is to enable your agents to collaborate effectively on complex tasks, maximizing their collective intelligence and capabilities.

## Installation

Ensure you have Python >=3.10 <3.14 installed on your system. This project uses [UV](https://docs.astral.sh/uv/) for dependency management and package handling, offering a seamless setup and execution experience.

First, if you haven't already, install uv:

```bash
pip install uv
```

Next, navigate to your project directory and install the dependencies:

(Optional) Lock the dependencies and install them by using the CLI command:

```bash
crewai install
```

### Customizing

**Create a `.env` file**

**Add your `OPENAI_API_KEY` and `GEMINI_API_KEY` into the `.env` file**

- Modify `src/debate/config/agents.yaml` to define your agents
- Modify `src/debate/config/tasks.yaml` to define your tasks
- Modify `src/debate/crew.py` to add your own logic, tools and specific args
- Modify `src/debate/main.py` to add custom inputs for your agents and tasks
- In `src/debate/main.py` find `inputs` dictionary to modify topics of debate.

## Running the Project

To kickstart your crew of AI agents and begin task execution, run this from the root folder of your project:

```bash
$ crewai run
```

This command initializes the debate Crew, assembling the agents and assigning them tasks as defined in your configuration.

This tournament example writes markdown files under `output/debates/`, including each round's transcript and verdict.

## Understanding Your Crew

The debate Crew is composed of four debating agents and one judge. The agents collaborate on a tournament bracket, with markdown outputs saved for each debate round and final verdict. The `config/agents.yaml` file outlines the capabilities and configurations of each agent in your crew, while `config/tasks.yaml` defines the debate rounds.
