import asyncio
import types

def test_imports():
    # Basic import checks
    from app.app import app, repo, service  # noqa: F401
    assert isinstance(app.config, dict.__class__) or isinstance(app.config, dict)

def test_event_loop_runs():
    loop = asyncio.new_event_loop()
    loop.run_until_complete(asyncio.sleep(0.01))
    loop.close()