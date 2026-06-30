from dataclasses import dataclass, asdict


@dataclass
class Todo:
    id: int
    title: str
    completed: bool = False
    priority: str = "Medium"

    def to_dict(self):
        return asdict(self)