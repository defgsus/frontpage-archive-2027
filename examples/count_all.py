import json
from pathlib import Path

from examples.iterate import iter_frontpage_data


REPOS = [
    "frontpage-archive-2",
    "frontpage-archive-2023",
    "frontpage-archive-2024",
    "frontpage-archive-2025",
    "frontpage-archive-2026",
    "frontpage-archive-2027",
]

# directory in which all frontpage-archive repos are placed
ROOT_PATH = Path(__file__).parent.parent.parent

# output path for data
OUT_PATH = Path(__file__).parent


class Scanner:

    def __init__(self):
        # to count unique articles, store each url
        #   (this is likely not 100% accurate!)
        self.url_set = set()
        # mapping of {YYYY-MM-DD -> {channel -> count}}
        # this is stored to json
        self.date_channel_count: dict[str, dict[str, int]] = {}

    def scan_repo(self, repo_path: Path):
        for channel, page, data in iter_frontpage_data(repo_path):

            date = data["timestamp"][:10]

            for a in data["articles"]:
                url = a.get("url")
                if url and url not in self.url_set:
                    self.url_set.add(url)

                    channel_count = self.date_channel_count.setdefault(date, {})
                    channel_count[channel] = channel_count.get(channel, 0) + 1


def main():
    scanner = Scanner()
    for repo in REPOS:
        repo_path = ROOT_PATH / repo
        if repo_path.exists():
            scanner.scan_repo(repo_path)
            # store counts after each repo scan
            with (OUT_PATH / f"unique_article_counts.json").open("wt") as fp:
                json.dump(scanner.date_channel_count, fp)


if __name__ == "__main__":
    main()
