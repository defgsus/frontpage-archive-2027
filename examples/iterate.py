import json
from pathlib import Path
from typing import Generator

from tqdm import tqdm

from src.giterator import Giterator


def iter_frontpage_data(
        repo_path: str | Path,
) -> Generator[tuple[str, str, dict]]:
    """
    Iterate through all snapshot commits of the repository and yield tuples of

        (channel, page-name, snapshot-data)

    :param repo_path: path of the frontpage-archive repository

    snapshot-data looks like this:

        {
          "timestamp": "2026-12-31T00:29:11+00:00",
          "url": "https://www.faz.net/aktuell/politik/bundestagswahl/",
          "response": {
            "status": 200
          },
          "scripts": [
            {
              "type": "module",
              "src": "https://snacks.faz.net/faz-snackswidget.min.js",
            },
            ...
          ],
          "articles": [
            {
              "title": "FAZ+Schwarz-blaue Koalition: Alice Weidels großes Glück",
              "teaser": "Alice Weidel sagt, sie strecke der Union die Hand aus. Das kann sie nur tun, weil klar ist, dass niemand ihre Hand ergreifen wird. Sonst gäbe es großen Streit in ihrer Partei.",
              "url": "https://www.faz.net/aktuell/politik/bundestagswahl/afd-will-nicht-mit-union-koalieren-egal-was-weidel-sagt-110326892.html",
              "image_url": "https://media0.faz.net/image/w1200/2f40d5e55099/w3000h1688x0y156/202502/1.10326888/die-afd-vorsitzenden-tino.webp",
              "image_title": "Die AfD-Vorsitzenden Tino Chrupalla und Alice Weidel nach ihrer ersten Fraktionssitzung nach der Wahl"
            },
            ...
          ]
        }
    """
    git = Giterator(repo_path)

    # get number of all commits to display the progress bar
    #   (some commits are not snapshots but 99.9% are)
    num_commits = git.num_commits()

    for commit in tqdm(
            git.iter_commits("docs/snapshots"),
            total=num_commits,
            desc=repo_path.name,
    ):
        for file in commit.iter_commit_files():
            fn = Path(file.name)
            channel = fn.parent.name
            page = fn.stem
            data = file.data
            data = json.loads(data.decode("utf-8"))
            yield channel, page, data
