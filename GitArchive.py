
import json
import random

import numpy as np
import pandas as pd
import networkx as nx


def build_graph():
    g = nx.Graph()
    with open("2025-12-31-12.json", "r") as data:
        for git_action in data:
            action = json.loads(git_action)

            #get the actor and their id
            actor = action.get("actor", {})
            repo = action.get("repo", {})

            actor_login = actor.get("login")

            repo_name = repo.get("name")

            if not repo_name or not actor_login or "[bot]" in actor_login: #for buggy ones and remove automated stuff
                continue
            g.add_node(actor_login, node_type = "developer")
            g.add_node(repo_name, node_type = "repository")


            g.add_edge(actor_login, repo_name)


    nx.write_graphml(g, "developers.graphml")
    return g



def main():

    stuff = build_graph()

    repo_degree = [
        (node, degree) for node, degree in stuff.degree() if stuff.nodes[node].get("node_type") == "repository"
    ]

    print(len(repo_degree))

    deg_list = sorted(repo_degree, key=lambda x : x[1], reverse=True)[:20]

    for repo, degree in deg_list:
        print(f"{repo}: {degree} interactions")
    return

if __name__ == "__main__":
    main()

