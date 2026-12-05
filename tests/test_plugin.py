from airframe.testing import LocalRuntime

TICKETS = [
    {"id": "T-1", "title": "late: parcel 41", "body": "", "status": "open"},
    {"id": "T-2", "title": "late: parcel 77", "body": "", "status": "open"},
    {"id": "T-3", "title": "late: parcel 12", "body": "", "status": "closed"},
    {"id": "T-4", "title": "address question", "body": "", "status": "open"},
]


def test_flags_open_late_tickets_and_alerts_ops():
    runtime = LocalRuntime(tickets=TICKETS)
    assert runtime.call("flag_late_shipments") == ["T-1", "T-2"]
    assert runtime.notify.sent == [{"channel": "ops-shipping", "message": "2 late shipment(s)"}]


def test_no_late_tickets_means_no_alert():
    runtime = LocalRuntime(tickets=TICKETS[3:])
    assert runtime.call("flag_late_shipments") == []
    assert runtime.notify.sent == []
