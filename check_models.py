import sys

from app.db.base import Base

print("Base module:", Base.__module__)
print("Base file:", sys.modules[Base.__module__].__file__)
print("Metadata before Task import:", list(Base.metadata.tables.keys()))

print("\nModules containing 'task':")
for name, module in sys.modules.items():
    if "task" in name.lower():
        print(name, getattr(module, "__file__", None))

from app.models.task import Task

print("\nTask:", Task)
print("Tables:", list(Base.metadata.tables.keys()))