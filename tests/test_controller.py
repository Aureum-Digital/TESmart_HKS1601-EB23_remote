"""Poll scheduling: back off while the KVM is unreachable."""

from app.controller import OFFLINE_BACKOFF_MAX, poll_delay


def test_connected_uses_poll_interval():
    assert poll_delay(60, 0) == 60
    assert poll_delay(5, 0) == 5


def test_offline_backoff_doubles_and_caps():
    delays = [poll_delay(5, n) for n in range(1, 8)]
    assert delays == [10, 20, 40, 80, 160, 300, 300]
    assert poll_delay(5, 50) == OFFLINE_BACKOFF_MAX


def test_offline_never_polls_faster_than_interval():
    assert poll_delay(60, 1) == 60
    assert poll_delay(60, 3) == 60
    assert poll_delay(60, 4) == 80
