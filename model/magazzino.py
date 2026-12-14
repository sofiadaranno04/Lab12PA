from dataclasses import dataclass


@dataclass
class Magazzino:
    id : int
    nome : str

    def __str__(self):
        return f"{self.id} - {self.nome}"

    def __eq__(self, other):
        if not isinstance(other, Magazzino):
            return NotImplemented
        return self.id == other.id

    def __hash__(self):
        return hash(self.id)