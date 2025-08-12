import sqlite3
import weakref
import os
from datetime import datetime
from fastapi import FastAPI
from pydantic import BaseModel
from typing import List, Optional
from fastapi.encoders import jsonable_encoder
from pymongo import cursor

nazwa_bazy= sqlite3.connect("animals.db")
nazwa_bazy.row_factory = sqlite3.Row

def init_db (nazwa_bazy):
    conn = sqlite3.connect(nazwa_bazy)
    cur = conn.cursor()
    cur.execute("""
    CREATE TABLE IF NOT EXISTS animals (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name  NOT NULL,
        species TEXT NOT NULL,
        age INTEGER NOT NULL,
         UNIQUE(name, species)
    )
    """)
    conn.commit()
    return conn



def analiza_danych(nazwa_bazy):
    Rase = [a['species'] for a in nazwa_bazy ]

def zapisz_do_bazy(conn, nazwa_bazy):
    cur = conn.cursor()
    for a in nazwa_bazy:
        cursor.execute('''
            INSERT INTO nazwa_bazy (name, species, age)
            VALUES (?, ?, ?, ?)
        ''', (a['id'], a['name'], a['species '], a['age ']))
    conn.commit()
    print(" Dane zapisane do bazy danych.")


def wczytaj_animals(nazwa_bazy):
    animals_input = input("Wpisz zwieze: ")
    animals = [m.strip().capitalize() for m in animals_input.split(",") if m.strip()]
    return animals



def main(nazwa_bazy):
    animals = wczytaj_animals()
    if not animals:
        print(" Nie podano żadnych zwizant.")
        return animals
    conn = init_db(nazwa_bazy)
    zapisz_do_bazy(conn, nazwa_bazy)
    conn.close()

# Uruchomienie programu
if __name__ == "__main__":
    main()