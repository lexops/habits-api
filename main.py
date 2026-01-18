from typing import List
from uuid import uuid4 as uuid

from fastapi import FastAPI
from fastapi.exceptions import HTTPException

from models import Habit
from db import setup_db

setup_db()
app = FastAPI()

@app.get("/habits", response_model=None)
async def get_all_habits() -> List[Habit]:
    habits = [h for h in Habit.scan()]
    return habits

@app.post("/habit", response_model=None, status_code=201)
async def create_habit(name: str) -> Habit | None:
    habit = Habit(str(uuid()))
    habit.name = name
    Habit.save(habit)

    return habit

@app.get("/habit/{id}", response_model=None)
async def get_habit(id: str) -> Habit | None:
    try:
        habit = Habit.get(id)
        return habit
    except Habit.DoesNotExist as e:
        print(e)
        raise HTTPException(status_code=404, detail="Habit not found")
    except Exception as e:
        print(f"Error occured retrieving habit {id}: {e}")
        raise HTTPException(status_code=500)

@app.patch("/habit/{id}", response_model=None)
async def patch_habit(id: str, name: str) -> Habit | None:
    try:
        habit = Habit.get(id)
        habit.update(actions=[Habit.name.set(name)])
        return habit
    except Habit.DoesNotExist as e:
        print(e)
        raise HTTPException(status_code=404, detail="Habit not found")
    except Exception as e:
        print(f"Error occured patching habit {id}: {e}")
        raise HTTPException(status_code=500)
    
@app.delete("/habit/{id}", response_model=None)
async def delete_habit(id: str) -> Habit | None:
    try:
        habit = Habit.get(id)
        habit.delete()
        return habit
    except Habit.DoesNotExist as e:
        print(e)
        raise HTTPException(status_code=404, detail="Habit not found")
    except Exception as e:
        print(f"Error occured deleting habit {id}: {e}")
        raise HTTPException(status_code=500)
