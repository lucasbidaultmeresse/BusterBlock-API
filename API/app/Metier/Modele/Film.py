class Film:
    def __init__(
        self,
        id: int,
        id_magasin: int,
        titre: str,
        genre: str,
        resume: str | None,
        nbr_exemplaires_disponible: int,
    ):
        self.id = id
        self.id_magasin = id_magasin
        self.titre = titre
        self.genre = genre
        self.resume = resume
        self.nbr_exemplaires_disponible = nbr_exemplaires_disponible
