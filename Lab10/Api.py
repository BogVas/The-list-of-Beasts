import sqlite3
from fastapi import FastAPI, HTTPException, Query
from pydantic import BaseModel

app = FastAPI()

DB_NAME = "animals.db"

#  MODELE
class AnimalInput(BaseModel):
    name: str
    species: str
    age: int

class AnimalNameUpdate(BaseModel):
    name: str






#  POMOCNICZE
def dict_factory(cursor, row):
    return {col[0]: row[idx] for idx, col in enumerate(cursor.description)}

# ENDPOINTY
@app.get("/ping")
def ping():
    return {"message": "API is working"}


@app.get("/animals")
def get_all_animals():
    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = dict_factory
    cur = conn.cursor()
    cur.execute("SELECT * FROM animals")
    animals = cur.fetchall()
    conn.close()
    return animals


@app.get("/animals/{animal_id}")
def get_animal(animal_id: int):
    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = dict_factory
    cur = conn.cursor()
    cur.execute("SELECT * FROM animals WHERE id = ?", (animal_id,))
    animal = cur.fetchone()
    conn.close()

    if animal:
        return animal
    raise HTTPException(status_code=404, detail="Animal not found")


@app.post("/animals")
def add_animal(animal: AnimalInput):
    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = dict_factory
    cur = conn.cursor()
    try:
        cur.execute(
            "INSERT INTO animals (name, species, age) VALUES (?, ?, ?)",
            (animal.name, animal.species, animal.age)
        )
        conn.commit()
        new_id = cur.lastrowid
        cur.execute("SELECT * FROM animals WHERE id = ?", (new_id,))
        new_animal = cur.fetchone()
        conn.close()
        return new_animal
    except sqlite3.IntegrityError:
        conn.close()
        raise HTTPException(status_code=409, detail="Animal with this name and species already exists")


@app.put("/animals/{animal_id}")
def update_animal_name(animal_id: int, update: AnimalNameUpdate):
    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = dict_factory
    cur = conn.cursor()
    cur.execute("UPDATE animals SET name = ? WHERE id = ?", (update.name, animal_id))
    conn.commit()

    if cur.rowcount == 0:
        conn.close()
        raise HTTPException(status_code=404, detail="Animal not found")

    cur.execute("SELECT * FROM animals WHERE id = ?", (animal_id,))
    updated_animal = cur.fetchone()
    conn.close()
    return updated_animal


@app.delete("/animals/{animal_id}")
def delete_animal(animal_id: int):
    conn = sqlite3.connect(DB_NAME)
    cur = conn.cursor()
    cur.execute("DELETE FROM animals WHERE id = ?", (animal_id,))
    conn.commit()
    deleted_count = cur.rowcount
    conn.close()

    if deleted_count == 0:
        raise HTTPException(status_code=404, detail="Animal not found")

    return {"message": "Animal deleted"}


@app.get("/animals/search")
def search_animals(name: str = Query(..., min_length=2)):
    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = dict_factory
    cur = conn.cursor()
    cur.execute("SELECT * FROM animals WHERE LOWER(name) LIKE ?", (f"%{name.lower()}%",))
    results = cur.fetchall()
    conn.close()
    return results
