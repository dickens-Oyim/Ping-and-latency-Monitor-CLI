import json
import os
import sys

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from utils import file_handler


def test_load_results_returns_empty_dict_for_missing_file(tmp_path, monkeypatch):
    monkeypatch.setattr(file_handler, "DATA_FILE", str(tmp_path / "missing.json"))

    assert file_handler.load_results() == {}


def test_load_results_returns_empty_dict_for_invalid_json(tmp_path, monkeypatch):
    results_file = tmp_path / "results.json"
    results_file.write_text("{not valid json")
    monkeypatch.setattr(file_handler, "DATA_FILE", str(results_file))

    assert file_handler.load_results() == {}


def test_save_results_writes_pretty_json(tmp_path, monkeypatch):
    results_file = tmp_path / "results.json"
    monkeypatch.setattr(file_handler, "DATA_FILE", str(results_file))

    file_handler.save_results({"example.com": [{"latency": 12.5, "packet_loss": 0}]})

    assert json.loads(results_file.read_text()) == {
        "example.com": [{"latency": 12.5, "packet_loss": 0}]
    }
    assert "\n    " in results_file.read_text()
