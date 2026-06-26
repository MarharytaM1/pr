from typing import Iterator

from models import Cat
from abc import ABC, abstractmethod
import csv
from contextlib import contextmanager


class CatDatabase(ABC):
    @abstractmethod
    def get_all(self) -> list[Cat]:
        pass
    
    
    @abstractmethod
    def get_by_id(self, id: int) -> Cat | None:
        pass 
    
    @abstractmethod
    def add_cat(self, cat: Cat) -> None:
        pass
    



class ListCatDatabase(CatDatabase): 
    def __init__(self, cats: list [Cat]):
        self._cats = cats
        
    def get_all(self) -> list[Cat]:
        return self._cats
        
    def get_by_id(self, id: int) -> Cat | None: 
        for cat in self._cats: 
            if cat.id == id: 
                return cat
        return None
    
    
    
class CsvCatDatabase (CatDatabase):
    def __init__(self, file_path: str = "cats.csv"):
        self._path = file_path
    
    
    @staticmethod
    def _row_to_cat(row:dict) -> Cat:
        return Cat(
             id=int(row["id"]),
             name=row["name"],
             photo=row["photo"],
             age=int(row["age"]) 
        )
        
    @contextmanager
    def _create_reader(self) -> Iterator[csv.DictReader]:
        with open(self._path, newline='', encoding="utf-8") as csvfile:
            yield csv.DictReader(csvfile, delimiter=",")
    
    
    def get_all(self) -> list[Cat]:
        cats = []
        with self._create_reader() as reader:
            for row in reader:
                print(row)
                cats.append(self._row_to_cat(row))
                
        return cats        
    
    
    def get_by_id(self, id: int) -> Cat | None:
        with self._create_reader() as reader:
            for row in reader:
                if int(row["id"]) == id: 
                    return self._row_to_cat(row)
        return None
    
    def add_cat(self, cat: Cat) -> None:
        with open(self._path, "a", newline="", encoding="utf-8") as csvfile:
            writer = csv.DictWriter(csvfile, fieldnames=["id", "name", "photo", "age"])
            csvfile.write("\n")
            writer.writerow({"id": cat.id, "name": cat.name, "photo": cat.photo, "age": cat.age})
    
def load_database() -> CatDatabase:
    # return ListCatDatabase([
        # Cat(1, "Мася", "https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcQhaTTHYe3pq6RYazy_xpEmcmxHs1TbwE2ffQ&s", 4), 
        # Cat(2, "Барсик", "https://i0.wp.com/catcaresolutions.com/wp-content/uploads/2019/07/funny-wet-cat.jpg?resize=626%2C710&ssl=1", 2),
        # Cat(3, "Шторм", "https://preview.redd.it/funny-looking-black-cat-v0-9iwg0rz1ktzc1.jpeg?auto=webp&s=5649f666db4b841127a9253cd1d0f55001a0498e", 5), 
    # ])
    
    return CsvCatDatabase()