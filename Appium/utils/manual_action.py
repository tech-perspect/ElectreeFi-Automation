"""Pause a run and ask the tester to do something outside the app (simulator, PhonePe, ...)."""
import time


class ActionFailed(Exception):
    pass


class ActionTimeout(Exception):
    pass


def ask_tester(action_state, emit, is_running, title, steps, timeout=900):
    """Shows `steps` in the runner's action panel and waits for Done / Failed. Returns the tester's note."""
    action_state.update(waiting=True, title=title, steps=list(steps), result=None, note="")
    emit(f"   🙋 [TESTER ACTION] {title}")
    for s in steps:
        emit(f"      • {s}")
    emit("      -> click DONE in the runner when finished (or FAILED if it did not work)")
    deadline = time.time() + timeout
    try:
        while time.time() < deadline:
            if not is_running():
                raise ActionFailed("Run aborted while waiting for tester action.")
            res = action_state.get("result")
            if res == "done":
                emit(f"   ✅ [TESTER] Done{': ' + action_state['note'] if action_state.get('note') else ''}")
                return action_state.get("note", "")
            if res == "failed":
                raise ActionFailed(f"Tester reported failure for '{title}': {action_state.get('note') or 'no note'}")
            time.sleep(1)
        raise ActionTimeout(f"No tester response for '{title}' within {timeout // 60} min.")
    finally:
        action_state.update(waiting=False)
