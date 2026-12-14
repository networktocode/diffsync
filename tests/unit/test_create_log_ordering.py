"""Regression test for resolving a created object while its result is logged."""

import structlog

from diffsync import Adapter, DiffSyncModel


class Record(DiffSyncModel):
    _modelname = "record"
    _identifiers = ("name",)

    name: str


class RecordAdapter(Adapter):
    record = Record
    top_level = ["record"]


def test_create_log_can_resolve_model():
    source, target = RecordAdapter(), RecordAdapter()
    source.add(Record(name="new"))
    logged_objects = []

    def processor(_logger, _method, event):
        if event.get("action") == "create" and event.get("status") == "success":
            logged_objects.append(event["dst"].get(event["model"], event["unique_id"]))
        return event

    processors = structlog.get_config()["processors"]
    processors.insert(0, processor)
    try:
        source.sync_to(target)
    finally:
        processors.remove(processor)

    assert logged_objects == [target.get("record", "new")]
