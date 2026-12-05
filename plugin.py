from airframe import operation
from helpers import alert_ops


@operation
def flag_late_shipments(ctx):
    """Find open late-shipment tickets and tell the ops channel."""
    late = [t for t in ctx.tickets.read(status="open") if t["title"].startswith("late:")]
    if late:
        alert_ops(ctx, f"{len(late)} late shipment(s)")
    return [t["id"] for t in late]
