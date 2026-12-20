from azure.core.exceptions import ResourceNotFoundError

from function_app import increment


class FakeTable:
    """Stands in for the Azure table so tests never touch the real one."""

    def __init__(self, count=None):
        self.entity = None
        if count is not None:
            self.entity = {"PartitionKey": "counter", "RowKey": "visits", "count": count}

    def get_entity(self, partition_key, row_key):
        if self.entity is None:
            raise ResourceNotFoundError("not found")
        return dict(self.entity)

    def upsert_entity(self, entity):
        self.entity = dict(entity)


def test_first_visit_starts_at_one():
    table = FakeTable()
    assert increment(table) == 1


def test_count_goes_up_by_one():
    table = FakeTable(count=5)
    assert increment(table) == 6


def test_new_count_is_saved():
    table = FakeTable(count=9)
    increment(table)
    assert table.entity["count"] == 10


def test_count_stored_as_text_still_works():
    table = FakeTable(count="7")
    assert increment(table) == 8
