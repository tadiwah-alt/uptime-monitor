import yaml


def load_targets(path):
    with open(path, encoding="utf-8") as file:
        return yaml.safe_load(file)


def problems_with(target):
    problems = []
    # if the target has no "url" key, add "url" to the problems list
    if "url" not in target:
        problems.append("url")

    interval = target.get("interval_seconds")

    if interval is None or interval < 30:
        problems.append("interval_seconds")

    return problems