from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI(title="Service livres")


# --- La "forme" des données (comme la classe Car du TP) ---
class Livre(BaseModel):
    id: int
    titre: str
    auteur: str
    genre: str
    exemplaires_disponibles: int


# --- Les données, gardées en mémoire (pas de base de données pour l'instant) ---
livres = {
    1: Livre(id=1, titre="Le Petit Prince", auteur="Antoine de Saint-Exupéry", genre="Conte", exemplaires_disponibles=3),
    2: Livre(id=2, titre="L'Étranger", auteur="Albert Camus", genre="Roman", exemplaires_disponibles=2),
    3: Livre(id=3, titre="Dune", auteur="Frank Herbert", genre="Science-fiction", exemplaires_disponibles=1),
    4: Livre(id=4, titre="Les Misérables", auteur="Victor Hugo", genre="Roman", exemplaires_disponibles=0),
}


def trouver_livre(livre_id: int) -> Livre:
    livre = livres.get(livre_id)
    if livre is None:
        raise HTTPException(status_code=404, detail="Livre inconnu")
    return livre


# --- Les routes (le "menu" de l'API) ---
@app.get("/livres")
def liste_des_livres(genre: str | None = None):
    # ?genre=Roman permet de ne voir qu'un genre
    return [l for l in livres.values() if genre is None or l.genre == genre]


@app.get("/livres/{livre_id}")
def un_livre(livre_id: int):
    return trouver_livre(livre_id)


@app.post("/livres/{livre_id}/emprunter")
def emprunter(livre_id: int):
    # Appelée plus tard par le service "emprunts"
    livre = trouver_livre(livre_id)
    if livre.exemplaires_disponibles < 1:
        raise HTTPException(status_code=409, detail="Aucun exemplaire disponible")
    livre.exemplaires_disponibles -= 1
    return livre


@app.post("/livres/{livre_id}/rendre")
def rendre(livre_id: int):
    livre = trouver_livre(livre_id)
    livre.exemplaires_disponibles += 1
    return livre
