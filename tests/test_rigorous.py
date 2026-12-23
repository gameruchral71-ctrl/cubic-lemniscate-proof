"""Fast unit tests of the ball-arithmetic helpers, including inputs that must be rejected.
Run `python3 -m pytest` from the repository root. These do not replace Part 1 and Part 2."""
import math, os, subprocess, sys

import pytest
from flint import acb, arb

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)

import part1_small_alpha as p1
import part2_large_alpha as p2
from rigorous_common import SIGMA, h_float, h_upper, krawczyk, near_critical_constants


def ball(z, r):
    return acb(arb(z.real, r), arb(z.imag, r))


def test_krawczyk_accepts_a_root_and_rejects_a_non_root():
    # zeta = 1 is a root of zeta^3 + zeta = 2
    assert krawczyk(1 + 0j, ball(2 + 0j, 1e-9), 1e-6) is not None
    assert krawczyk(1.1 + 0j, ball(2 + 0j, 1e-9), 1e-6) is None


@pytest.mark.parametrize('eta', [2 + 0j, 0.5 + 0.2j, -3 + 1j, 10j])
def test_h_upper_is_a_tight_upper_bound(eta):
    up = float(h_upper(ball(eta, 1e-9)).upper())
    assert h_float(eta) <= up <= h_float(eta) + 1e-6


def test_h_upper_refuses_a_ball_containing_the_critical_value():
    # two roots collide at i*sigma, so they cannot be isolated
    assert h_upper(ball(1j * float(SIGMA.mid()), 1e-3)) is None


def test_near_critical_constants_refuse_a_large_disk():
    assert near_critical_constants(arb(0.01)) is not None
    assert near_critical_constants(arb(1.0)) is None


def test_tail_constant_refuses_a_small_radius():
    assert float(p1.tail_constant(16).upper()) < 0.444
    with pytest.raises(AssertionError):
        p1.tail_constant(0.01)


def test_l0_value():
    want = 2 ** (1 / 3) * math.gamma(1 / 6) * math.gamma(1 / 2) / math.gamma(2 / 3)
    assert abs(float(p2.L0.mid()) - want) < 1e-12


def test_part1_and_the_four_chunks_cover_the_whole_range():
    cuts = [float(x) for x in open(os.path.join(ROOT, 'cuts.txt')).read().split()]
    assert len(cuts) == 5 and cuts == sorted(cuts)
    assert arb(cuts[-1]) >= arb.pi() / 2
    # The printed start of Part 2, cuts[0], is asin(0.02*sigma) rounded to the nearest double, which
    # lands about 2e-19 above the exact value. The balls that check_box really uses must overlap, so
    # rebuild the first ball of Part 2 the same way and compare it with the exact end of Part 1.
    lo = cuts[0]
    hi = min(lo * 1.01, cuts[1])
    first = arb(0.5 * (lo + hi), 0.5 * (hi - lo))
    assert first.lower() < (arb(0.02) * SIGMA).asin()


def test_optimised_python_is_refused():
    r = subprocess.run([sys.executable, '-O', '-c', 'import rigorous_common'], cwd=ROOT,
                       capture_output=True, text=True)
    assert r.returncode != 0 and 'assert' in r.stderr


def test_chunk_script_rejects_bad_arguments():
    script = os.path.join(ROOT, 'ci', 'run_part2_chunk.sh')
    for args in ([], ['4'], ['x']):
        assert subprocess.run([script, *args], capture_output=True).returncode == 2
