"""Build pages. Run from _build: python build.py [module ...]  (no args = all)."""
import importlib
import sys
import layout

ALL = ["p_about", "p_aboutyou", "p_counseling", "p_outreach", "p_events", "p_messages", "p_give"]

for name in sys.argv[1:] or ALL:
    m = importlib.import_module(name)
    layout.write("..", m.PATH, m.TITLE, m.DESC, m.BODY)
    print("built", m.PATH)
