from uuid import uuid4 as uuid

from models import Habit

def setup_db():
    if not Habit.exists():
        Habit.create_table(read_capacity_units=50, write_capacity_units=50, wait=True)

        # Seed table
        habits = ["study","workout","read","meditate"]

        with Habit.batch_write() as batch:
            for habit in habits:
                item = Habit(str(uuid()))
                item.name = habit
                print(f"Saving item: {item}")
                batch.save(item)