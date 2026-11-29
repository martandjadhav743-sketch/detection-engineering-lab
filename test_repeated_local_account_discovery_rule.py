from pathlib import Path

import pandas as pd
import yaml

RULE_PATH = Path("rules/repeated_local_account_discovery.yml")
DATA_PATH = Path("data/mock_account_discovery_events.csv")


def load_rule():
    with RULE_PATH.open("r", encoding="utf-8") as handle:
        return yaml.safe_load(handle)


def load_events():
    return pd.read_csv(DATA_PATH)


def test_rule_file_exists():
    assert RULE_PATH.exists()


def test_rule_maps_to_account_discovery():
    rule = load_rule()
    assert "attack.t1087.001" in rule["tags"]
    assert "attack.discovery" in rule["tags"]


def test_rule_targets_repeated_net_user_activity():
    rule = load_rule()
    selection = rule["detection"]["selection"]
    assert selection["event_id"] == 4688
    assert selection["process_name"] == "net.exe"
    assert "net user" in selection["command_line|contains"]


def test_mock_data_contains_discovery_and_benign_events():
    events = load_events()
    discovery_events = events[
        (events["process_name"] == "net.exe")
        & (events["command_line"].str.contains("net user", na=False))
    ]
    benign_events = events[
        (events["process_name"] == "explorer.exe")
    ]

    assert len(discovery_events) == 6
    assert len(benign_events) == 1


def test_repeated_discovery_is_detected():
    events = load_events()
    discovery_events = events[
        (events["process_name"] == "net.exe")
        & (events["command_line"].str.contains("net user", na=False))
    ]

    counts = discovery_events.groupby("computer").size()
    detected_computers = counts[counts > 2]

    assert len(detected_computers) == 2
    assert set(detected_computers.index) == {"WS03", "WS04"}