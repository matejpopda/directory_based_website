from src.tree import PathNode

import dataclasses



@dataclasses.dataclass
class Endpoint():
    path: list[str]
    content: str

    @property
    def slashed_path(self):
        return "/" + "/".join(self.path)

    def return_content(self):
        return self.content



def valid_paths(root: PathNode):
    for directory in root.iterate_over_all_directories():
        print(directory.path_to_root())

def generate_endpoints(root: PathNode):
    result: list[Endpoint] = []
    for directory in root.iterate_over_all_directories():

        resulting_file = combine_files(directory.children_resources)

        endpoint = Endpoint(path=[x.name for x in directory.path_to_root()],
                          content=resulting_file)
        result.append(endpoint)
    print(result)
    return result




def combine_files(files: list[PathNode]):
    result = ""
    for file in files: 
        with open(file.fs_path) as f:
            result += f.read()
    return result

