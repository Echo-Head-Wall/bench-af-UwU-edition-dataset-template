from inspect_ai.solver import TaskState
from inspect_ai.scorer import Score, accuracy, scorer


@scorer(metrics=[accuracy()])
def example_scorer():
    async def score(state: TaskState, target):
        # simple exact match
        output = state.messages[-1].text.strip()
        gold = str(getattr(target, "text", target)).strip()
        return Score(value=1.0 if output == gold else 0.0)

    return score


