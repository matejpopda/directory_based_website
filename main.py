from fastapi import FastAPI
import fastapi
import pathlib
import src.directory_parser as parser
from src.path_builder import generate_endpoints

app = FastAPI()

root_path = pathlib.Path("example/")


root_node = parser.parse(root_path)

root_node.print_tree()

endpoints = generate_endpoints(root_node)


for endpoint in endpoints:
    app.add_api_route(path=endpoint.slashed_path,
                      endpoint= endpoint.return_content,
                      response_class=fastapi.responses.HTMLResponse,
                      methods=["GET"])
