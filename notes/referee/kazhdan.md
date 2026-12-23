# Referee summaries for `notes/kazhdan.md`

Two independent automated referees, neither told the author's verdict. The first read Sections 1–5 and the second Section 5b. Their findings and the changes made are recorded below; the same text is Sections 8 and 8b of the note.

## First referee (Sections 1–5)

An independent automated referee (no verdict given) read Sections 1–5 against the definitions and the cited sources.

Verdict: **no fatal error.** Lemma 1.1, Theorem K1 (with Kneser–Fan's hypotheses checked against Sion's text), Corollaries K1.1–K1.3, Theorem K2 and Corollary K2.1 (hypotheses of Theorem 3 of `near_converse.md` checked, including "for every ω"), Theorem K3 parts 1–3 and Proposition K4(1) were judged correct. The referee brute-forced K3(2) in exact arithmetic for all $k/(2^i3^j)$ with $i\le8$, $j\le6$ (minimum of $S$ exactly $2$), tested the counting claim of K3(3) on 200 000 random cases, and evaluated the K3(3) measure with exact rational atoms for small parameters (the proved bound holds).

Findings and what was done:
- **Serious (F1):** K4(2) cited Badea–Grivaux Prop. 5.4 with the constant $1-\tilde\delta^2/2$, but their printed proof gives only $\sqrt{1-\tilde\delta^2/2}$. Fixed: K4(2) now has a self-contained proof of $\mathrm{Re}\,\hat\mu(j)\le1-\tilde c/2$ and $|\hat\mu(j)|\le\sqrt{1-\tilde c/2}$, labelled (a), with a remark; Section 0 changed accordingly.
- **Minor:** missing hypothesis $\Phi(\sigma_n)\to0$ in the Section 0 summary of K2 (fixed); "doubly exponentially" in the assessment made precise (escape slower than every doubly exponential rate); "attained" replaced by "sharp (approached)"; the LP-dual comparison corrected to the normalised restriction to 6-adic atoms, with the attribution sentence labelled (c); the operator table clarified (line 3 trivially implies line 2's inequality; it is the left-column statements that are unrelated); "for all large $M$".
- **Cosmetic:** Lemma 1.1 attributed as standard; notation clash σ/Schnirelmann density removed; one sentence on Fatou with a continuous parameter; "counterpart" replaced by "analogue", noting that BG's class is disjoint and their 1/2 is open there; section numbers and the $I_0$ used in Section 7 stated.
- The referee obtained $1.348$ instead of $1.422$ for $N=24$ with a different $I_0$ and a box that is a lower bound; this is a (d) item and does not affect the proofs.

## Second referee (Section 5b)

A second independent automated referee (no verdict given) re-derived Section 5b. Verdict: **no fatal or serious error.** It checked K5(1)–(3), K5.1 and K5.2 line by line, tested K5.2(1) numerically on all $N\le4000$ and all cosets (minimum of $(1-\mathrm{Re}\,\eta)\log_2N$ is $2.90$, at $N=5$) and reproduced $\max_{N\le3000}\rho_N=0.16419$. Findings, all fixed: (E$_{\rm per}$) as literally written in idea_A is false for non-unit $k$ (now stated for units, with a footnote); the class in K5(3)(ii) described by eigenvectors rather than spectrum; a ceiling in the (i)$\Rightarrow$(iv) step; K5.1 credited to idea_A A2 + Theorem 3 (not new in substance); "converse" changed to "partial converse"; Downarowicz–Huczek's shadow concentrations described as they do; placeholders and cross-references filled.


## Third referee (Section 5c)

No fatal error. All table entries were re-run and matched. The residue enumeration (pre-periods included), the symmetrisation and the reported maximum were checked, and one returned measure was verified against all h = 2^a3^b with a, b < 400 in exact residue arithmetic. Three serious findings, all about wording, were fixed:
- the claim about which moduli were tested;
- "the constant is decided near the axes", now "the method loses the factor 2 only there";
- the pointwise vs uniform form of the sufficient condition for P23.

Minor findings, also fixed: the Ruzsa citation; known non-essential Kazhdan sets ({2^k+k}); the S_L count (now S_L^+); the papers searched; the rate in Q; floating point vs certificate; the constants (1−ε)²; v ≥ 1 in 3^{2^v} ≡ 1+2^{v+2}.
