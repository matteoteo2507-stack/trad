---
titolo: "Valutare previsioni di volatilita' e correlazione con proxy imperfetti: passi alla lettera da 6 paper (richiesta di I3)"
tipo: fonte
creato: 2026-11-29
fonte: "6 PDF portati da Matteo il 29/11 (scaricati da lui; la richiesta era stata scritta per Comet, che non ha potuto leggerli tutti)"
stato: quarantena
---

# Proxy imperfetti, correlazioni e perdite: passi alla lettera (29/11)

> **Cos'e'.** La richiesta della sessione di I3 (dopo che N1 ha rifiutato, DECISIONS 2026-11-29 (5)): trovare **sul
> testo** se una perdita di Stein sulla correlazione realizzata R e' giustificata nonostante la distorsione di Jensen,
> e cosa dicono le fonti su proxy distorti, correlazioni e valutazione economica. Matteo ha scaricato i paper che ha
> trovato; questa nota copia **alla lettera** i passi richiesti (inglese originale, pagina, equazione, proposizione,
> nota), scrive "non presente" dove il passo non c'e' e "non accessibile" per i paper che mancano. Le parti "Cosa vuol
> dire" sono **lettura di Claude**, separate dalle citazioni e in quarantena.
>
> **Come si legge.** Le formule sono trascritte dall'estrazione del testo; quelle di Engle-Colacito e di
> Fleming-Kirby-Ostdiek sono state ricopiate dall'**immagine della pagina**, perche' l'estrazione perdeva i simboli.
> **Le pagine sono quelle stampate della versione letta**, che per quattro paper e' una **versione di lavoro**: numeri di
> pagina, di equazione e di nota possono differire dall'articolo pubblicato. I PDF stanno in
> `magazzino/fonti/sorgenti/paper_valutazione_correlazioni_2026-11-29/` (fuori da git: il repo e' pubblico e i PDF sono
> protetti da copyright, Matteo 29/11).

## Versioni lette e paper mancanti

| paper richiesto | versione letta | file |
|---|---|---|
| Buccheri, Reno', Vocalelli (2025), *J. Econometrics* 251, 106068 | **versione di lavoro SSRN 4628161 del 26/07/2024** (non la pubblicata) | `buccheri_reno_vocalelli_2024-07_wp_ssrn4628161.pdf` |
| Patton (2011), *J. Econometrics* 160(1), 246-256 | **versione di lavoro dell'08/08/2006** (SSRN 932890) | `patton_2006-08_wp_ssrn932890.pdf` |
| Patton, Sheppard (2009), *Handbook of Financial Time Series* | **versione di lavoro del 29/10/2007** (il 27/11 era stata letta la OMI02/07: pagine diverse, vedi sotto) | `patton_sheppard_2007-10_wp.pdf` |
| Hansen, Lunde (2006), *J. Econometrics* 131, 97-121 | **versione di lavoro di aprile 2004** (SSRN 388600) | `hansen_lunde_2004-04_wp_ssrn388600.pdf` |
| Engle, Colacito (2006), *JBES* 24(2), 238-253 | **versione pubblicata** (pagine 238-253) | `engle_colacito_2006_jbes.pdf` |
| Fleming, Kirby, Ostdiek (2001), *J. Finance* 56(1), 329-352 | **versione di lavoro del 19/01/2000** (SSRN 205676) | `fleming_kirby_ostdiek_2000-01_wp_ssrn205676.pdf` |
| Laurent, Rombouts, Violante (2013), *J. Econometrics* 173(1) | **non accessibile** (la pubblicata). La versione di lavoro CIRANO 2009s-45 e' stata letta il 27/11: [`verifica_fonti.md`](../codice/struttura/esiti/verifica_fonti.md) | — |
| Engle, Kelly (2012), *JBES* 30(2) | **non accessibile** | — |
| Golosnoy, Gribisch, Liesenfeld (2012), *J. Econometrics* 167(1) | **non accessibile** | — |
| Hansen, Lunde, Voev (2014), *J. Applied Econometrics* 29(5) | **non accessibile** | — |
| Pan, "Evaluating Correlation Forecasts Under Asymmetric Loss" | **non accessibile** | — |

---

## 1. Buccheri, Reno', Vocalelli — "Taking advantage of biased proxies for forecast evaluation" (WP 26/07/2024)

Pagine stampate = pagine del PDF.

**(a) Definizione di affidabilita' del proxy e ipotesi sulla distorsione**

- Impostazione, p. 5: "Let θt : Ω→I ⊆ R be a target variable not observable by the econometrician and let xt, yt : Ω→I
  be two forecasts of θt. We denote by Ft ⊆ A a time-t filtration such that θt is Ft−1-measurable, and by F̃t ⊂ Ft a
  time-t filtration observable by the econometrician such that xt, yt are F̃t−1-measurable." (p. 5-6)
- Assumption 2.1, eq. (4), p. 8: "The econometrician is provided with a vector of K proxies of the following form
  θ̃t := θt + qt + ηt, (4) where θ̃t = [θ̃(1)t, θ̃(2)t, ..., θ̃(K)t]′ is a K × 1 vector of proxies such that
  E[θ̃t − θt|Ft−1] = E[qt|Ft−1], θt := ιθt, with ι being a K dimensional vector of ones, qt is a K dimensional
  covariance stationary process, and ηt is a K × 1 vector of martingale difference sequences such that
  E[ηtη′t|Ft−1] = Σt."
- Assumption A.1, p. 36: "E[ℓt+sη′t|Ft−1] = 0, ∀s ≥ 0."
- Definizione 2.1, eq. (18)-(19), p. 12: "ψT,k := µT,k − µT, k = 1, ..., K (18) where µT is defined in Eq. (6) and
  µT,k := 1/T Σ_{t=1}^T ∆L(θ̃(k)t, xt, yt). [...] Definition 2.1. We say that θ̃(p)t is more reliable than θ̃(q)t if
  P(|ψT,p| < c) ≥ P(|ψT,q| < c), (19) for any c > 0."
- p. 12: "While robustness is a feature of the loss function, reliability is a feature of the proxy."
- **La distorsione puo' dipendere dal valore vero?** Si', nella simulazione, eq. (33) e p. 19: "q(2)t = λθt [...] The
  bias term of the first proxy, q(1)t is time varying, persistent and independent of θt. The bias term of the second
  proxy, q(2)t, is perfectly correlated with θt. These modeling choices for the biases reflect common situations in
  practice (e.g. when measuring GDP or conditional variance)."
- **Dalle previsioni?** p. 20-21: "The ranking obtained with the proxy with dependent bias is heavily distorted, as
  predicted by our theory since in this case µ(2)T → µ + ℓ(2). This is due to the fact that the bias of θ̃(2)t is also
  correlated with the two forecasts and, therefore, it is not possible to factorize E[∆C(xt, yt)q(2)t]. Thus, the
  empirical ranking is an inconsistent estimate of the true ranking, even if the two forecasts feature the same
  unconditional mean."
- Nota 1, p. 6: "We present the theory for one-step-ahead forecasts. The extension of our results to the case of
  multi-step-ahead forecasts is immediate if the time t − 1 filtration is replaced with a t − j filtration, with j > 1."

**(b) Quando l'ordinamento col proxy distorto coincide con quello sul valore vero**

- Proposition 2.2, eq. (11)-(12), p. 10: "Under the ergodicity assumption that plimT→∞ ℓT = ℓ, we have
  plimT→∞ α∗′T ℓT = 0. (11) A straightforward consequence of Proposition 2.2 is that plimT→∞ µT(α∗) =
  plimT→∞ (µT + α∗′T ℓT + α∗′T εT) = µ. (12) Therefore, in population, the class of loss functions introduced by
  Patton (2011b) remains robust, according to the criterion in Eq. (2), when the optimal proxy computed using Eq. (10)
  is employed as a proxy of the target variable, regardless of the magnitude of the biases qt. Note, in particular,
  that this is true even when all the K proxies are biased."
- Proposition 2.1, eq. (10), p. 9-10: "Let Assumption A.1 in Appendix A, and Assumption 2.1 hold, and let L(·,·) be any
  robust loss function as defined in Eq. (3). Then, the solution of the optimization problem in Eq. (9) is given by
  α∗T = (Ω + Γ + Tℓℓ′)⁻¹ι / ι′(Ω + Γ + Tℓℓ′)⁻¹ι (10) where Ω is a K × K matrix with the ij-th defined as
  ωij = E[∆C(xt, yt)²Σt,ij], [...] Γ = Σ_{ν=−(T−1)}^{T−1} (1 − |ν|/T) Γν, with Γν denoting the ν-th autocovariance of the
  process ℓt = ∆C(xt, yt)qt, and ℓ = E[ℓt]."
- Decomposizione, eq. (7)-(8), p. 9: "µT(α) = µT + α′ℓT + α′εT, (7) where ℓT := 1/T Σ ∆C(xt, yt)qt,
  εT := 1/T Σ ∆C(xt, yt)ηt. (8)"
- Eq. (22), p. 13: "E[ψt(α)] = α′ℓ, (22) where α′ℓ is the distortion induced by the bias term in the ranking
  evaluation."
- Theorem 2.4, eq. (24), p. 13: "Let Assumption 2.1 and Assumptions A.1, A.2, A.3a, A.3b in Appendix A hold. Let L(·,·)
  be a loss function in the class defined in Eq. (3). Then P(|ψT(α)| < c) = 2Φ(c / √E[ψT(α)²]) − 1 + O(T^−δ) +
  O(||ℓ||²) (24)".
- Proposition 2.5, eq. (25), p. 14: "Under the assumptions of Theorem 2.4, the vector of weights α̈T maximizing the
  leading terms in Eq. (24) reads α̈T = α∗T = (Ω + Γ + Tℓℓ′)⁻¹ι / ι′(Ω + Γ + Tℓℓ′)⁻¹ι".
- Remark 1, p. 14: "In practical situations, ℓ is small. This is true even if the proxy bias is large. Indeed, the
  bias qt that enters the distortion term ℓ = ∆C(xt, yt)qt of the loss function in Eq. (22) is "moderated" by the
  ∆C(xt, yt) term. This term gauges the distance between the two forecasts and is typically small."
- **Remark 2, p. 14** (il solo caso in cui un proxy distorto da solo conserva l'ordinamento): "In the case of the MSE,
  we have ∆C(xt, yt) = yt − xt and therefore E[∆C(xt, yt)] = 0 if the two forecasts have the same unconditional mean.
  Under the assumption that ∆C(xt, yt) is orthogonal to qt, we thus have ℓ = 0 provided that E[∆C(xt, yt)] = 0,
  regardless of the magnitude of the elements of the vector bias qt. In this circumstance, the class of loss functions
  of Patton (2011b) is robust in the sense of Eq. (2) even when using a biased proxy of the target variable. Thus, MSE
  is always robust as long as the two competing forecasts have the same unconditional mean and their difference is
  orthogonal to the bias."
- **Remark 3, eq. (29), p. 17** (un proxy distorto generico): "For generic, non-optimal, biased proxies (α ≠ α∗T), the
  sample mean of the loss differentials converges asymptotically to the following normal distribution
  √T(µT(α) − µ − α′ℓ) →d N(0, σ²∞(α)). (29) Since the asymptotic distribution is not centered around the true ranking
  µ, the Diebold and Mariano (1995) test can be performed only under the assumptions that α′ℓ = 0. When α′ℓ ≠ 0, the
  Diebold and Mariano (1995) test cannot be performed with a generic biased proxy, as it leads to a wrong assessment
  of the predictive accuracy of two forecasts."
- Proposition 2.6, eq. (27)-(28), p. 16-17: "Let Assumption 2.1 and Assumption A.4 in Appendix A hold. Let L(·,·) be a
  loss function in the class defined in Eq. (3). Then √T(µT(α∗T) − µ) →d N(0, σ²∞(α∗T))." Statistica: "S = µT(α∗T) /
  √(σ̂²∞(α∗T)/T)" con varianza stimata "by taking the sample variance of the empirical loss differentials".
- Stima dei pesi, p. 10: "Thus, for this procedure to be implemented, we need estimates of the bias and the covariance
  matrix of the noise vector."

**(c) Proxy funzioni non lineari di proxy non distorti; correlazioni; matrici di covarianza o di correlazione**

**Non presente.** La teoria e' scalare (θt a valori in I ⊆ R, p. 5); "correlation" compare solo per la correlazione fra
gli errori di previsione della simulazione (p. 24: "C[ς1,t, ς2,t] = 0.5") e fra distorsione e valore vero (p. 19); le
"covariance matrix" sono quelle del rumore dei proxy (p. 5, 10, 26). Nessuna frase su funzioni non lineari di proxy
non distorti.

**(d) "Con una perdita robusta alla Patton l'ordinamento e' consistente per E[proxy | informazione] invece che per il
valore vero"**: **non presente** con queste parole. Il testo piu' vicino e' la decomposizione (7)/(22) e il Remark 3
sopra: con un proxy distorto il differenziale converge a µ + α′ℓ, non a µ.

**Altro nel paper (per dopo)**: Example 2, p. 7-8 (RV a 10 secondi distorta dal rumore di microstruttura, RV a 5
minuti non distorta); Lemma B.1, eq. (B.7), p. 45: covarianza fra due RV a frequenze diverse "= 2∆2IQt / k" con
k = M1/M2; applicazione HAR contro HARlog su 24 titoli (2014-2022, 251 giorni di valutazione), tabella 3, p. 32: media
dei p-value del DM 0,112 col proxy non distorto, 0,089 col proxy combinato; appendice C.3 con QLIKE.

## 2. Hansen, Lunde — "Consistent Ranking of Volatility Models" (WP aprile 2004)

Pagine stampate = pagina del PDF − 1.

**Ipotesi sul proxy, condizione sufficiente sulla perdita, convergenza**

- Introduzione, p. 1: "It is well-known that the substitution of σ̃²t for σ²t leads to an expected loss, E[L(σ̃²t, ht)],
  that is unlikely to equal E[L(σ²t, ht)], (this will typically follow by the Jensen inequality)."
- p. 2: "We shall refer to the discrepancy between the empirical preordering and the approximate preordering as the
  sampling error. [...] The potential discrepancy between the true preordering and the approximate preordering is more
  severe and we refer to this as the objective-bias. Since the objective-bias is entirely due to (the distribution of)
  the measurement error, σ̃²t − σ²t, this aspect is highly unfortunate for obvious reasons."
- **Assumption 2, p. 6**: "Let θt and θ̃t denote two (possibly random) variables. (i) For all X ∈ A, it holds that
  Lt(Xt) a.s.= L(θt, Xt) and L̃t(Xt) a.s.= L(θ̃t, Xt), where θ̃t is a proxy for θt, t = 1, 2, . . . . Define
  ηt ≡ θ̃t − θt and let {Ft} be a filtration, such that for all X ∈ A, it holds that Xt and θt are Ft−1-measurable,
  t = 1, 2, . . . . (ii) Either, (a) L′(θ, X) ≡ ∂L(θ,X)/∂θ exists and does not depend on X; or (b) L′′(θ, X) ≡
  ∂²L(θ,X)/∂θ∂θ′ exists, does not depend on X, and {ηt, Ft} is a martingale difference sequence."
- p. 6: "Assumptions 2 (ii.a) and 2 (ii.b) are assumptions about the functional form of L, which correspond to a linear
  and a quadratic form, respectively. The linearity, (ii.a), is unlikely to be satisfied in practical application,
  whereas the quadratic requirement is satisfied in some cases."
- **Theorem 2, p. 7**: "Under Assumptions 1 (i-ii) and 2 the true and the approximate preorderings, ⪰ and a⪰, are
  equivalent. Assumptions 1 (i-ii) and 2 (i) alone are not sufficient conditions for ⪰ and a⪰ to be equivalent."
- Dimostrazione del Teorema 2, caso (ii.a), p. 18-19: "Since the last term does not depend on Xt under Assumption
  (ii.a), it holds that E[L(θ̃t, Xt)] − E[L(θ̃t, Yt)] = E[L(θt, Xt)] − E[L(θt, Yt)], (A.2)". (Nel caso (ii.a) la
  dimostrazione non usa E[ηt|Ft−1] = 0.)
- **Corollary 3, p. 7**: "Let Assumptions 1 (i-ii) and 2 (i) hold, and suppose that Assumption 2 (ii) is violated. Let
  the approximate preordering, ψ̃λ, be defined by θ̃λ,t ≡ θt + ληt, t = 1, . . . , n, for some λ ∈ R where
  E(ηt|Ft−1) a.s.= 0 and var(ηt|Ft−1) > 0, a.s. [...] (i) If the second derivative, ∂²L(θ, X)/∂θ∂θ′, is bounded a
  away from zero, uniformly in X, a.s., then for some alternatives, X and Y, it holds that |δλ(X, Y)| → ∞ as λ → ∞.
  (ii) Under appropriate regularity conditions (see Assumption A.1 in the Appendix) it holds that |δλ(X, Y)| is
  strictly increasing in |λ| for some X, Y ∈ A."
- **Convergenza, Theorem 4, p. 7**: "Let Assumptions 1 and 2.i hold and suppose that L(θ̃t, Xt), t = 1, 2, . . . , is
  stationary and ergodic for all X ∈ A. Then e⪰n is asymptotically weakly equivalent to a⪰ almost surely."
- Lemma 1, p. 5: "(i) If δ(X, Y) ≡ γ(X) − γ(Y) = 0 for all X, Y ∈ A, then ⪰ and a⪰ are equivalent."; p. 6: "So the
  conditions of Lemma 1 are sufficient conditions, but need not be necessary conditions."
- Proxy RV, p. 9: "The RV is constructed by taking the sum of squared intraday returns that yields an unbiased measure
  of the conditional variance, σ²t, under suitable regularity conditions."

**Frasi su proxy distorti**

- MSE, p. 10: "So Assumption 2 (ii.b) is satisfied whenever σ̃²t is conditionally unbiased for σ²t".
- MSE⋆ (log), p. 10: "So in order to avoid an objective-bias using this loss function, it is not sufficient that σ̃²t
  is conditionally unbiased for σ²t (E(ηt|Ft−1) = 0). An objective-bias is more likely to arise the larger is
  E(η²t|Ft−1). In fact a large variance causes the approximate evaluation to favor models for which E[log ht] is
  relatively small. [...] Naturally, if log(σ̃²t) is conditionally unbiased for log(σ²t), then we have a situation that
  is identical to that of the MSE loss function, where Assumption 2 (ii) is satisfied."
- R² di Mincer-Zarnowitz, ϕ lineare, p. 12: "Assumption 3 simply requires that E(ηt|Ft−1) is constant (almost surely).
  So the R²-criterion of (2) is not affected by a conditional bias of σ̃²t. This robustness is obtained at a cost,
  because the criterion is unable to distinguish between the volatility models, H1 = {ht} and H2 = {a + bht}, for
  arbitrary values of a and b ≠ 0."
- Errore moltiplicativo, p. 12: "Suppose now that σ̃²t = (1 − υt)σ²t, for some random variable, υt, where the
  conditional moments of υt, given by κj ≡ E(υ^j t|Ft−1), j = 1, 2, . . . , are finite and constant. This implies that
  the conditional bias of log σ̃²t, relative to log σ²t, is constant. [...] So a measurement error of this kind will not
  create an objective-bias for this criterion."
- Fattore di scala, p. 13: "The constant, ĉ ≡ n⁻¹ Σ_{t=1}^n r²t/RVt, is a scaling factor that accounts for the fact
  that RVt is a measure of volatility for the open-to-close period. So RVt is not a proper proxy of σ²t because it does
  not span the full day (close-to-close)."
- Conclusioni, p. 17: "the fact that the RV is biased due to market microstructure noise should not be neglected in
  this context".
- Nota 5, p. 7: "For example, an asymmetric loss function will typically fail to satisfy Assumption (ii.b)."

Nessuna frase su correlazioni o matrici di covarianza (θt e' scritto anche come vettore nelle derivate ∂θ∂θ′, p. 6).

## 3. Patton — "Volatility Forecast Comparison Using Imperfect Volatility Proxies" (WP 08/08/2006)

Pagine stampate = pagina del PDF − 1.

**Nota sulla varianza integrata attesa come bersaglio latente — nota 3, p. 2**: "All of the results in this paper apply
directly to the problem of forecasting integrated variance (IV), which Andersen, et al. (2002), amongst others, argue
is a more "relevant" notion of variability. We focus on the problem of conditional variance forecasting due to its
prevalence in applied work in the past two decades. If we take expected IV rather than the conditional variance as the
latent object of interest, then we only require that an unbiased realised variance estimator is available for the
results to go through. If, instead, the object of interest is the actual IV, not its conditional expectation, then the
results go through with a strengthening of the unbiasedness condition."

**Definizione di robustezza — Definition 1, eq. (3), p. 5**: "A loss function, L, is "robust" if the ranking of any two
(possibly imperfect) volatility forecasts, h1t and h2t, by expected loss is the same whether the ranking is done using
the true conditional variance, σ²t, or some conditionally unbiased volatility proxy, σ̂²t".

**Classe robusta — Proposition 2, eq. (24), p. 16** (ipotesi A1-A5 a p. 14-16, A1: "Et−1[σ̂²t] = σ²t"): "Let assumptions
A1 to A5 hold. Then a loss function L is robust, in the sense of Definition 1, if and only if it takes the following
form: L(σ̂², h) = C̃(h) + B(σ̂²) + C(h)(σ̂² − h) (24) where B and C are twice continuously differentiable, C is a strictly
decreasing function on H, and C̃ is the anti-derivative of C."

**Proxy distorti o solo asintoticamente non distorti**

- p. 14: "For the MSE-log, MSE-SD and MSE-prop loss functions the distortion follows from the fact that the
  unbiasedness property is not invariant to nonlinear transformations. In all of these cases the distortions can be
  remedied if one can obtain a conditionally unbiased estimator of the alternative quantity of interest (σt, log σ²t,
  etc.) either exactly or approximately. When using the squared return as a proxy, this will generally require an
  assumption about the entire conditional distribution of returns. [...] On the other hand, when using a robust loss
  function only the assumption of conditional unbiasedness of the proxy is required, which is often satisfied under
  much weaker assumptions and requires no adjustment of the proxy."
- Ipotesi G1 e G5, p. 14: "G1: The volatility proxy is conditionally unbiased: Et−1[σ̂²t,m] = σ²t [...] G5: The
  volatility proxy and the loss function are such that L(σ̂²t,m, h) − L(σ²t, h) →p 0 as m → ∞ uniformly on H."
- Proposition 1, p. 14-15: "(i) Let assumptions G1-G4 hold. Then ∂³L(σ², h)/∂(σ²)²∂h ⋛ 0 for all (σ², h) ⇒ h∗t,m ⋚ σ²t
  (ii) Let assumptions G3-G5 hold. Then h∗t,m →p σ²t as m → ∞."; p. 15: "Thus even loss functions that cause
  distortions in the presence of noise in the volatility proxy can generate optimal forecasts that are consistent for
  the conditional variance, and so non-robust loss functions may be used in conjunction with proxies that can be
  assumed "nearly" perfect."
- Range, p. 11: "The above expression shows that squared range is not a conditionally unbiased estimator of σ²t. Most
  authors [...] who employ the range as a volatility proxy are aware of this and scale the range accordingly."

**Covarianze e correlazioni — Conclusione, p. 21** (l'unico passo): "Whilst volatility forecasting is a prominent
example of a problem in economics where the variable of interest is unobserved, there are many other such examples:
[...] and forecasting covariances or correlations. The derivations in this paper exploited the fact that the latent
variable of interest in volatility forecasting (namely the conditional variance) is a positive random variable, and
the proxy is non-negative and continuously distributed. Extending the results in this paper to handle latent variables
of interest with support on the entire real line, as would be required for applications to studies of the "true" rates
of growth in macroeconomic aggregates or to conditional covariances, should not be difficult."

**Altro nel paper (per dopo)**: Proposition 3, p. 16 ("The "MSE" loss function is the only robust loss function that
depends solely on the forecast error" e "The "QLIKE" loss function is the only robust loss function that depends
solely on the standardised forecast error"); Proposition 4, eq. (27), p. 17 (famiglia omogenea, b = 0 MSE, b = −2
QLIKE); **Proposition 5, p. 18**: "(i) The ranking of any two (possibly imperfect) volatility forecasts by expected
loss is invariant to a re-scaling of the data if the loss function is robust and homogeneous. (ii) [...] may not be
invariant to a re-scaling of the data if the loss function is robust but not homogeneous."; Proposition 6(ii), p. 19
(momenti: "Choosing b ≤ −2 is recommended if the existence of moments of the volatility proxy or volatility forecasts
is a concern."); tabella 2 e p. 12-13: con RV a mezz'ora (m = 13) l'ottimo della MSE-SD e' 0,9619·σ²t e della MAE
0,9494·σ²t (moto browniano a volatilita' costante nel giorno); **applicazione IBM 1993-2003, p. 19-20**: RiskMetrics
λ = 0,94 contro media mobile di 60 giorni, "The only loss function for which the difference in forecast performance
is significantly different from zero is the QLIKE loss function".

## 4. Patton, Sheppard — "Evaluating Volatility and Correlation Forecasts" (WP 29/10/2007)

Pagine stampate = pagine del PDF. **Attenzione**: il 27/11 si era letta la versione OMI02/07 e la nota 9 era a p. 8,
l'eq. (50) a p. 24; in questa versione sono a p. 7 e p. 23, con lo stesso numero.

- **Nota 9, p. 7** (correlazione realizzata non distorta): "Strictly speaking, σ̂ij,t / √(σ̂²i,t σ̂²j,t) would be the
  correlation proxy, however this proxy is not generally unbiased since it is a non-linear function of unbiased
  estimators. The modification in (21) is a compromise that makes use of the volatility forecasts, hii,t and hjj,t,
  which are unbiased and error free under H∗0."
- Eq. (21), p. 7, a cui si riferisce la nota: "σ̂ij,t / √(hii,t hjj,t) = αij 1/√(hii,t hjj,t) + βij ϱij,t + ẽij,t. (21)
  and can be interpreted as a regression of the correlation proxy on the forecast correlation".
- **Eq. (50), p. 23** (famiglia robusta multivariata): "L(Σ̂t, Ht; b) = 2/(b+2) tr(Σ^(b+2)t − H^(b+2)t) −
  tr(H^(b+1)(Σt − Ht)) per b ≠ −1, −2; tr(H⁻¹t Σt) − log|H⁻¹t Σt| − K per b = −2 (50). As in the univariate case, this
  class nests both the multivariate QLIKE and multivariate MSE classes." (Il testo scrive Σt, non Σ̂t, dentro la
  formula.)
- p. 23: "It should be noted that, unlike the univariate case, this class of loss functions does not encompass all
  that are robust and homogeneous. The expanded possibilities arise naturally because there are many functions C that
  can be used to weight the forecast errors, vec(Σ̂t − Ht)."
- Definizione del proxy, eq. (4), p. 3: "E[Σ̂t|Ft−1] = Σt a.s., t = 1, 2, .."; Definition 0.1, p. 14-15 (come letta il
  27/11).
- Valutazione economica, p. 25: "mean-variance portfolio choice and hedging are unique in that the correct conditional
  volatility or covariance, Σt = Ht a.s., will lead to improved performance without strong auxiliary assumptions."; p.
  25: "The EC framework establishes that the correct covariance will produce a smaller expected portfolio variance for
  any assumed non-zero vector of means."; p. 26: "These authors show that if expected returns are constant,
  Et−1[rt] = µ ∀t, then for any assumed mean vector (µ) the true covariance will produce a portfolio with a variance less
  than or equal to that of any forecast where Ht ≠ Σt."; p. 27: "One important downside of minimum portfolio variance
  optimisation is that the mapping from M^K++ → R^K is many to one. There will generally be a continuum of forecasts
  that will produce the set of weights corresponding to the minimum variance portfolio."
- Differenziale del portafoglio a varianza minima, p. 26: "d t ≡ w∗(HBt)′ rt r′t w∗(HBt) − w∗(HAt)′ rt r′t w∗(HAt)".

**Altro nel paper (per dopo)**: MZ-GLS (eq. 17-18, p. 6) "has good size and much better power in finite samples than
other MZ tests" (p. 28-29); MZ congiunto sulle covarianze con "pooled-panel covariance estimator" (eq. 16, nota 6, p. 6);
test di encompassing per covarianze con media geometrica matriciale "expm(β1 logm HAt + β2 logm HBt)" (eq. 61, p. 24);
tabella 3 e p. 18: col modello a due fattori le distorsioni delle perdite non robuste vanno "from 0.35 to 6.70 even when
using a realised volatility estimator based on 5-minute returns"; p. 14: test condizionale di Giacomini-White, "we have
not seen such an application in the literature to date"; tracking error (eq. 63-65, p. 27).

## 5. Engle, Colacito — "Testing and Valuing Dynamic Correlations for Asset Allocation" (JBES 2006, versione pubblicata)

Formule ricopiate dall'immagine delle pagine 239-244.

**(a) Teoremi, proposizioni, corollari delle sezioni 2-3, con le ipotesi**

- Problema, eq. (1)-(2), p. 239: "min_wt w′t Ht wt, s.t. w′t µ = µ0, (1) where wt is the vector of portfolio weights for
  time t chosen at time t − 1, Ht is the conditional covariance matrix of a vector of excess returns for time t, µ is
  the assumed vector of excess returns with respect to the risk-free asset, and µ0 > 0 is the required return. The
  solution to (1) is wt = H⁻¹t µ / (µ′H⁻¹t µ) µ0. (2)" Eq. (3)-(4): σt/µ0 = √(µ′H⁻¹t Ωt H⁻¹t µ) / (µ′H⁻¹t µ) e
  σ∗t/µ0 = √(1/(µ′Ω⁻¹t µ)).
- **Theorem 1 (Minimum loss of efficiency), p. 239**: "If Ht is the estimated conditional covariance matrix, Ωt is the
  true covariance matrix, µ ≠ 0 is the vector of expected excess returns and σt and σ∗t are defined as in (3) and (4),
  then σt ≥ σ∗t, ∀Ht ≠ Ωt and σt = σ∗t when µ is an eigenvector of ΩtH⁻¹t."
- p. 240: "Theorem 1 says that the conditional variance of every optimized portfolio will be greater than or equal to
  the conditional variance of the portfolio optimized on the true covariance matrix. It is important to note that this
  will be true for any vector of expected returns and any required excess return."
- **Corollary 1 (A costless mistake), p. 240**: "If the two assets involved in a bivariate asset allocation problem
  have the same Sharpe ratio when measured by both Ω and H, then there is no loss of efficiency." (Nella prova: "Let S
  denote the ratio σ2/σ1, and let ρ̂t be the estimated correlation and ρ∗t be the true correlation. Then the matrices
  Ωt and Ht can be written as Ωt = σ²1 [1 ρ∗tS; ρ∗tS S²] and Ht = σ²1 [1 ρ̂tS; ρ̂tS S²]." Le due matrici hanno le
  **stesse varianze**: differiscono solo per la correlazione.)
- **Proposition 1, eq. (5), p. 240**: "Let H and Ω be the estimated and true covariance matrices, and let w and w∗ be
  the associated optimal portfolio weights computed according to (2). Then there always exists a vector of true
  expected returns χ such that w′χ/√(w′Ωw) ≥ w∗′χ/√(w∗′Ωw∗)."
- **Corollary 2, eq. (6), p. 240**: "Let χ̂ = 1/T Σ rt and Ω̂ = 1/T Σ rt r′t and define the empirical Sharpe ratio as
  the one computed using χ̂ and Ω̂. Then the empirical Sharpe ratio can select either portfolio regardless of the true
  expected returns".
- **Theorem 2, eq. (7), p. 242**: "Let Ht and Ωt be the estimated and true covariance matrices. Also, let r̄ be the in
  sample mean of rt, and let µ and χ be the constant hypothetical and true conditional means of rt. Optimal portfolio
  weights, wt are defined as in (2) and are assumed to be weakly stationary and bounded. Then
  plim |1/T Σ[w′t(rt − r̄)]² − 1/T Σ[w′t(rt − χ)]²| = 0. (7)"
- p. 242: "Theorem 2 relies on the assumption that the true conditional expected value of returns is constant. When the
  time interval is small, this assumption is not very strong. Given that the focus of this article is on agents that
  have a 1-day investment horizon, we can expect forecasts of returns to be characterized by a small variation around
  the constant value that we assumed in Theorem 2."
- **Theorem 3, eq. (10), p. 242**: "Define Ht, Ωt, r̄, µ, and wt as in Theorem 2, when the time interval is from t to
  t + ∆. Let χt = χ + δt be the true conditional mean of rt over the time interval [t, t + ∆] and let lim∆→0 δt = 0.
  Assume that Ωt, wt, and δt are bounded. Then lim∆→0 plim |1/(T/∆) Σ[w′t∆(rt∆ − r̄)]² − 1/(T/∆)
  Σ[w′t∆(rt∆ − χt∆)]²| (10) is equal to 0."
- **Ipotesi dichiarate, in sintesi delle citazioni**: medie attese **costanti** (Teorema 2) o che svaniscono con
  l'intervallo (Teorema 3); µ ≠ 0; pesi stazionari e limitati; **nessuna ipotesi di normalita'** nei teoremi (la
  normalita' compare solo per la ponderazione del test, eq. 21-22); **nessuna ipotesi di varianze note**; il Teorema 1
  vale per ogni H ≠ Ω, non solo per correlazioni diverse.

**(b) Serie u e v del test di Diebold-Mariano e test congiunto (sezione 3.3, p. 243-244)**

- "πj,kt = (wj,kt)′(rt − r̄), (19) where wj,kt = (Hjt)⁻¹µk / ((µk)′(Hjt)⁻¹(µk)). Now construct the squared return on this
  portfolio and subtract it from the squared return on the second portfolio, ukt = (π1,kt)² − (π2,kt)², t = 1, . . . ,
  T. (20) The null hypothesis is that the mean of u is 0 for all k."
- "Suppose that the returns were multivariate normal. Then [...] E(w′rt)² = w′Ωw (21) and var[(w′rt)²] = 2[w′Ωw]² =
  2[µ′Ω⁻¹µ]⁻². (22) [...] a natural adjustment is the geometric mean of the two variance estimators,
  vkt = ukt [2(µk′(H1t)⁻¹µk)(µk′(H2t)⁻¹µk)]^(1/2). (23) This transformation does not change the null or alternative
  hypothesis, because the factor in square brackets is predetermined and positive."
- "Ut = (u1t, . . . , ukt)′ (24) and Vt = (v1t, . . . , vkt)′; (25) then use generalized method of moments (GMM) with a
  vector heteroscedasticity and autocorrelation consistent (HAC) covariance matrix to estimate Ut = βuι + εu,t (26)
  and Vt = βvι + εv,t, (27) where ι is a k × 1 vector and βu and βv are scalars. [...] Under the null, βu and βv are
  both equal to 0."
- p. 243: "We ignore the problem of parameter estimation in this article".
- Test di accuratezza, eq. (18), p. 243: "(w′t rt)² / (w′t Ht wt) − 1 = Xtβ + εt, (18) where Xt can be chosen to include
  an intercept, a lagged dependent variable, and some dummies [...]. The null of the test is H0 : β = 0."

**(c) Rendimento ex post; varianze tenute fisse**

- p. 244: "an example using daily data from S&P500 and 10-year bond futures [...] Returns are computed as the difference
  of the logarithm of prices on two consecutive days. The sample period is 8/26/1988–8/26/2003." Il rendimento ex post
  e' **giornaliero** (al quadrato, dopo aver tolto la media del campione, eq. 19); nella sezione sui 34 asset:
  "involves weekly observations on 21 stocks and 13 bonds".
- **Varianze fisse ai valori veri nel bivariato: si', solo nelle simulazioni**, p. 247: "in a first stage we let both
  variances and correlations be time-varying, whereas in a second simulation we keep variances constant at their
  unconditional average and let just the correlations be dynamic. In principle, the second approach should be able to
  say more about the value of correlation information alone."; nota della tabella 5: "'Constant variances' means that
  only the dynamic correlations were simulated, while variances were kept constant at their unconditional value."
  Nei dati reali le varianze sono quelle stimate dai modelli.
- p. 248: "At 1,000 observations, the two DCC estimators achieve a significantly lower variance in almost 80% of the
  trials when the entire covariance matrix is time-varying and in 50% of the trials when we keep the variance fixed.
  [...] A total of 5,000 observations seems to be sufficient to invoke the large-sample results."
- Tabella 3 dei dati reali, p. 245: "Table 3 reports the results for the in-sample estimates."

**(d) Perche' non usano una correlazione realizzata o un proxy di covarianza; occorrenze di "realized correlation",
"proxy", "Jensen", "bias"**

- Una frase che spieghi perche' non usano una correlazione realizzata: **non presente**. Il testo piu' vicino e'
  l'introduzione, p. 238: "explicit comparisons between methods have been hampered by the multitude of metrics to use
  in forming the comparisons. The distance between two covariance matrices is not well defined, and it is certainly not
  obvious that all elements of this difference should be treated as equally important."; e: "Many univariate
  volatility comparisons consider simply the mean squared error between future realized volatility and model
  forecasts. This comparison does not have an economic basis. [...] Recently, Andersen and Bollerslev (1997) improved
  this metric by obtaining better estimates of realized volatility based on intradaily data. This does not improve the
  economic underpinning of the criterion, however."
- "realized correlation": **non presente**.
- "proxy": una sola volta, p. 241: "However, for this sample to be a proxy of expected returns, it must be the case that
  µn ≥ 0, ∀n."
- "Jensen": una sola volta, p. 239, nel senso di alfa di Jensen: "We develop a metric to give an economic value to
  correct covariance information that Sharpe ratios, Jensen's α, and certainty equivalence fail to properly assess."
- "bias": p. 238 "It furthermore biases the optimal portfolios to assets with high ex-post returns"; p. 243 "whether the
  estimator is unbiased when the variance takes on very extreme values".

**(e) La frase sul 6%** — p. 239: "We find that on average, dynamically correct correlations are worth 6% of the
required return, but on some days they may be worth hundreds of basis points." Abstract, p. 238: "On average,
dynamically correct correlations are worth around 60 basis points in annualized terms, but on some days they may be
worth hundreds." Misura, p. 245: "A number like 105 in the tables can be interpreted, using formulas (3) and (4), as a
5% higher return than might have been required had we known the true covariance matrix."

**Altro nel paper (per dopo)**: p. 250, 34 asset: "Engle and Sheppard (2001) found that DCC works very well in systems
of not too large dimension, but as the number of assets increases, correlations appear to be excessively smooth around
their unconditional mean. We believe that this phenomenon merits more attention in future research."; p. 249, S&P500
e Dow (correlazione media 0,939): "when only the correlation is allowed to vary, the two DCC models are almost
undistinguishable even in large samples"; Figura 1, p. 240: la perdita d'efficienza cresce quando la correlazione vera
si avvicina a 1; priori beta sui vettori di rendimento atteso (sezione 2.2).

## 6. Fleming, Kirby, Ostdiek — "The Economic Value of Volatility Timing" (WP 19/01/2000)

Pagine stampate = pagina del PDF − 1. Formule ricopiate dall'immagine delle pagine 5-7.

- **Funzione di utilita' — eq. (6), p. 6**: "In general, we can view quadratic utility as a second-order approximation
  to the investor's true utility function. Under this approximation, the investor's realized utility in period t + 1
  can be written as U(Wt+1) = WtRp,t+1 − (aW²t/2) R²p,t+1, (6) where Wt+1 is the investor's wealth at t + 1, a is his
  absolute risk aversion, and Rp,t+1 = Rf + w′t rt+1 is the period t+1 return on his portfolio. To facilitate
  comparisons across portfolios, we hold aWt constant. This is equivalent to setting the investor's relative risk
  aversion, γt = aWt/(1 − aWt), equal to some fixed value γ. [...] Ū(·) = W0 (Σ_{t=0}^{T−1} Rp,t+1 − γ/(2(1 + γ))
  R²p,t+1), (7)".
- **Commissione Δ — eq. (8), p. 7**: "Suppose, for example, that holding a static portfolio yields the same average
  utility as holding a dynamic portfolio that is subject to daily expenses of ∆, expressed as a fraction of wealth
  invested. Since the investor would be indifferent between these two alternatives, we interpret ∆ as the maximum
  performance fee that he would be willing to pay to switch from the static to the dynamic strategy. To estimate this
  fee, we find the value of ∆ that satisfies Σ_{t=0}^{T−1} (Rd,t+1 − ∆) − γ/(2(1 + γ)) (Rd,t+1 − ∆)² =
  Σ_{t=0}^{T−1} Rs,t+1 − γ/(2(1 + γ)) R²s,t+1, (8) where Rd,t+1 and Rs,t+1 denote the returns for the dynamic and static
  strategies, respectively. We report our estimates of ∆ as annualized fees in basis points using two different values
  of γ, one and ten." Nota 4: "We set Rf = 6 percent in the empirical analysis."
- **Rendimenti attesi costanti — p. 3**: "There is little empirical evidence, however, that we can detect variation in
  expected returns at the daily level. Moreover, Merton (1980) shows that a very long sample period would be needed to
  produce reliable coefficient estimates in a predictive regression. We assume, therefore, that our investor models
  expected returns as constant. Given our mean-variance framework, this is equivalent to following a volatility-timing
  strategy." Anche p. 2: "Therefore, we treat expected returns as constant and let the variation in the portfolio
  weights be driven purely by changes in the conditional covariance matrix."
- p. 3: "We use mean-variance analysis to implement the asset allocation strategies. Consequently, they are optimal
  only if investors have logarithmic utility and the first two moments completely characterize the joint distribution
  of returns."
- **Che la covarianza vera massimizzi l'utilita' attesa: non presente.** Il confronto e' empirico (strategie dinamiche
  contro statiche con lo stesso rendimento atteso e la stessa volatilita' obiettivo, p. 6).

**Altro nel paper (per dopo)**: stimatore a pesi esponenziali di Foster-Nelson (eq. 4-5, p. 5) con decadimento stimato
0,063; p. 14: "Our estimated decay rate of 0.063 implies that the half-life of a volatility shock is about 11 trading
days. [...] Perhaps an investor would be better off using smoother covariance matrix estimates"; con un'emivita di circa
139 giorni la strategia di massimo rendimento ha "an estimated performance fee of 241 basis points" e "volatility timing
appears to be more effective when we smooth the estimates more than is optimal under our asymptotic MSE criterion";
nota 3: "the procedure relies on the actual data, so we potentially introduce a look-ahead bias into our results";
rischio di stima delle medie col bootstrap (sezione III.B); costi di transazione (p. 14-15).

---

## Cosa vuol dire per I3 (lettura di Claude, quarantena)

**La giustificazione cercata non c'e' nemmeno in questi sei paper.** Nessuno giustifica una perdita robusta (Stein o
altra) contro una correlazione realizzata. Patton-Sheppard (nota 9) dice il contrario: la correlazione realizzata "is
not generally unbiased". Patton 2006 limita le correlazioni a una frase sul lavoro futuro (p. 21). Gli altri non le
nominano come bersaglio. Restano non accessibili quattro paper che avrebbero potuto dirlo (Laurent-Rombouts-Violante
nella versione pubblicata, Engle-Kelly, Golosnoy et al., Hansen-Lunde-Voev) piu' Pan. **Per la regola scritta prima
(§4 del referto di I3) la condizione per passare a R resta non soddisfatta.** Se tornare al passo 2 o aspettare quei
paper lo decide Matteo nella sessione di I3: questa nota non lo decide.

**Tre passi che toccano il problema senza risolverlo:**

1. **Buccheri-Reno'-Vocalelli, Remark 3**: con un **solo** proxy distorto il differenziale converge a µ + α′ℓ e il test
   di Diebold-Mariano "cannot be performed". Il loro rimedio richiede **almeno due proxy** e una stima della
   distorsione di ciascuno, cosa che per R vorrebbe dire conoscere E[R | passato], cioe' proprio cio' che manca. La teoria
   inoltre e' scalare. Il Remark 2 (un proxy distorto va bene se le previsioni hanno la stessa media incondizionata e la
   loro differenza e' ortogonale alla distorsione) vale **solo per l'MSE**, e l'ortogonalita' non si puo' verificare
   senza il valore vero.
2. **Hansen-Lunde, Assumption 2 (ii.a)**: una perdita **lineare** nel bersaglio conserva l'ordinamento con qualunque
   proxy, anche distorto, se la derivata non dipende dalla previsione (eq. A.2). Ne' Stein ne' la Frobenius sono
   lineari nel bersaglio in questo senso. Il loro testo dice che la linearita' "is unlikely to be satisfied in practical
   application".
3. **Engle-Colacito**: la loro perdita (varianza del portafoglio ottimizzato, eq. 20) **non usa una correlazione
   realizzata**: usa il quadrato del rendimento giornaliero del portafoglio, lineare in r r′. Pero' il Teorema 1
   confronta una previsione con la **covarianza vera**, non due previsioni imperfette fra loro. Quando le varianze sono
   sbagliate (il caso di N1) nessuna frase del testo garantisce che vinca la correlazione giusta. Le loro simulazioni
   "solo correlazione" tengono le varianze **ai valori veri**. E' anche un **cambio di perdita** dopo un esito del G9:
   il referto di I3 (§5) dice "Una perdita non si cambia dopo un esito (G2)". Va trattato con P5/P6, se mai.

**Un'osservazione utile per leggere il bersaglio Σ di oggi**: l'eq. (21) di Patton-Sheppard divide la covarianza
realizzata per le volatilita' **previste**, non per quelle realizzate, e la nota 9 la chiama "a compromise" che e' non
distorta "under H∗0", cioe' **solo se le volatilita' previste sono quelle vere**. E' la stessa costruzione del nostro Σ
(rendimenti standardizzati con l'EWMA), e la condizione e' proprio quella che N1 ha mostrato violata.

## Spunti per dopo (lettura di Claude, quarantena; nessuno apre lavoro da solo)

| spunto | fonte | dove servirebbe |
|---|---|---|
| Il fattore di scala come **media dei rapporti** r²/RV (Hansen-Lunde, p. 13), la stessa scelta del §4 di I3 e del c_t della volatilita' | Hansen-Lunde | conferma esterna di una scelta gia' fatta (una fonte) |
| Con perdite **omogenee** l'ordinamento non cambia se si riscala il dato; con perdite non omogenee si' (Prop. 5) | Patton 2006 | ogni volta che si confrontano previsioni su unita' o scale diverse (fattore c_t) |
| RiskMetrics 0,94 contro media mobile a 60 giorni su IBM: solo QLIKE distingue i due | Patton 2006, p. 19-20 | `volatilita_ewma` v1 dei soci: e' un confronto pubblicato col nostro stesso benchmark |
| Con RV a mezz'ora (m = 13, la nostra misura di I3) le perdite non robuste restano distorte del 4-5% | Patton 2006, tab. 2 | se una perdita non robusta entra come lettura secondaria |
| **Emivita ~11 giorni ottima per l'errore quadratico, ma valore economico maggiore con ~139 giorni**. Nota di Claude: 0,063 di decadimento e l'EWMA 0,94 danno entrambi un'emivita di circa 11 giorni (ln 2 / 0,063 = 11,0; ln 0,5 / ln 0,94 = 11,2) | Fleming-Kirby-Ostdiek, p. 14 | domanda per i soci: l'EWMA migliore per la previsione non e' per forza la migliore per dimensionare le posizioni |
| **Commissione Δ** (eq. 8) come misura economica di uno strumento, in punti base all'anno | Fleming-Kirby-Ostdiek | presentare ai soci il valore di uno strumento di rischio |
| **Errore senza costo**: con lo stesso Sharpe ratio sotto H e Ω l'errore di correlazione non costa nulla (Corollario 1); lo Sharpe ratio empirico puo' scegliere la covarianza sbagliata (Corollario 2) | Engle-Colacito | ogni valutazione di previsioni di rischio fatta con lo Sharpe ratio |
| DCC "excessively smooth" con molti asset (34) | Engle-Colacito, p. 250 | I3 con 15 strumenti, se il DCC torna come benchmark |
| Valore delle correlazioni dinamiche concentrato nei giorni di correlazione estrema e fra asset molto correlati | Engle-Colacito, tab. 5 e 11 | domanda futura su quando una previsione di correlazione conta |
| Due proxy combinati (RV a frequenze diverse, covarianza fra i due rumori nel Lemma B.1) alzano la potenza del DM | Buccheri-Reno'-Vocalelli | volatilita', se il ridisegno riparte: piu' potenza a parita' di dati |
| Test condizionale di Giacomini-White (dove una previsione batte l'altra) | Patton-Sheppard p. 14; Patton nota 8; Buccheri p. 4 | lettura per regimi, gia' prevista "solo forward" in I3 |
| MZ-GLS per la calibrazione di una previsione di volatilita' (piu' potente del MZ semplice) | Patton-Sheppard, eq. 18 | controllo della calibrazione dell'EWMA dei soci |
| HAR in log meglio di HAR in livelli (24 titoli, 2014-2022) | Buccheri-Reno'-Vocalelli, tab. 3 | candidato alla volatilita' se il ridisegno riparte |
