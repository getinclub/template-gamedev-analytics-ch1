from analytics import Analytics


def test_track_event():
    a = Analytics()
    a.track("death", cause="fall")
    assert len(a.events) == 1
