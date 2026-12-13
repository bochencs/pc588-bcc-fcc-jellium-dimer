# Uniform separation of the optimized nearest-neighbor dimer families

Write $G(r_s)=r_s(E_F^*(r_s)-E_B^*(r_s))$, with the two lattice energies minimized **independently** over $0\le\lambda\le0.9$. The official certificate gives

$$
G(r_s)\ge0.00007916825162699421\qquad(100\le r_s\le150).
$$

The second part of this proof encloses the actual minimum over the band between
`0.00008016193022686887367696985938439496473061` and
`0.00008016193022686887367696985938439496473062`.
These are different statements: the checker uses one common trial correlation in its comparison, not a numerical minimization of both branches.

## 1. Identifying the lattice-dependent terms

Use the spinless periodic Coulomb trial states of PC-000588 in Hartree units. Each site carries an orbital proportional to $(1-|x|^2/a^2)_+^2$ with $a=2r_s^{3/4}$. The squared pair amplitude multiplies the independent density by $1+\lambda UV$, where $U,V$ are the two displacements projected along the bond in units of $a$. The factor is positive and leaves each marginal unchanged by symmetry. The supports are disjoint since $2a/r_s\le4/\sqrt{10}<(\pi\sqrt3)^{1/3}$. Thus antisymmetrization introduces no overlap terms. At zero correlation, the site kinetic energy and the spherical smearing correction are common to both lattices: the difference of point energies is $(M_F-M_B)/r_s$.

The projected density is proportional to $(1-U^2)^5$ on $[-1,1]$. Integration of its even moments gives

$$
m_0=1,\qquad m_{k+1}=m_k\frac{2k+1}{2k+13}.
$$

Differentiating the pair amplitude adds $\lambda^2\mathbb E[V^2/(1+\lambda UV)]/(8a^2)$ per electron. The mixed terms vanish by oddness in the partner coordinate. Expanding the denominator and retaining even moments gives the kinetic series below. The signed density $U f_a^2$ is a pure dipole of moment $a/13$ along the bond. The axial dipole interaction per pair is $-2\lambda(a/13)^2/d_L^3$; divide by two for the energy per electron. No inter-dimer contribution changes. Using $d_B^3=\pi\sqrt3\,r_s^3$ and $d_F^3=(4\pi\sqrt2/3)r_s^3$ gives

$$
F_L(t)=K(t)-Q_L t,\quad K(t)=\sum_{k\ge0}c_k t^{2k+2},\quad c_k=\frac{m_km_{k+1}}{32},
\quad Q_B=\frac4{169\pi\sqrt3},\quad Q_F=\frac3{169\pi\sqrt2}.
$$

The correlation energy is $r_s^{-3/2}F_L(t)$. Let $f_L=\min F_L$. Then

$$
G(r_s)=M_F-M_B+\frac{f_F-f_B}{\sqrt{r_s}}.
$$

All differentiated series used here converge uniformly on $[0,0.9]$. In particular $K''(t)\ge2c_0=1/208$, so each branch has a unique minimizer.

## 2. The common-trial certificate and its limit

Since $Q_B>Q_F$, using the FCC minimizer $\lambda_F^*$ as a BCC trial gives

$$
f_F-f_B\ge (Q_B-Q_F)\lambda_F^*.
$$

It suffices to prove $K'(p)\le Q_F$ for a grid point $p$, since then $p\le\lambda_F^*$. The decreasing coefficients bound the derivative after $n$ exact terms by

$$
U_n(p)=\sum_{k<n}(2k+2)c_k p^{2k+1}+
2c_n p^{2n+1}\frac{n+1-np^2}{(1-p^2)^2}.
$$

This is the sum of the geometric derivative tail with every omitted coefficient replaced by $c_n$. The generator uses exact fractions, bracketing $\pi$ by the alternating series in $16\arctan(1/5)-4\arctan(1/239)$ and $\sqrt2$ by an integer square root on a $10^{-45}$ grid. The arctangent identity follows by the tangent addition formula and the angles' ranges. Binary search on the $10^{-12}$ grid gives the consecutive points

$$
p=0.813426975738,\qquad p'=0.813426975739.
$$

At $p$, $U_{32}(p)<Q_F$. At $p'$ even the first 32 terms **without** the tail exceed $Q_F$. These strict rational comparisons show that no larger tick can work, regardless of the allowed term count. The resulting lower bound is

$$
M_F-M_B+\frac{p(Q_B-Q_F)}{\sqrt{150}}.
$$

For fixed shell count the checker's bound is nondecreasing in the tick. The kinetic term count only controls acceptance. Running every allowed shell count at the maximal tick shows that 8 through 12 tie at the best returned score (see `log.md`). Increasing the official score would require a different comparison rule, not a larger parameter within this schema.

## 3. Independent Madelung calculation

For the supplemental result, use covolume-one BCC vectors $2^{-2/3}m$ with the three integer coordinates of equal parity, and FCC vectors $2^{-1/3}m$ with even coordinate sum. The two lattices are dual. The constant terms of their Ewald sums cancel and the reciprocal sums exchange lattices. Thus with $u=\pi r^2$ and

$$
H(r)=\frac{\operatorname{erfc}(\sqrt u)}r-\frac{e^{-u}}u,
$$

the Madelung difference is $\tfrac12(3/(4\pi))^{1/3}$ times the **FCC minus BCC** sum of $H$ over nonzero vectors. This combined kernel is evaluated independently of the official separate real and reciprocal enclosures.

For $u\le120$ combine the two Taylor series first:

$$
H(r)=\frac1r-\frac1u-\sum_{j\ge0}\frac{(-u)^j}{j!(j+1)(2j+1)}.
$$

The ratio of consecutive terms is $-u(2j+1)/((j+2)(2j+3))$. After 512 terms the remainder of the sum lies between zero and the first omitted positive term, since the magnitudes then decrease. For larger arguments, bounding the Gaussian tail integral by inserting $t/\sqrt u\ge1$ on $t\ge\sqrt u$ gives $-e^{-u}/u\le H(r)\le0$.

Enumerate through integer sup norm 12. On shell $m\ge13$ there are at most $24m^2+2\le26m^2$ sites before parity filtering, and $u\ge3m^2/4$ on either lattice. Each omitted sum lies in $[-T,0]$, where

$$
T=\frac{104}3\frac{\exp(-3\cdot13^2/4)}{1-\exp(-3\cdot27/4)}.
$$

Their difference is therefore in $[-T,T]$. With outward interval arithmetic at 115 decimal digits, the final classical gap lies strictly between
`0.00005564048665682926875766682800926087879536` and
`0.00005564048665682926875766682800926087879537`.

## 4. Using both minima instead of a common trial

The common trial misses the further decrease of $F_B$ between the FCC and BCC minimizers. `verify_gap.py` locates a candidate $t$ for each branch with an ordinary numerical root finder, then treats that candidate as a rational grid point. No correctness property of the root finder is assumed. At $n=256$ the two positive remainders for $K$ and $K'$ are bounded by

$$
T_0=\frac{c_n t^{2n+2}}{1-t^2},\qquad
T_1=\frac{2T_0}{t}\left(n+1+\frac{t^2}{1-t^2}\right).
$$

Evaluate both partial sums by interval Horner recurrences. Strong convexity gives, for every allowed $z$,

$$
F_L(z)\ge F_L(t)+F'_L(t)(z-t)+\frac{(z-t)^2}{416}.
$$

Minimizing the quadratic over the real line and using $t$ as a trial point proves

$$
F_L(t)-104|F'_L(t)|^2\le f_L\le F_L(t).
$$

The derivative increases at rate at least $1/208$, so the root lies within $208|F'_L(t)|$ of $t$ whenever the resulting interval is interior, as verified here. The enclosures are

$$
\begin{aligned}
0.813426975738095589270 &< \lambda_F^* < 0.813426975738095589271,\\
0.881990704311170151435 &< \lambda_B^* < 0.881990704311170151436.
\end{aligned}
$$

The intervals give $f_F-f_B>0$, so $G$ decreases throughout the band and its minimum occurs at $r_s=150$. Substitution of both enclosed minima and the classical gap gives the two-sided bound at the start. The script verifies the displayed decimal endpoints by strict interval comparisons.

This is a relative variational ordering of two specified dimer families, not the universal lower-bound problem PC-4731. Comparing two trial energies cannot show that either one minimizes the full Hamiltonian, or that a positive-temperature BCC phase exists.
