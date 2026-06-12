import sys
import os
import pytest

#  Ensure Python can find your project root and utils folder
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from utils.file_handler import load_results
from utils.ping_tool import ping_host, get_host_location

#  Test ping_host()
def test_ping_host_returns_dict():
    result = ping_host("8.8.8.8")
    assert isinstance(result, dict)
    assert "latency" in result
    assert "packet_loss" in result

#  Test get_host_location()
def test_get_host_location_returns_string():
    location = get_host_location("8.8.8.8")
    assert isinstance(location, str)
    assert "," in location or "not found" in location.lower()

#  Test load_results()
def test_load_results_returns_dict():
    data = load_results()
    assert isinstance(data, dict)

#  Test empty file handling
def test_load_results_empty_file(tmp_path):
    # Create a temporary empty JSON file
    empty_file = tmp_path / "results.json"
    empty_file.write_text("")

    # Temporarily override DATA_FILE to point to the empty file
    from utils import file_handler
    file_handler.DATA_FILE = str(empty_file)

    # Verify that load_results() returns an empty dictionary
    result = load_results()
    assert isinstance(result, dict)
    assert result == {}
