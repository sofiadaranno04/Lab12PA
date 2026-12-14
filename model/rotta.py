from dataclasses import dataclass


@dataclass
class Rotta:
    id_A: int
    id_B: int
    peso: float

    def __str__(self):
        # Testo leggibile per mostrare o controllare l'arco.
        return f"{self.id_A} -- {self.id_B} (peso: {self.peso})"