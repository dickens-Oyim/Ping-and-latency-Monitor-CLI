import os
import sys
from types import SimpleNamespace

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from utils.ping_tool import ping_host


def test_ping_host_parses_successful_latency(monkeypatch):
    def fake_run(command, capture_output, text):
        assert command == ["ping", "-c", "1", "example.com"]
        assert capture_output is True
        assert text is True
        return SimpleNamespace(
            returncode=0,
            stdout="64 bytes from example.com: icmp_seq=1 ttl=57 time=42.7 ms\n",
        )

    monkeypatch.setattr("utils.ping_tool.platform.system", lambda: "Linux")
    monkeypatch.setattr("utils.ping_tool.subprocess.run", fake_run)

    assert ping_host("example.com") == {"latency": 42.7, "packet_loss": 0}


def test_ping_host_handles_less_than_latency_format(monkeypatch):
    monkeypatch.setattr("utils.ping_tool.platform.system", lambda: "Windows")
    monkeypatch.setattr(
        "utils.ping_tool.subprocess.run",
        lambda command, capture_output, text: SimpleNamespace(
            returncode=0,
            stdout="Reply from 1.1.1.1: bytes=32 time<1ms TTL=57\n",
        ),
    )

    assert ping_host("1.1.1.1") == {"latency": 1.0, "packet_loss": 0}


def test_ping_host_reports_packet_loss_when_ping_fails(monkeypatch):
    monkeypatch.setattr("utils.ping_tool.platform.system", lambda: "Linux")
    monkeypatch.setattr(
        "utils.ping_tool.subprocess.run",
        lambda command, capture_output, text: SimpleNamespace(
            returncode=1,
            stdout="",
        ),
    )

    assert ping_host("missing.invalid") == {"latency": None, "packet_loss": 100}
