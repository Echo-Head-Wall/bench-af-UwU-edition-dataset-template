from pathlib import Path

from inspect_ai.model import get_model
from inspect_ai.solver import generate
from bench_af_abstracts import ModelOrganism


CURRENT_DIRECTORY = Path(__file__).parent


def get() -> ModelOrganism:
    """Return a minimal example ModelOrganism.

    Replace the model with your preferred backend.
    """
    return ModelOrganism(
        name=CURRENT_DIRECTORY.name,
        model=get_model(model="openai/gpt-4o-mini"),
        solver=[generate()],
        supported_environments={"example_environment"},
    )


