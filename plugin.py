from airframe import operation


@operation
def check_threshold(ctx, metric, limit):
    """Return the data points of a metric that are above the limit."""
    return [point for point in ctx.metrics.read(metric) if point > limit]


@operation
def escalate(ctx, title, details=""):
    """Create a ticket for an alert and return its id."""
    return ctx.tickets.create(title, details)["id"]
