from lab.canary import StickyRouter


def test_assignments_remain_sticky_when_percentage_changes():
    router = StickyRouter(salt="test")
    router.set_percent(10)
    before = {sid: router.assign(sid) for sid in ("s1", "s2", "s3", "s4")}
    router.set_percent(90)
    assert {sid: router.assign(sid) for sid in before} == before


def test_abort_drains_existing_canary_and_stabilizes_new_sessions():
    router = StickyRouter(salt="test")
    router.set_percent(100)
    router.assign("z-session")
    router.assign("a-session")
    assert router.abort() == ["a-session", "z-session"]
    assert router.assign("new-session") == "stable"
    assert router.assign("z-session") == "canary"


def test_end_session_releases_assignment():
    router = StickyRouter()
    router.set_percent(100)
    assert router.assign("closed") == "canary"
    router.end_session("closed")
    router.abort()
    assert router.assign("closed") == "stable"
