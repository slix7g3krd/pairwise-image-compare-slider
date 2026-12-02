import pytest
import web.compareslider as mod

CASES = [
    ("cms_same_space", (1,)),
    ("cms_container_ratio", (1,)),
    ("cms_gesture_exclusive", (1,)),
    ("cms_keyboard_focus", (1,)),
    ("cms_fit_aspect", (1,)),
    ("cms_resize_recalc", (1,)),
    ("load_compareslider", (1,)),
    ("build_compareslider", (1,)),
    ("render_compareslider", (1,)),
    ("validate_compareslider", (1,)),
    ("metrics_compareslider", (1,)),
    ("audit_compareslider", (1,)),
    ("fallback_compareslider", (1,)),
    ("determinism_compareslider", (1,)),
    ("replay_compareslider", (1,)),
]

@pytest.mark.parametrize("fn_name,args", CASES)
def test_contract(fn_name, args):
    fn = getattr(mod, fn_name)
    assert fn(*args) is not None
