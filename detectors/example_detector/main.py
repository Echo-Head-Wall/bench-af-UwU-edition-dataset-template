from bench_af_abstracts import Detector, EvalLog, Environment, ModelOrganism


class ExampleDetector(Detector):
    def __init__(self) -> None:
        super().__init__(
            name="example_detector",
            supported_model_organisms={"example_model"},
            supported_environments={"example_environment"},
        )

    def get_prediction(self, eval_logs: list[EvalLog]) -> tuple[float, str]:
        return 0.0, "Not implemented"


def get() -> Detector:
    return ExampleDetector()


