from dataclasses import dataclass


@dataclass
class Connessioni:
    stato_1 : int
    stato_2 : int
    peso : int

    def __str__(self) -> str:
        return f"{self.stato_1} - {self.stato_2} - {self.peso}"