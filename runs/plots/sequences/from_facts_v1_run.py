"""Lets test2.py import the first version, which reads its folder from the command line."""
import sys, io, contextlib
_old = sys.argv; sys.argv = ["x", "works/codings"]
with contextlib.redirect_stdout(io.StringIO()): from from_facts_v1 import events
sys.argv = _old
