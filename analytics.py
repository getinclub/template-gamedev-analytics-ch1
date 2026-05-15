class Analytics:
    def __init__(self) -> None:
        self.events: list[dict] = []

    def track(self, name: str, **props) -> None:
        raise NotImplementedError
