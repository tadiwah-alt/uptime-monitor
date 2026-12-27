from monitor.config import load_targets, problems_with


def test_load_targets_reads_sample_file():
    targets = load_targets("targets.sample.yaml")
    assert len(targets) == 2
    assert targets[0]["name"] == "example-site"


def test_valid_target_has_no_problems():
    target = {"name": "site", "url": "https://example.com", "interval_seconds": 60}
    assert problems_with(target) == []


def test_missing_url_is_reported():
    target = {"name": "site", "interval_seconds": 60}
    assert "url" in problems_with(target)


def test_interval_below_30_seconds_is_reported():
    target = {"name": "site", "url": "https://example.com", "interval_seconds": 5}
    assert "interval_seconds" in problems_with(target)


def test_missing_interval_is_reported():
    target = {"name": "site", "url": "https://example.com"}
    assert "interval_seconds" in problems_with(target)