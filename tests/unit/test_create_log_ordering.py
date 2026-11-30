"""Regression tests for resolving created objects while their result is logged."""

from typing import List, Optional

import pytest
import structlog

from diffsync import Adapter, DiffSyncModel
from diffsync.enum import DiffSyncFlags, DiffSyncStatus
from diffsync.exceptions import ObjectNotCreated


class Child(DiffSyncModel):
    _modelname = "child"
    _identifiers = ("parent_name", "name")

    parent_name: str
    name: str


class Record(DiffSyncModel):
    _modelname = "record"
    _identifiers = ("name",)
    _attributes = ("value",)
    _children = {"child": "children"}

    name: str
    value: str = ""
    backend_id: Optional[str] = None
    children: List[str] = []

    @classmethod
    def create(cls, adapter, ids, attrs):
        model = super().create(adapter, ids, attrs)
        model.backend_id = "saved-id"
        return model


class RecordAdapter(Adapter):
    record = Record
    child = Child
    top_level = ["record"]


@pytest.fixture
def observe_results(log):
    """Install a real log processor while preserving pytest's log capture."""
    processors = structlog.get_config()["processors"]
    original_processors = processors[:]

    def install(observer):
        def processor(_logger, _method, event):
            if all(key in event for key in ("action", "status", "model", "unique_id")):
                observer(event.copy())
            return event

        processors.insert(0, processor)

    yield install
    processors[:] = original_processors


@pytest.mark.parametrize("direction", ["to", "from"])
def test_create_log_can_resolve_model_before_children_are_created(observe_results, direction):
    source, target = RecordAdapter(), RecordAdapter()
    parent = Record(name="new")
    child = Child(parent_name="new", name="child")
    parent.add_child(child)
    source.add(parent)
    source.add(child)
    events = []

    def observe(event):
        assert event["action"] == "create"
        assert event["status"] == "success"
        obj = event["dst"].get(event["model"], event["unique_id"])
        if event["model"] == "record":
            assert obj.backend_id == "saved-id"
            assert obj.children == []
            assert target.get_or_none("child", child.get_unique_id()) is None
        else:
            assert obj.get_unique_id() in target.get("record", "new").children
        events.append(event)

    observe_results(observe)
    if direction == "to":
        source.sync_to(target)
    else:
        target.sync_from(source)
    assert [event["model"] for event in events] == ["record", "child"]


@pytest.mark.parametrize("continue_on_failure", [False, True])
def test_create_exception_still_logs_once_without_store_insertion(monkeypatch, observe_results, continue_on_failure):
    def fail_create(*args, **kwargs):
        raise ObjectNotCreated("backend rejected creation")

    monkeypatch.setattr(Record, "create", fail_create)
    source, target = RecordAdapter(), RecordAdapter()
    source.add(Record(name="rejected"))
    events = []

    def observe(event):
        assert target.get_or_none("record", "rejected") is None
        events.append(event)

    observe_results(observe)
    if continue_on_failure:
        source.sync_to(target, flags=DiffSyncFlags.CONTINUE_ON_FAILURE)
    else:
        with pytest.raises(ObjectNotCreated):
            source.sync_to(target)
    assert len(events) == 1
    assert events[0]["status"] == "error"
    assert events[0]["event"] == "backend rejected creation"


def test_none_create_result_still_logs_failure_once(monkeypatch, observe_results):
    monkeypatch.setattr(Record, "create", lambda *args, **kwargs: None)
    source, target = RecordAdapter(), RecordAdapter()
    source.add(Record(name="missing"))
    events = []
    observe_results(events.append)
    source.sync_to(target)
    assert len(events) == 1
    assert events[0]["status"] == "failure"
    assert target.get_or_none("record", "missing") is None


def test_returned_create_model_preserves_custom_status(monkeypatch, observe_results):
    original_create = Record.create

    def create_with_status(adapter, ids, attrs):
        model = original_create(adapter, ids, attrs)
        model.set_status(DiffSyncStatus.FAILURE, "partial creation")
        return model

    monkeypatch.setattr(Record, "create", create_with_status)
    source, target = RecordAdapter(), RecordAdapter()
    source.add(Record(name="partial"))
    events = []
    observe_results(events.append)
    source.sync_to(target)
    assert len(events) == 1
    assert events[0]["status"] == "failure"
    assert events[0]["event"] == "partial creation"
    assert target.get("record", "partial").backend_id == "saved-id"


@pytest.mark.parametrize("action", ["update", "delete", None])
def test_other_results_still_log_while_object_is_in_target_store(observe_results, action):
    source, target = RecordAdapter(), RecordAdapter()
    original = Record(name="existing", value="old")
    target.add(original)
    if action != "delete":
        source.add(Record(name="existing", value="new" if action == "update" else "old"))
    events = []

    def observe(event):
        assert target.get("record", "existing") is original
        events.append(event)

    observe_results(observe)
    source.sync_to(target, flags=DiffSyncFlags.LOG_UNCHANGED_RECORDS)
    assert len(events) == 1
    assert events[0]["action"] == action
    assert events[0]["status"] == "success"
    if action == "delete":
        assert target.get_or_none("record", "existing") is None
