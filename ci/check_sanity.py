"""Fail (exit 1) unless the output of sanity_checks.py shows every check passing.

Usage: python3 sanity_checks.py | python3 ci/check_sanity.py
"""
import re
import sys

text = sys.stdin.read()
sys.stdout.write(text)
errors = []
tail = re.findall(r"tail lemma R=\S+ .*ok=(\w+)", text)
if len(tail) != 3 or any(x != "True" for x in tail):
    errors.append("tail lemma check failed: %r" % tail)
near = [float(x) for x in re.findall(r"max\(h - bound\) = (\S+)", text)]
if len(near) != 4 or any(x > 0 for x in near):
    errors.append("near-critical bound check failed: %r" % near)
viol = re.findall(r"h_upper enclosure violations: (\d+)", text)
if viol != ["0"]:
    errors.append("h_upper enclosure check failed: %r" % viol)
if errors:
    print("\nSANITY CHECKS FAILED:\n  " + "\n  ".join(errors))
    sys.exit(1)
print("\nAll sanity checks passed.")
