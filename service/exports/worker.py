import time

from . import cleanup, config
from .db import pool
from .render import render_report


def handle(job, queue_client):
    started = time.monotonic()
    with pool.connection():
        rows = job["rows"]
        html = render_report(rows)
    if time.monotonic() - started > config.JOB_TIMEOUT_SECONDS:
        raise TimeoutError(f"job {job['id']} ran too long")
    queue_client.delete(job["receipt"])
    return html


def run(queue_client):
    last_cleanup = 0.0
    while True:
        if time.monotonic() - last_cleanup > 24 * 60 * 60:
            cleanup.run_once()
            last_cleanup = time.monotonic()
        for queue in config.QUEUES:
            for job in queue_client.receive(queue, max_messages=5):
                handle(job, queue_client)
