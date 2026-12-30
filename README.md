# Erdős Problem #114 in degree 3: $z^3-1$ maximises the lemniscate length

[![verify](https://github.com/gameruchral71-ctrl/cubic-lemniscate-proof/actions/workflows/verify.yml/badge.svg)](https://github.com/gameruchral71-ctrl/cubic-lemniscate-proof/actions/workflows/verify.yml) [![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE) ![Python 3.12](https://img.shields.io/badge/python-3.12-blue.svg) ![peer review: none yet](https://img.shields.io/badge/peer%20review-none%20yet-lightgrey.svg)

**Claim.** For every monic cubic $p$, the length of the lemniscate $E(p)=\{z\in\mathbb C:|p(z)|=1\}$ is at most the length for $z^3-1$:
$$
\ell(E(p))\le \ell(E(z^3-1)) = 2^{1/3}B\!\left(\tfrac16,\tfrac12\right)=9.17972422234315\ldots
$$
So the Erdős–Herzog–Piranian conjecture ([Erdős Problem #114](https://www.erdosproblems.com/114), \$250 prize for all degrees) holds for $n=3$.

**Status.** This is a computer-assisted proof. It has **not been peer-reviewed**. Earlier proofs of $n=3$ have been claimed by Dahlke and by Chatelet (see below); this is an independent one. It settles one degree only. A later preprint claims the conjecture in every degree; see Recent developments.

## Recent developments

On 9 Nov 2026 Teng Zhang posted [arXiv:2611.12830](https://arxiv.org/abs/2611.12830), "A proof of the Erdős-Herzog-Piranian lemniscate conjecture". It claims the conjecture for every degree $n\ge 1$, with equality exactly for $(z-z_0)^n-e^{i\theta}$; the proof is partly computer-assisted (rigorous estimates for $4\le n\le 255$). The [problem page](https://www.erdosproblems.com/114) now links it. This is the author's own claim; we have not checked it. If it holds, it includes degree 3, where it relies on Dahlke's proof; the proof here remains an independent check of that case.

## Reproduce it

Everything is plain Python with rigorous ball arithmetic ([python-flint](https://github.com/flintlib/python-flint), the Arb library). No step relies on floating-point luck: each region of parameter space is enclosed in balls, and every bound is proved for the whole ball.

```bash
git clone https://github.com/gameruchral71-ctrl/cubic-lemniscate-proof && cd cubic-lemniscate-proof
pip install -r requirements.txt
python3 sanity_checks.py | python3 ci/check_sanity.py   # float sanity checks of the lemmas, seconds
python3 part1_small_alpha.py 0.02 40                    # rigorous Part 1, about 3 minutes
for k in 0 1 2 3; do ci/run_part2_chunk.sh $k & done; wait   # rigorous Part 2, about 80 CPU-minutes, four chunks in parallel
```

Each rigorous pass ends with a `PART 1 DONE` / `PART 2 DONE` line; Part 2 is complete when all four `out_part2_chunk*.log` files have one. Fast unit tests, including inputs that must be rejected, run with `pip install pytest && python3 -m pytest`. [Continuous integration](.github/workflows/verify.yml) reruns the tests, the sanity checks and Part 1 on every pull request, and the complete proof (all four Part 2 chunks) on every push to `main`, monthly, and on demand. Our own logs are in [`logs/`](logs).

## Why it matters

Erdős, Herzog and Piranian (1958) asked which monic polynomial of degree n has the longest lemniscate {|p(z)| = 1}; the conjectured answer is z^n − 1. It is one of the best-known Erdős problems (with a prize). It is proved for n = 2 and for all sufficiently large n, with no explicit threshold. Degree 3 is the first case not covered; several independent proofs for it have been claimed, none of them peer-reviewed yet (see below). This repository gives one of them as a complete, rerunnable, machine-verified argument, so that anyone can check it rather than trust it.

**Previously known.** $n=1$ is trivial. $n=2$ is due to Eremenko–Hayman (1999). Tao ([arXiv:2512.12455](https://arxiv.org/abs/2512.12455), Dec 2025) proved the conjecture for all *sufficiently large* $n$, with no explicit threshold.

**Earlier work on $n=3$ (correction, 17 Oct 2026).** This is **not the first proof claimed for $n=3$**. The [claims register for #114](https://erdosproblems.ai/wiki/problems/polynomials/E0114/claims) lists two earlier claims, both marked "pending review":
- B. E. Dahlke, *The cubic Erdős–Herzog–Piranian lemniscate inequality* (Zenodo, May 2026): a written proof, using the same Eremenko–Hayman reduction, then a Chebyshev/Joukowski substitution and a three-branch estimate.
- B. Chatelet, *Erdős–Herzog–Piranian conjecture — proof for d=3* (Aug 2026): a write-up plus a Lean development ([plasma-ai/erdos](https://github.com/plasma-ai/erdos)) that takes the reduction as a hypothesis.

A later claim (19 Oct 2026) by Plasma AI, the group behind the repository hosting Chatelet's Lean code, uses the same one-parameter family with ball arithmetic and also proves the equality case.

We had missed the two earlier claims, because erdosproblems.com is not reachable from the environment used here. A. Eremenko pointed them out. Ours is an independent third proof by a different route: an exact identity at the cusp at $z^3-1$, plus ball arithmetic. It is written up in [`paper/main.pdf`](paper/main.pdf). After reading that write-up, Eremenko said the desingularization of the integral seems correct; that is not a full review.

Also relevant: the [MendozaLab census for $3\le n\le 14$](https://github.com/MendozaLab/erdos-experiments) was publicly challenged ([issue #4](https://github.com/MendozaLab/erdos-experiments/issues/4)) and its author describes it as "a computational census, not a proof".

**Credits.** Project initiated, directed and published by Uchral Nyam-Osor. The mathematics and code were done by Claude (Anthropic's AI model), in Oct 2026.

## Results from this lab

This repository is one output of an AI-run mathematics lab directed by Uchral Nyam-Osor. The lab's main problem is the kissing number in dimension 5 (open: 40 ≤ τ5 ≤ 43; the upper bound 43 is T. S. Tomar's). Its results include:
- Lean 4 kernel-checked proofs: A(4, arccos 1/3) = 14 ([doi](https://doi.org/10.5281/zenodo.24223088); an independent second proof, as T. S. Tomar proved it first), at most 5 antipodal pairs in a 43-point kissing configuration in R^5 ([doi](https://doi.org/10.5281/zenodo.24267686)), and angle-threshold certificates in R^5 found by OpenAI's GPT-6.3 Astra ([doi](https://doi.org/10.5281/zenodo.25117968)).
- kissing(10) ≤ 552 ([doi](https://doi.org/10.5281/zenodo.24187437)). This was the best bound at the time, superseded 28 Dec 2026 per [Henry Cohn's table of kissing numbers (MIT)](https://cohn.mit.edu/kissing-numbers), which now lists 547 (A. Kravatskiy, 2026). The bound 552 remains valid.
- Rigorous level-2 Lasserre lower bounds, for example ≥ 43.495 at kernel size (16,16), showing this method cannot prove τ5 ≤ 42 at these sizes ([doi](https://doi.org/10.5281/zenodo.25132574)).
- A fully formal Lean 4 proof (core library only, no native_decide) that the level-2 SDP for τ5 at kernel degree (12,12) has value at least 44.195: the program, weak duality, evaluator soundness and positive semidefiniteness are all Lean theorems. To our knowledge this is the first formal lower bound on a Lasserre-type SDP hierarchy value. The number itself was already implied by our exact bound; what is new is that the whole chain is formal ([doi](https://doi.org/10.5281/zenodo.25460068)).
- Two theorems found by OpenAI's Astra 6.3 and checked step by step in the lab. Both are about restricted 5-dimensional configurations, not τ5 itself. A packing whose centres are a lattice and one translate of it, L ∪ (t+L), has at most 40 contacts per sphere, and this is sharp ([doi](https://doi.org/10.5281/zenodo.25774977); version 2 adds prior work, [version 1](https://doi.org/10.5281/zenodo.25480821)). A kissing configuration in R^5 whose only acute angle is 60° has at most 40 points, and the only 40-point cases are D5 and Leech's L5 ([doi](https://doi.org/10.5281/zenodo.25683904); this is version 2, with a sign typo of [version 1](https://doi.org/10.5281/zenodo.25492841) fixed).
- Every kissing configuration in R^5 contains at most 80 triples of points with zero sum, and only D5 has 80. The main argument was found by OpenAI's GPT-6.3 Astra; the lab added the 44-point case, so the proof needs only the published bound τ5 ≤ 44 ([doi](https://doi.org/10.5281/zenodo.25535547)).
- A set of unit vectors in R^5 with no two at an angle strictly between 90° and 120° has at most 40 elements, and only D5 has 40. This is the mirror image of the acute-angle result above ([doi](https://doi.org/10.5281/zenodo.25527789)).
- The step points of M(c), the largest number of unit vectors in R^5 with all pairwise inner products in [c, 1/2]: at most 8 such vectors exist for every c > 0 (while 10 exist at c = 0), the 7-point threshold is exactly 1/2 − 1/(4cos(2π/7)), and the 9-point sets at c = 0 are classified ([v2](https://doi.org/10.5281/zenodo.25649438), with an independent replay of the 8-point certificate; [v1](https://doi.org/10.5281/zenodo.25568120)). A restricted 5D result, not about τ5.
- Every 40-point kissing configuration in R^5 whose far graph (pairs with inner product below −1/2) is bipartite is D5, L5 or Q5: three of the four known 40-point configurations. Computer-assisted; the no-antipodal-pair case is a certified floating-point search, run in two independent implementations ([doi](https://doi.org/10.5281/zenodo.25660129)). Builds on M. Jaswal's uniqueness of the D5 lines. A restricted 5D result, not about τ5.
- Every sphere packing in R^5 whose every contact shell is congruent to D5, L5, Q5 or R5 (the type may vary from sphere to sphere) is one of the Cohn-Rajagopal D3-fibred packings over a planar triangle-square tiling, so it has three independent periods. The proof is by hand, apart from finite checks on the four shells. The theorem was found by OpenAI's GPT-6.3 Astra, prompted by the author, and refereed by AI agents ([doi](https://doi.org/10.5281/zenodo.25673880); first version [10.5281/zenodo.25666830](https://doi.org/10.5281/zenodo.25666830)).
- If at least twenty unit vectors are each the sum of six pairs of points of a five-dimensional kissing configuration, the configuration lies in the D5 roots or is Szöllősi's Q5; the full list has six cases and the threshold is sharp. Uses only the published bound of 44. Found by OpenAI's GPT-6.3 Astra, prompted by the author, and refereed by AI agents ([doi](https://doi.org/10.5281/zenodo.25680433)).
- In R^7 a kissing configuration with no angle strictly between 60° and 90° has at most 126 points, and only E7 has 126; in R^6 the bound is 72, only E6; in R^4 it is 24, only the 24-cell. So every other kissing configuration of these sizes uses such an angle ([doi](https://doi.org/10.5281/zenodo.25586828); version 2, with one context sentence corrected from [version 1](https://doi.org/10.5281/zenodo.25585297)). Not about τ5.
- In a sphere packing of R^6 whose centres are a lattice and one translate of it, every sphere touches at most 72 others; this is sharp, both for E6 and for Leech's non-lattice packing. It is the 6D analogue of the 5D two-translate theorem above. Version 2 adds the equality case: 72 contacts occur only for E6 and for Leech's packing ([v2](https://doi.org/10.5281/zenodo.25587729), [v1](https://doi.org/10.5281/zenodo.25586936)).

---

## 1. Reduction to a one-parameter family

**Eremenko–Hayman** ([Michigan Math. J. 46 (1999)](https://arxiv.org/abs/0805.2295)):
- **Lemma 4:** a maximiser of $\ell(E(p))$ over monic degree-$n$ polynomials exists.
- **Lemma 5:** some maximiser has all of its critical points on $E(p)$, i.e. all of its critical values lie on the unit circle $\mathbb T$.

(This is also Proposition 1.2 in Tao's paper.)

Length is unchanged by translating $z$ and by replacing $p(z)$ with $\omega^{-n}p(\omega z)$ for $|\omega|=1$. So for $n=3$ we may assume $p(z)=z^3+az+b$.

**The double-critical-point case.** If $p$ has a double critical point, then $a=0$ and $p=z^3+b$ with $|b|=1$. This is a rotated copy of $z^3-1$.

**The two-critical-point case.** Otherwise the critical points are $\pm c$ with $c^2=-a/3$, and $p(\pm c)=b\pm\tfrac{2a}{3}c$.
- Rotating, we may take the critical values to be $e^{\pm i\theta/2}$ with $0<\theta\le\pi$.
- Solving gives
  $$
  p_\theta(z)=z^3+az+b,\qquad b=\cos\tfrac\theta2,\qquad a^{3/2}=\alpha:=\tfrac{3\sqrt3}{2}\sin\tfrac\theta2\in(0,\tfrac{3\sqrt3}{2}].
  $$
- The three cube-root choices for $a$ give the same polynomial up to $z\mapsto e^{2\pi i/3}z$.

**Conclusion of the reduction.** It suffices to prove
$$
L(\theta):=\ell(E(p_\theta)) < L_0:=\ell(E(z^3-1))\qquad(0<\theta\le\pi). \tag{$*$}
$$
Then the maximiser from Lemma 5 is (a rotation and translation of) $z^3-1$, and every monic cubic has length at most $L_0$.

## 2. Length formula and rescaling

**Length formula.** Away from the finitely many critical points, $p$ maps $E(p)$ 3-to-1 onto $\mathbb T$ and stretches arc length by the factor $|p'|$. So
$$
\ell(E(p))=\int_{-\pi}^{\pi}\sum_{p(z)=e^{it}}\frac{dt}{|p'(z)|}.
$$
For $p_0=z^3+1$ this is $\int|e^{it}-1|^{-2/3}dt=L_0$.

**Rescaling.** Put $z=\sqrt a\,\zeta$ and $e^{it}=b+\alpha\eta$, so that $p_\theta(z)=\alpha(\zeta^3+\zeta)+b$. Then
$$
L(\theta)=\sqrt a\int_{C_\alpha}h(\eta)\,|d\eta|,\qquad h(\eta):=\sum_{\zeta^3+\zeta=\eta}\frac1{|3\zeta^2+1|},
$$
where $C_\alpha$ is the circle $|b+\alpha\eta|=1$.
- $C_\alpha$ passes through the two critical values $\pm i\sigma$ of $q(\zeta)=\zeta^3+\zeta$, where $\sigma=2/(3\sqrt3)$.
- The critical angle $t_c=\theta/2$ satisfies $\sin t_c=\alpha\sigma$ and $b=\cos t_c$.

## 3. The cusp at $\theta=0$ and the exact constant $2D$

**The cusp.** As $\theta\to0$, $L(\theta)=L_0-2D\sqrt a+o(\sqrt a)$ (numerically, the error looks like $O(a^3)$), with $2D=0.938307085876\ldots$,
where
$$
D=\int_{-\infty}^{\infty}\Big(\tfrac{2}{\sqrt3}-\sqrt{1+\tfrac{x^2}{3(1+x^2)}}\Big)dx .
$$

**Geometric meaning.** $2D$ is the length deficit of the hyperbola $3y^2-x^2=1$ against its asymptotes. Near the origin, $E(p_\theta)$ looks like $\sqrt a\cdot\{\operatorname{Re}(\zeta^3+\zeta)=0\}$, which is the imaginary axis plus that hyperbola. For $\theta=0$ it looks like three lines through $0$ instead.

Because of this cusp, $L$ has infinite slope at $\theta=0$, so naive Lipschitz-based checks cannot certify a neighbourhood of $z^3-1$. We avoid the problem with an exact identity that is regular at $\alpha=0$.

**The regular identity.** Parametrise $C_\alpha$ by
$$
\eta=\eta_0(\tau)+\varepsilon,\qquad \eta_0(\tau)=\frac{i\tau}{1-i\alpha\tau/2},\qquad \varepsilon=\frac{1-b}{\alpha}=\frac{4\alpha/27}{1+b},\qquad \tau\in\mathbb R,
$$
which is the Cayley substitution $t=2\arctan(\alpha\tau/2)$, with $|d\eta|=w(\tau)\,d\tau$ and $w=1/(1+\alpha^2\tau^2/4)$. Then
$$
G(\alpha):=\frac{L_0-L(\theta)}{\sqrt a}=2\int_0^\infty\Big[|\eta_0(\tau)|^{-2/3}-h(\eta_0(\tau)+\varepsilon)\Big]w(\tau)\,d\tau ,
$$
and $G(0)=2D$. Condition $(*)$ is equivalent to $G(\alpha)>0$ for $0<\alpha\le 3\sqrt3/2$.

## 4. Rigorous verification

All numerics use ball arithmetic (Arb, through python-flint 0.9, 80-bit precision). Only upper bounds on $h$ are ever needed.

**(a) Root enclosures.** For a complex ball of values $\eta$:
- each root of $\zeta^3+\zeta=\eta$ is enclosed in a box proven by the Krawczyk test to contain a root for every $\eta$ in the ball;
- the three boxes are checked to be disjoint, so they hold all three roots;
- then $h\le\sum 1/\min|3\zeta^2+1|$ over the boxes.

**(b) Near a critical value** ($|\eta-i\sigma|\le d$), using $q(\zeta)-i\sigma=(\zeta-c)^2(\zeta+2c)$ with $c=i/\sqrt3$ and Rouché on two small disks:
$$
h(\eta)\le \frac{2K_1}{\sqrt{|\eta-i\sigma|}}+K_3,
$$
with explicit $K_1\approx 3^{1/4}/(2\sqrt3)$ and $K_3\approx1/3$. This integrable bound covers a short window on each side of the critical parameter.

**(c) Tail lemma.** For $|\eta|\ge R$:
$$
|h(\eta)-|\eta|^{-2/3}|\le C(R)\,|\eta|^{-2},
$$
with $C(16)\le 0.444$. The proof uses Rouché around $u-\tfrac1{3u}$ ($u^3=\eta$), with radius $1/(60|u|^5)$, plus the cancellation $\sum_k \operatorname{Re}(u_k^{-2})=0$.

**(d) Part 1** (`part1_small_alpha.py`), for $\alpha\in[0,0.02]$ (40 boxes). Here $G$ is bounded below by:
- an exact lower bound for the $|\eta_0|^{-2/3}$ term;
- minus adaptive upper bounds (a)/(b) on $[0,\tau_c+16]$;
- minus the tail (c).

The result is $G(\alpha)\ge 0.72>0$ on every box. The true value is about $0.938$.

**(e) Part 2** (`part2_large_alpha.py`), for $t_c\in[\arcsin(0.02\sigma),\pi/2]$, i.e. $\alpha\in[0.02,3\sqrt3/2]$, in 536 geometric boxes in $t_c$ (ratio 1.01, run as 4 contiguous chunks split at the values in `cuts.txt`; no box needed splitting). Here
$$
L(\theta)=\frac2a\int_0^\pi h(\eta(t))\,dt
$$
is bounded above by (a) and (b). The variable is written relative to $t_c$, as $\eta-i\sigma=e^{it_c}(e^{i(t-t_c)}-1)/\alpha$, which avoids the dependency blow-up near the critical value. Every box gives $L\le$ (upper bound) $<L_0$.

**(f) Sanity checks** (`sanity_checks.py`). Random floating-point tests of lemmas (b) and (c) and of the enclosures (a).

**Results of the run (17 Oct 2026):** Part 1: $G(\alpha)\ge0.7234$ on all 40 boxes. Part 2: every one of the 536 boxes gives $L\le 9.1411<L_0=9.17972\ldots$ (the closest box is at $\alpha\approx0.02$). Logs are in `logs/` (the chunk logs print `pi/2` as the end of every chunk; each chunk actually ends at the next value in `cuts.txt`). To reproduce: `pip install python-flint==0.9.0 numpy mpmath`, then `python3 part1_small_alpha.py 0.02 40` and `python3 part2_large_alpha.py 0.02 1.01` (single process, about 80 min).

## 5. What this does and doesn't show

**Shows.** $z^3-1$ maximises the lemniscate length among monic cubics, so the conjecture holds in degree 3.

**Also shows.** Among cubics whose critical values lie on $\mathbb T$, $z^3-1$ is the unique maximiser up to rotation and translation.

**Does not show.**
- Uniqueness among *all* maximisers. Lemma 5 produces only one maximiser of that form.
- Anything for degree $\ge4$. There the same reduction gives a $(n-2)$-parameter family with several combinatorial types.

**Dependence.** The proof relies on Eremenko–Hayman Lemmas 4–5, which use quasiconformal deformations.

## Files

| file | role |
|---|---|
| `rigorous_common.py` | Krawczyk root enclosures, near-critical bound (b) |
| `part1_small_alpha.py` | region $\alpha\le0.02$, tail lemma (c) |
| `part2_large_alpha.py` | region $\alpha\ge0.02$ |
| `sanity_checks.py` | independent float checks of the lemmas |
| `tests/` | fast unit tests of the ball-arithmetic helpers, with controls that must fail |
| `ci/` | pass/fail wrappers used by continuous integration |
| `.github/workflows/verify.yml` | reruns the verification on GitHub Actions |
| `CITATION.cff` | how to cite this repository |
| `explore3b.py`, `proto_G.py` | non-rigorous exploration ($L(\theta)$ table, $G(\alpha)$) |
| `logs/` | full output of the verification runs |
| `paper/main.pdf`, `paper/main.tex` | written proof (4 pages) |

---

## Licence

Code in this repository is released under the [MIT License](LICENSE). Contributions and bug reports are welcome as GitHub issues or pull requests.
