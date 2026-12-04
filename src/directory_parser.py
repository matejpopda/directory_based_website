
import pathlib


from src.tree import PathNode





def parse(path: pathlib.Path):
    assert path.is_dir()

    root = PathNode("root", fs_path=path, is_directory=True)


    parse_directory(path, root)


    return root



def parse_directory(path: pathlib.Path, parent_node: PathNode):    
    assert path.is_dir()

    for i in path.iterdir(): 
        is_directory = i.is_dir()
        node = PathNode(name=i.name,parent=parent_node, fs_path=i, is_directory=is_directory)
        if is_directory: 
            parse_directory(i, node)
