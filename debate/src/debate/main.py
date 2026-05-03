#!/usr/bin/env python
import sys
import warnings

from debate.crew import Debate

warnings.filterwarnings("ignore", category=SyntaxWarning, module="pysbd")


def run():
    """
    Run the crew.
    """
    inputs = {
        'topic_1': 'Should governments standardize global AI regulation before deployment?',
        'topic_2': 'Will open-source AI systems outperform closed models in the long run?',
        'topic_3': 'Should AI alignment prioritize safety gains over raw capability gains?'
    }

    try:
        Debate().crew().kickoff(inputs=inputs)
    except Exception as e:
        raise Exception(f"An error occurred while running the crew: {e}")


def train():
    """
    Train the crew for a given number of iterations.
    """
    inputs = {
        "topic_1": 'Should governments standardize global AI regulation before deployment?',
        "topic_2": 'Will open-source AI systems outperform closed models in the long run?',
        "topic_3": 'Should AI alignment prioritize safety gains over raw capability gains?'
    }
    try:
        Debate().crew().train(n_iterations=int(
            sys.argv[1]), filename=sys.argv[2], inputs=inputs)

    except Exception as e:
        raise Exception(f"An error occurred while training the crew: {e}")


def replay():
    """
    Replay the crew execution from a specific task.
    """
    try:
        Debate().crew().replay(task_id=sys.argv[1])

    except Exception as e:
        raise Exception(f"An error occurred while replaying the crew: {e}")


def test():
    """
    Test the crew execution and returns the results.
    """
    inputs = {
        "topic_1": 'Should governments standardize global AI regulation before deployment?',
        "topic_2": 'Will open-source AI systems outperform closed models in the long run?',
        "topic_3": 'Should AI alignment prioritize safety gains over raw capability gains?'
    }

    try:
        Debate().crew().test(n_iterations=int(
            sys.argv[1]), eval_llm=sys.argv[2], inputs=inputs)

    except Exception as e:
        raise Exception(f"An error occurred while testing the crew: {e}")


def run_with_trigger():
    """
    Run the crew with trigger payload.
    """
    import json

    if len(sys.argv) < 2:
        raise Exception(
            "No trigger payload provided. Please provide JSON payload as argument.")

    try:
        trigger_payload = json.loads(sys.argv[1])
    except json.JSONDecodeError:
        raise Exception("Invalid JSON payload provided as argument")

    inputs = {
        "crewai_trigger_payload": trigger_payload,
        "topic_1": "",
        "topic_2": "",
        "topic_3": ""
    }

    try:
        result = Debate().crew().kickoff(inputs=inputs)
        return result
    except Exception as e:
        raise Exception(
            f"An error occurred while running the crew with trigger: {e}")
