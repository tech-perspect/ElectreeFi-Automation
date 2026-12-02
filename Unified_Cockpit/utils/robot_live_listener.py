"""
Robot Framework listener used by execution_engine: prints one flushed line when each test
starts and ends, so the Execution Orchestrator can show which web test is running right now.

    [RUNNING] <test name>
    [RESULT] PASS|FAIL|SKIP <test name> <seconds>s
"""
import sys

ROBOT_LISTENER_API_VERSION = 3


def _out(text):
    stream = sys.__stdout__ or sys.stdout
    stream.write("\n" + text + "\n")
    stream.flush()


def start_test(data, result):
    _out(f"[RUNNING] {data.name}")


def end_test(data, result):
    secs = 0.0
    try:
        secs = result.elapsed_time.total_seconds()          # Robot 7
    except Exception:
        try:
            secs = (result.elapsedtime or 0) / 1000.0       # Robot 6
        except Exception:
            pass
    _out(f"[RESULT] {result.status} {data.name} {secs:.1f}s")
