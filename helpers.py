OPS_CHANNEL = "ops-shipping"


def alert_ops(ctx, text):
    """Send a message to the shipping ops channel."""
    ctx.notify.send(OPS_CHANNEL, text)
