
import pathlib
from typing import Iterator

class PathNode():
    def __init__(self, name:str, fs_path:pathlib.Path, is_directory:bool, parent:None|PathNode=None ):
        self.name = name
        self.parent=parent
        self.children_resources: list[PathNode] = []
        self.children_directories: list[PathNode] = []

        self.fs_path = fs_path
        self.is_directory = is_directory
        
        if parent is not None:
            if is_directory:
                parent.children_directories.append(self)
            else:
                parent.children_resources.append(self)

    @property
    def children(self):
        return self.children_resources + self.children_directories
            
    def __repr__(self) -> str:
        return self.fs_path.name
    
    def path_to_root(self) -> list[PathNode]:       
        if self.parent is None:
            return [self]
        
        result = self.parent.path_to_root()
        result.append(self)
        
        return result

    def iterate_over_all_directories(self) -> Iterator[PathNode]:
        yield self
        for child in self.children_directories:
            yield from child.iterate_over_all_directories()

        

    def print_tree(self, prefix: str = "", is_last: bool = True):
        print(prefix + ("└── " if is_last else "├── ") + str(self))

        child_prefix = prefix + ("    " if is_last else "│   ")

        for i, child in enumerate(self.children):
            child.print_tree(
                child_prefix,
                is_last=(i == len(self.children) - 1)
            )
        
