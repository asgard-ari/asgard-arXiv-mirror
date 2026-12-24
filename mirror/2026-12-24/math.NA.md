# math.NA, announced 2026-12-24

35 papers in full, 1 cross-lists stored in other files.

## One-Sided Lipschitz Criteria for Nonlinear Static Aeroelasticity

https://arxiv.org/abs/2612.37765 | new | math.NA, cs.NA

Authors: Kumar Abhishek

Abstract: An operator equation \Rs(u)=\lambda A(u) on a real Hilbert space models static aeroelastic equilibrium under deformation-dependent loading, where \Rs is strongly monotone (constant \(m\)), \(A\) has one-sided Lipschitz (OSL) constant \(\ell_A\le L_A\) (its Lipschitz constant), and \(\lambda\ge0\) is a loading parameter. The condition \(\lambda\ell_A<m\) is \emph{sufficient}, not necessary, for unique equilibrium. Motivated by practical partitioned/staggered schemes, we analyse partitioned solution of the equilibrium problem in weighted norms. We prove: (i)~A damped partitioned iteration (implicit structure, lagged loading) converges linearly under the OSL condition alone, with an explicit step-size bound, an optimal step minimizing the error factor \(r_{\tau }\), and convergence where plain Picard diverges. (ii)~For a bounded positive multiplier \(Q\), the criterion and \emph{unchanged} iteration transport to weighted inner products via explicit weighted constants. In the linear case, the weighted criterion holds for some \(Q\) iff \(\lambda\alpha(C)<1\), where \(\alpha(C)\) is the coupling spectral abscissa; the infimum of weighted constants equals \(\alpha(C)\), attained iff eigenvalues of largest real part are semisimple. (iii)~We verify hypotheses with explicit constants for a torsion (wing-divergence) model, recovering classical divergence dynamic pressure, and a hinged panel strip with \emph{static}, first-order piston-theory loading and Woinowsky--Krieger hardening, plus a reproducible 10-DOF finite-element example compared with Newton, relaxed Picard, and Aitken methods. Global/local criteria, Galerkin inheritance, and sensitivity estimates align with known results (the local theorem specializes Rieger and Weth). Results are analytical under stated hypotheses, exclude flutter/dynamic instability and CFD/experimental data, and compare Newton-type methods only on a small model.

## A Localized Orthogonal Decomposition Method for Parabolic Mixed-Dimensional Problems

https://arxiv.org/abs/2612.37814 | new | math.NA, cs.NA

Authors: Axel M{\aa}lqvist, Malin Mosquera, Anna Persson

Abstract: We consider a mixed-dimensional parabolic equation with rapidly varying coefficients and study its well-posedness. We further present a backward Euler multiscale method based on the localized orthogonal decomposition (LOD) method, which constructs locally supported basis functions that carry the fine-scale information of the problem into a coarse-scale approximation space. For this method, we derive error estimates and perform numerical experiments where we obtain an optimal convergence rate with respect to the coarse mesh size as well as the localization size.

## Fast electromechanical surrogates reveal how ventricular morphology shapes cardiac function

https://arxiv.org/abs/2612.37841 | new | math.NA, cs.NA

Authors: Caterina Balzotti, Pau Bertran-Trulls, Jos\'e Mar\'ia Pozo, Yago Trias-Vila, Dimitrios Lialios, Pablo Gonzalez-Martin, Francesc Carreras, Mariano V\'azquez, Alberto Zingaro

Abstract: Every heart has its own morphology, which conditions how it fills and ejects blood. High-fidelity electromechanical models resolve this link, but simulating a few heartbeats takes hours on hundreds of cores, making virtual population studies and model personalization challenging. We present a morphology-to-function surrogate that predicts the coupled electromechanical and hemodynamic response of the left ventricle from its morphology within a second. Trained on 200 simulations of synthetic geometries from a statistical shape model of healthy ventricles, it predicts 20 hemodynamic time series, time-dependent 3D myocardial displacement and electrical activation maps, with errors around 1% for left ventricular biomarkers and a few percent for spatial fields. On two real anatomies, field errors stem mainly from the morphological approximation, not the surrogate. A global sensitivity analysis shows ventricular size governs volumes and pressures, while cavity and myocardial volumes, measurable from clinical images, explain most of the morphology-driven variability in cardiac function.

## Residual neural network representations and approximation complexity for semilinear heat equations with gradient-dependent nonlinearities

https://arxiv.org/abs/2612.37860 | new | math.NA, cs.NA, math.PR

Authors: Ariel Neufeld, Tuan Anh Nguyen

Abstract: We establish polynomial upper bounds on the approximation complexity of residual neural networks for semilinear heat equations with gradient-dependent nonlinearities, extending the result of Mukhammadiev and Salimova (arXiv:2609.03626v1) for globally Lipschitz continuous, gradient-independent nonlinearities. For any fixed continuous activation function, we show that polynomial approximation complexity of the terminal condition and nonlinearity transfers to the solution and its spatial gradient, provided that the data approximations satisfy suitable accuracy, growth, and Lipschitz conditions. More precisely, there exists $\eta>0$ such that, for every spatial dimension $d\in\mathbb N$ and accuracy $\varepsilon\in(0,1)$, a residual network with at most $\eta d^\eta\varepsilon^{-\eta}$ parameters jointly approximates the solution and its spatial gradient in the $L^2$-sense with error at most $\varepsilon$. The proof combines an exact residual network representation of vector-valued multilevel Picard approximations with existing perturbation and multilevel Picard error estimates. This representation uses shortcut connections and vector-valued accumulators to combine networks of different depths and widths, with explicit bounds on the total length and maximum dimension of the resulting networks.

## Quantile Randomized Kaczmarz with Logarithmic Subsample Size and Infinite-Horizon Convergence

https://arxiv.org/abs/2612.37943 | new | math.NA, cs.NA

Authors: Junren Chen, Jingyi Liu, Deanna Needell, Ming Yuan

Abstract: Quantile randomized Kaczmarz (QRK) for solving sparsely corrupted linear systems has received much research interest. Under quantiles computed from all the measurements, the original work Haddock, Needell, Rebrova, and Swartworth (2022) established infinite-horizon linear convergence guarantee. More recently, Cai, Chen, Ma, and Wu (2026) showed that QRK using quantiles computed from $O(\log T/\log(1/\beta))$ subsamples, where $\beta$ is the corruption level, achieves linear convergence over the first $T$ iterations. Can a QRK algorithm combine the best of both worlds, that is to achieve infinite-horizon linear convergence using a logarithmic subsample size? While this is not possible for the original QRK algorithm, we show that this can be achieved by a simple algorithmic modification. The main idea is to compute the quantiles from a fixed family of size-$D$ subsets constructed from a uniform partition of all the $m$ measurements. It is shown that, under some assumptions on the measurement matrix, our algorithm with a logarithmic subsample size $D=O(\log m/\log(1/\beta))$ achieves infinite-horizon linear convergence. We also establish a matching lower bound on the subsample size, showing that our algorithm with $D\le c\log m/\log(1/\beta)$ does not converge to the true solution. Numerical simulation results and a real-data application to X-ray tomography are provided to corroborate our theoretical guarantees and demonstrate the efficacy of the proposed algorithm.

## A Solution Landscape Method for Reconstructing Diffraction Gratings at a Single Wavenumber and Incidence Angle

https://arxiv.org/abs/2612.38156 | new | math.NA, cs.NA

Authors: Zhihao Sheng, Lei Zhang, Qiuyu Zheng, Xiangcheng Zheng

Abstract: The inverse diffraction grating problem is a classical inverse problem with wide scientific and engineering applications. However, how to produce an accurate reconstruction of the grating profile under data at a single frequency and a single incident angle, with less dependence on good initial guesses, remains a challenging issue. Furthermore, how to evaluate the impact of different parameters on the structure and complexity of the inverse diffraction grating problem receives limited attentions in the literature. In this work, we propose a landscape algorithm for the inverse diffraction grating problem. The algorithm systematically locates multiple stationary points by the functional high-index saddle dynamics. An appropriate reconstructed profile can then be selected from a collection of candidate minimizers. Compared with most existing solvers, the landscape method relies only on the observed data at a single wavenumber and a single incident angle. Furthermore, a comparison with a benchmark solver shows that the landscape method identifies an accurate reconstruction that is not recovered by the multi-start gradient descent method under the tested settings. Several numerical experiments are presented, which not only illustrate the effectiveness of the landscape method on profile reconstruction, but provide a comprehensive investigation for the reliability of the objective values and the impacts of noise, Tikhonov regularization, and incident angle on the reconstruction from the perspective of the landscape.

## Shape calculus for unfitted discretisations on manifolds

https://arxiv.org/abs/2612.38285 | new | math.NA, cs.NA

Authors: Jordi Manyer, Zachary J. Wegert

Abstract: We propose discretise-then-differentiate shape calculus for unfitted discretisations on embedded manifolds and for deformed domains described by one or more level-set functions. The proposed framework enables the computation of shape sensitivity information in the context of surfaces, shells, and deformed geometries. All calculations are performed on the parametric domain, so they can be implemented using standard finite element libraries. We corroborate the theoretical findings with numerical experiments, showing that the directional derivatives are exact. The framework is a crucial step towards enabling the computation of exact shape derivatives for high order geometric discretisations.

## Optimization-free high-order three-scale randomized neural network method for dynamic heat conduction simulation of hierarchically composite structures

https://arxiv.org/abs/2612.38299 | new | math.NA, cs.NA

Authors: Hao Dong, Hang Yang, Jiale Linghu, Fei Wang, Yufeng Nie, Junzhi Cui

Abstract: Accurate and efficient simulation of heat conduction in hierarchically composite structures remains a considerable challenge: traditional deep neural network solvers suffer from prohibitive computational cost and the frequency principle for highly oscillatory multi-scale fields. This paper proposes a high-order three-scale physics-informed randomized neural network (HOTS-PIRaNN) framework for such problems. It combines the advantages of high-order three-scale modeling and randomized neural networks: optimization-free, mesh-free, high accuracy, high efficiency, and space-time integration. HOTS-PIRaNN decomposes the three-scale problem into a macroscopic homogenized problem with equivalent coefficients and low- and high-order auxiliary cell problems at the mesoscopic and microscopic scales, thereby overcoming the full-scale complexity when handling multiple scales. New physical constraints based on the macro-meso-micro representation of hierarchical composites are constructed as physical losses. Differential-form space-time PIRaNN and integral-form PIRaNN solve the macroscopic problem and the high-contrast mesoscopic and microscopic cell problems, respectively. The learned macroscopic temperature and cell functions are assembled into a high-order three-scale neural network solution. Under suitable regularity and scale-separation assumptions, an explicit error estimate is preliminarily derived. Numerical experiments compare HOTS-PIRaNN with the finite element method and multi-scale methods for hierarchical composites, demonstrating better accuracy and efficiency and potential for large-scale heat conduction simulation of complex composite materials.

## Approximation of Solution to Hybrid Euler-Bernoulli Beam type equation with Deviated Argument

https://arxiv.org/abs/2612.38405 | new | math.NA, cs.NA

Authors: Rajib Haloi, Monuj Gogoi

Abstract: This work investigates a class of hybrid Euler-Bernoulli beam-type equation with deviated argument under suitable initial and boundary conditions. The analysis is carried out within the framework of operator semigroups in Banach algebra, combined with a Rothe-type time discretization scheme and Gronwall-type inequalities to construct successive approximations. The existence and uniqueness of a strong solution are established, together with relevant a priori estimates. Finally, a numerical example is considered to illustrate the applicability of the theoretical results, and a numerical solution surface is displayed to demonstrate the qualitative behavior of the solution.

## Likelihood guidance across forecast distributions in Lorenz-63 diffusion data assimilation

https://arxiv.org/abs/2612.38517 | new | math.NA, cs.NA

Authors: Weiqi Tao, Junle He, Fu Zhang

Abstract: We compare six methods for guiding diffusion sampling in a single analysis step, using 320 forecasts of the Lorenz-63 system. The forecasts are selected for near-Gaussian marginals, two separated wings, skewness, high kurtosis or a concentration of tracer values near zero. Gaussian kernel estimates of these forecasts give analytic reference posteriors for 1,344 cases at three signal-to-noise ratios. For near-Gaussian forecasts, moment matching posterior sampling and sequential Monte Carlo both attain median energy distances close to the scale of independent posterior sampling. At the lowest signal-to-noise ratio, the paired distance ratios of pseudoinverse guidance to moment matching are 0.92 in the skewness group and 1.02 in the kurtosis group; at the highest ratio, moment matching gives the smaller distance in 61 of 64 cases in each group. Sequential Monte Carlo with moment-matched proposals has the lowest median normalized energy distance in 15 of 21 settings. Only eight settings select the same method by median distance and by mean continuous ranked probability score against the simulated state.

## An adaptive entropy-weighted sequential quadratic Hamiltonian optimization framework for nonlinear viscoelastic photoacoustic tomography

https://arxiv.org/abs/2612.38652 | new | math.NA, cs.MS, cs.NA, math.AP, math.OC

Authors: Madhu Gupta, Anwesa Dey, Prapti Tala, M. Farooq Wahab, Souvik Roy

Abstract: We develop an adaptive entropy-weighted sequential quadratic Hamiltonian (AE-SQH) method for initial-pressure reconstruction in photoacoustic tomography governed by a nonlinear viscoelastic wave equation. The acoustic model incorporates Westervelt-type quadratic pressure nonlinearity and hereditary attenuation through an exponential relaxation kernel. A recursive memory discretization and its consistent discrete adjoint facilitate PDE-constrained optimization. The reconstruction functional combines amplitude and sparsity penalties with adaptive spatial regularization and normalized weighted entropy, yielding a coupled augmented Hamiltonian formulation. We establish uniform regularizer bounds, sufficient decrease, and stationarity under fixed or summably varying weight profiles. For periodic weight updates, we derive an exact blockwise energy balance and establish self-consistent frozen-weight stationarity and a quantitative residual bound under a relative entropy-drift condition and controlled inner residuals. Numerical experiments employ independently generated fine-grid measurements and physically calibrated acoustic coefficients in the weakly nonlinear regime. Comparisons with lossless time reversal and standard SQH demonstrate improved structural similarity, reduced reconstruction error, and suppression of oscillatory artifacts across clean and noisy measurement conditions. Additional experiments characterize reconstruction performance under limited detector coverage and acoustic coefficient uncertainties. The mathematical analysis and numerical results establish AE-SQH as an effective framework for initial-pressure recovery, combining nonlinear viscoelastic modeling, adaptive regularization, and Hamiltonian-based optimization to achieve accurate and structurally faithful photoacoustic reconstructions in attenuating media.

## A theory of deltaBEM for the Helmholtz Calder\'on calculus on smooth domains in $\mathbb{R}^2$: stability and convergence

https://arxiv.org/abs/2612.38724 | new | math.NA, cs.NA

Authors: V. Dom\'inguez, F. J. Sayas

Abstract: deltaBEM is a fully discrete boundary element method for integral equations on smooth closed curves in the plane. The trial spaces consist of piecewise constant functions for Dirichlet-type unknowns and Dirac deltas for Neumann-type ones, on a uniform grid. Equations posed in Dirichlet terms are tested with Dirac deltas, and those posed in Neumann terms with piecewise constants, in both cases on companion meshes shifted by one sixth of the mesh size and weighted by a mixing parameter $a\in(1/2,1]$. The deltas act purely by point evaluation, while a simple look-around quadrature formula reduces every remaining integral -- both on the trial and on the test side -- to a short linear combination of nodal values. Thus the method requires only point evaluations of the kernels, and four matrices serve all the standard boundary integral formulations of the Helmholtz equation. We give the first complete analysis of the third-order method (originally introduced by Dom\'inguez, Lu and Sayas in 2014, and later extended to elasticity): uniform stability in a scale of periodic Sobolev spaces, third-order convergence for the densities, their nodal values and the potentials, and asymptotic error expansions that justify Richardson extrapolation. These expansions also show that the order is sharp: the leading term in $h^3$ is explicit and does not vanish in general, so the method is of order three, and not higher. The analysis is carried out for generic classes of periodic pseudodifferential operators, covering direct, indirect and combined formulations for Dirichlet, Neumann and Robin problems at once.

## The Dimension Formula for Spline Spaces over Arbitrary Rectangular T-Meshes

https://arxiv.org/abs/2612.38726 | new | math.NA, cs.NA

Authors: Xinyang Zhao, Jiansong Deng, Xinyu Wu

Abstract: We prove that the dimension formula of Deng, Chen and Feng (2006) holds for every standard reduced rectangular T-mesh $\mathcal{T}$ when $m\ge 2\alpha+1$ and $n\ge 2\beta+1$. No restrictions are imposed on the number of T-cycles or the relations among them. For a given bidegree $(m,n)$ and orders of smoothness $(\alpha,\beta)$, the dimension of $S(m,n,\alpha,\beta,\mathcal{T})$ thus depends only on the numbers of cells, horizontal interior edges, vertical interior edges and interior vertices. At the critical bidegree $(2\alpha+1,2\beta+1)$, tensor-product Hermite interpolation gives a linear isomorphism between the spline space and the kernel of the compatibility matrix for the T-vertices. The homological correction term is then the number of rows of this matrix minus its rank. To handle cyclic dependencies among T-vertices, we complete $\mathcal{T}$ to a tensor-product mesh. With zero boundary Hermite data, the nearest-neighbor residual matrix is nonsingular for every choice of a horizontal or vertical direction at each interior vertex. We prove this using an energy decomposition for univariate Hermite interpolation and the tensor-product structure of the completed mesh. Choosing the directions according to the adjacency relations in $\mathcal{T}$, we recover the original compatibility equations by invertible row operations and thus prove their linear independence. Comparing the dimension counts from the Hermite and smoothing cofactor representations shows that, at the critical bidegree, this independence is equivalent to surjectivity of the compatibility map for edge cofactors. Surjectivity is preserved under degree elevation in either variable.

## From least squares to single-pass SVD: low-rank approximation with sketch-orthonormal bases

https://arxiv.org/abs/2612.38750 | new | math.NA, cs.NA

Authors: Jean-Guillaume de Damas

Abstract: Randomized methods compute a low-rank approximation of a large matrix $A$ from a sample $B = AX$, and differ mainly in the basis of the range of $B$ that they compute: an $\ell_2$-orthonormal basis of $B$ in the double-pass method of Halko, Martinsson and Tropp (HMT), or of its small sketch $Y^TB$ in the single-pass generalized Nystr\"om (GN) method. Characterizing both methods as least squares problems, in the true and in the sketched Frobenius norm, shows that this basis is a purely computational choice. We study the choice of a sketch-orthonormal basis, whose sketch by a subspace embedding is orthonormal, and derive the double-pass soHMT and single-pass soGN methods. soHMT uses the full orthogonal projector and is robust to the loss of orthogonality that degrades HMT with Gram-Schmidt. soGN rewrites GN so that its triangular factor cancels, and we bound its error for any isotropic sketching matrix. Most importantly, the two sketch-orthonormal factors of soGN yield a single-pass SVD of the approximation without computing any $\ell_2$-orthonormal basis in the large dimensions: approximate singular values with provable bounds at the lowest cost, or the exact SVD for two additional Gram matrices that are well-conditioned by construction. Numerical experiments illustrate the robustness of the sketch-orthonormal methods, and show that the exact single-pass SVD is as accurate as existing single-pass approaches, at a lower cost.

## A numerical approach for locally minimizing isoperimetric partitions

https://arxiv.org/abs/2612.38781 | new | math.NA, cs.NA, math.AP, math.OC

Authors: Lia Bronsard, Matthieu Dolbeault, Thanh Truc Huynh, Dominik Stantejsky

Abstract: In this article we propose and study a numerical algorithm for $(N,M)-$isoperimetric partitioning problems with volume constraints. The algorithm is based on a total variation formulation to measure the perimeters of the sets, and an ADMM relaxation and FFT is used to formulate and solve the associated optimality conditions. We validate our method against known examples in 2D and 3D like the sphere and lens cluster, before examining numerically the convergence properties. Based on simulations, we present conjectures for minimizing configurations of the $(3,2)$, $(4,2)$ and $(5,1)$ clusters. Finally, we show how to adapt our numerical method to take into account anisotropy or weights in the perimeter, as well as adding a non-local term.

## Randomized Singular Value Thresholding for Large-scale Matrix Completion

https://arxiv.org/abs/2612.38863 | new | math.NA, cs.NA

Authors: Stefania Bellavia, Lisa Bertini, Davide Palitta, Margherita Porcelli

Abstract: Matrix completion is a classic problem in data science. Given a matrix with a number of missing entries, the goal is to accurately reconstruct the entire original matrix itself. To this end, several strategies have been proposed in the literature with the Singular Value Thresholding algorithm (SVT) being one of the most prominent ones. From a computational point of view, the main bottleneck of SVT is the computation of a singular value decomposition (SVD) at each iteration. Emerging randomization-based strategies have been adopted to lower the cost of these SVDs. However, to the best of our knowledge, no convergence analysis of the overall iterative method has ever been performed. The first contribution of this paper fills this gap. In particular, we provide the right theoretical framework to study the convergence behaviour of SVT in case of inexact SVDs affected by random noise. By building upon our novel results, we also design new, competitive implementations of the randomized singular value thresholding algorithm (RSVT) able to keep the error bounded below a certain threshold while significantly reducing the standard SVT running time. A panel of numerical results showcases the potential of our novel approach.

## Subcell limiting strategies for Legendre-Gauss-Lobatto continuous Galerkin spectral element methods

https://arxiv.org/abs/2612.38936 | new | math.NA, cs.NA

Authors: Cian McDonnell, Andr\'es M. Rueda-Ram\'irez, Oriol Lehmkuhl, Jordi Muela, Jos\'e M. Cela-Paris, Eusebio Valero

Abstract: In this paper, we implement a subcell limiting method for systems of equations of gas dynamics using continuous Galerkin spectral element methods (CGSEM) with collocated Legendre-Gauss-Lobatto (LGL) quadrature. The method, similar to those that have previously been developed for discontinuous Galerkin spectral element methods (DGSEM), blends the convective term of the high-order CGSEM method with a compatible low-order finite volume discretization at the node (subcell) level, while retaining the local conservation properties of the scheme. Using the summation-by-parts property of the continuous Galerkin operators, we rewrite the spatial discretization operator, and a high-order stabilization term based on local projection stabilization (LPS), as flux-differencing formulae. This allows a straightforward blending of the high- and low-order schemes. Depending on the desired outcome, different blending strategies can be employed to heuristically improve the quality of the solution, or provably make the method preserve certain bounds. In particular, we use monolithic convex limiting (MCL) techniques to impose physical (positivity of density and pressure) and numerical admissibility bounds. The method is locally conservative and can handle strong gradients and unphysical oscillations in the solution. We present the method in several cases, with features that are problematic to capture using the standard CGSEM, such as strong shock waves and under-resolved structures. The method is implemented within SOD2D, a GPU-accelerated CGSEM solver.

## Derivative-based dimension reduction for uncertainty quantification

https://arxiv.org/abs/2612.38973 | new | math.NA, cs.NA, stat.CO

Authors: Tiangang Cui, Olivier Zahm

Abstract: Over the past two decades, uncertainty quantification has developed into a discipline for assessing the reliability of predictions made by computer models. It involves two fundamental tasks: propagating uncertainty in the model parameters to quantities of interest, and solving inverse problems to reduce this uncertainty using observational data. In large-scale applications, the high parameter dimension makes both tasks computationally challenging. In many cases, however, the quantities of interest and the observations depend mostly on low-dimensional parameter features, owing to the smoothing properties of the underlying models and the limited information carried by the data. This article provides a unified analysis of such low-dimensional structure. Derivative information is used to identify the features, and functional inequalities, such as the Poincar\'e and logarithmic Sobolev inequalities, yield error certificates for the reduced problem formulated on these features. These certificates determine the features and their dimension for a prescribed accuracy. For forward uncertainty quantification, the analysis recovers derivative-based global sensitivity measures and the active subspace method; for Bayesian inverse problems, it yields the likelihood-informed subspace method, including data-free feature identification and accelerated posterior sampling; and for experimental design, it provides computable bounds on mutual information that guide the selection and compression of data, as well as the joint reduction of data and parameter dimensions.

## GPU-friendly aggressive coarsening for classical algebraic multigrid

https://arxiv.org/abs/2612.39017 | new | math.NA, cs.DC, cs.NA

Authors: \`Adel Alsalti-Baldellou, Carlo Janna

Abstract: When the system matrix changes at every time step, as in multiphase flow simulations, Algebraic Multigrid (AMG) setup, rather than the solve, dominates the runtime. Aggressive coarsening reduces reconstruction costs by producing a lighter hierarchy, but its longer interpolation distances degrade accuracy. We present a robust, GPU-friendly aggressive coarsening framework for classical AMG, implemented in the Chronos library. Our main contribution is the Labelled Modified Independent Set (LMIS), which extends Parallel Modified Independent Set (PMIS) coarsening with labels and a distance-2 test. LMIS provably terminates and bounds the distance between fine and coarse points, with a single depth-1 halo exchange per round and no sparse matrix-matrix multiplications. We pair it with Chronos' energy-minimising long-range interpolation, which provides accurate yet sparse prolongations computed through algebraic operations that map efficiently onto GPUs. Numerical experiments on multiphase flow and biomedical problems show that a single aggressive level shortens setup time by up to 47% and makes the overall solution up to 1.7x faster, with up to 1.7x lower peak GPU memory usage and iterations that are practically independent of the density ratio and mesh size.

## Removable Singularities for an $H^2$-conforming Formulation of the Cahn--Hilliard Equation Using the Virtual Element Method

https://arxiv.org/abs/2612.39058 | new | math.NA, cs.NA

Authors: Anders Dedner, Jimmy Kornelije Gunnarsson, Robert Kl\"ofkorn

Abstract: We present a $H^2$-conforming virtual element method for the Cahn--Hilliard equation with degenerate mobility and logarithmic potential on general polygonal meshes. Starting from the strong form, we derive a primal weak formulation in which the variable mobility gives rise to an additional cubic term, and this pairing allows the removal of singularities otherwise present in the logarithmic formulation. We show that the discrete forms are bounded uniformly, that the fourth-order form is stable, that a G{\aa}rding-type inequality holds unconditionally after convex splitting, and that the forms depend Lipschitz continuously on piece-wise polynomial forms, under a uniform $L^\infty$-bound on the discrete solution. The fully discrete scheme conserves mass exactly, while energy dissipation is numerically observed. Numerical experiments on quadrilateral, triangular and Voronoi meshes confirm the expected convergence rates and illustrate structure-preservation in typical parameter spaces.

## Cut finite element methods for Maxwell's equations and the role of boundary condition treatment

https://arxiv.org/abs/2612.39212 | new | math.NA, cs.NA

Authors: Sebastian Myrb\"ack, Erik Nilsson, Sara Zahedi

Abstract: We develop cut finite element discretizations of the time-harmonic Maxwell equations for electromagnetic cavity problems and investigate the influence of boundary-condition treatment on eigenvalue approximations. Three formulations are considered: the wave formulation, the mixed Kikuchi formulation, and a three-field formulation based on finite element exterior calculus. For each formulation, we construct an unfitted discretization using ghost-penalty stabilization. For the three-field formulation, we introduce mixed ghost-penalty stabilization terms that preserve the underlying discrete divergence structure on unfitted meshes. We compare the formulations using source and eigenvalue problems on fitted and unfitted meshes. For the source problems, all three formulations exhibit the expected convergence behaviour. In contrast to the wave and Kikuchi formulations, the three-field formulation provides an H(div)-conforming approximation of the magnetic flux density, whose divergence constraint is satisfied globally rather than only elementwise. In the eigenvalue experiments, we find that the accuracy of the unfitted discretizations depends strongly on how the boundary conditions are imposed. When a boundary condition is natural, the computed eigenvalues reproduce the expected spectral clusters, and the corresponding eigenspaces are accurately approximated. In contrast, weakly imposing an essential boundary condition on the cut boundary leads to additional discrete eigenvalues and inaccurate approximations of the corresponding eigenspaces. The two boundary conditions considered have complementary roles in the formulations: a condition that is essential in the wave and Kikuchi formulations is natural in the three-field formulation, or vice versa. Consequently, for either boundary condition, one can choose a formulation in which the condition is natural.

## Sharp stability estimates and recursive linearization for the one-dimensional multi-frequency inverse medium problem

https://arxiv.org/abs/2612.39221 | new | math.NA, cs.NA, math.AP

Authors: Yanbo Wang, Dan Liao

Abstract: How far can one extend the frequency band in a single Gauss--Newton step? We consider one-sided impedance data for the one-dimensional Helmholtz equation. For a bounded class of $H^s$ media, $s>7/2$, with positive squared refractive index bounded away from zero and $C^1$ matching to the background, we obtain an $L^2$ stability estimate on $(0,K)$. The Lipschitz constant in the weighted data norm is independent of $K$. The error due to the finite band is bounded by $CK^{-s}$ times the $H^s$ distance between the media. The same estimate holds for the linearization. We also bound the nonlinear remainder by the $L^2$ distance raised to the power $\kappa=2-1/s$, uniformly in $K$. Both exponents are sharp on classes containing a relative neighborhood of the homogeneous medium. For a sufficiently accurate initial guess, these estimates allow the band edge to grow from $k_n$ to $k_{n+1}\le c k_n^\kappa$ with one constrained update per level after initialization. The reconstruction error at level $n$ is $O(\delta+k_n^{-s})$ for pointwise noise of size $\delta$.

## Asymptotic-Recovery-Enriched Fourier Spectral Methods for the Schr\"odinger Equation with Point Singularities

https://arxiv.org/abs/2612.39226 | new | math.NA, cs.NA, math.SP, quant-ph

Authors: Yanjie Li, Sihong Shao

Abstract: In this paper, we propose asymptotic-recovery-enriched Fourier spectral method (AREFSM) for the periodic Schr\"odinger eigenvalue problem with potentials exhibiting isolated point singularities. The proposed method dramatically improves the accuracy of the standard Fourier spectral method (FSM) by augmenting the truncated Fourier space with only a few asymptotic-recovery (AR) functions that capture the dominant high-frequency behavior of the eigenfunctions. To characterize the accuracy of AREFSM, we develop a framework based on the regularity spaces induced by the Schr\"odinger operator and establish an asymptotic decomposition of the eigenfunctions in arbitrary order $r$. We prove that an admissible AR space of order $r$ improves the convergence orders of the standard FSM by $r$ for eigenfunctions in the $H^1$ norm and by $2r$ for eigenvalues. Moreover, the super-convergence order $b$ of FSM is also preserved in AREFSM. For the one-dimensional Dirac delta and three-dimensional Coulomb potentials, we explicitly construct the AR spaces of arbitrary order whose analytical Fourier representations enable efficient implementation. For a fixed recovery order r, the additional computational cost per iteration remains modest compared with that of the fast Fourier transform. Numerical experiments for Dirac delta and Coulomb potentials confirm the theoretical predictions and demonstrate the substantial accuracy gains achieved with only a few additional basis functions.

## Sharper Lower Bounds for Laplace Eigenvalues in Three Dimensions via the Crouzeix-Raviart Interpolation Constant

https://arxiv.org/abs/2612.39230 | new | math.NA, cs.NA

Authors: Lueling Jia, Xuefeng Liu

Abstract: We sharpen guaranteed lower bounds for Laplace eigenvalues on three-dimensional domains by improving the Crouzeix--Raviart interpolation estimate on tetrahedra. Let $C(K)$ be the optimal constant in the $L^2$--$H^1$ estimate for the interpolation error on a tetrahedron $K$ of diameter $h_K$. We prove that the optimal uniform coefficient $\kappa=\sup_K C(K)/h_K$ satisfies $1/(2\pi)\le\kappa\le0.1598$, with a relative gap below $0.41\%$. On a tetrahedral mesh with $h=\max_K h_K$, the standard projection estimate therefore gives $\lambda_k\ge\lambda_{h,k}/(1+(0.1598\,h)^2\lambda_{h,k})$, where $\lambda_{h,k}$ is the $k$th Crouzeix--Raviart eigenvalue. Replacing the previous coefficient $0.3311$ by $0.1598$ reduces the correction term in the denominator by about $77\%$ on the same mesh. We derive the lower bound for $\kappa$ from an explicit solution of a one-dimensional constrained eigenvalue problem. For the upper bound, affine stretching reduces the analysis to two families of tetrahedra in which three longest edges form a star or a path. Gram matrix comparisons and interval arithmetic certify the bound over both families and show that the star family alone determines the supremum. Whether $\kappa=1/(2\pi)$ remains open. For the enriched Crouzeix--Raviart element, we also prove $0.143057208\le\kappa_{\mathrm{ECR}}\le0.148450841$.

## Finite Difference Based Numerics-Informed Neural Networks for the Heat Equation

https://arxiv.org/abs/2612.39432 | new | math.NA, cs.LG, cs.NA

Authors: George Chumbipuma, Adrian Celaya, Beatrice Riviere

Abstract: A neural network method is analyzed for solving the time-dependent elliptic equations on Cartesian grids. The proposed method utilizes a pocket U-Net architecture and an objective function that minimizes the residual of the backward Euler finite difference method. Error bounds are derived that are optimal in the time step and mesh size if the optimizer error is controlled. Numerical results confirm the optimal rates for various grid sizes, appropriate time step sizes and two optimizers. If training of the network occurs at a fraction of carefully selected time steps, the overall computational cost of the neural network method is reduced with no accuracy loss at the final time.

## Space-time Least Squares for Evolution Equations with Boundary Data

https://arxiv.org/abs/2612.39479 | new | math.NA, cs.NA, math.AP

Authors: Robin Smeets

Abstract: Motivated by the linear wave equation, we study space-time least-squares methods for first-order evolution equations with time-dependent coefficients and inhomogeneous boundary conditions. For a general class of spatial operators, we prove well-posedness of the continuous problem and density of regular functions in the corresponding graph spaces. We impose boundary conditions weakly by integration by parts and characterize the boundary data that can be prescribed independently of the forcing and initial values. The natural norm of these data equals the weighted space-time $L^2$-norm of the solution with zero forcing and initial value. We establish quasi-optimality of conforming least-squares approximations and prove convergence under a spatial approximation assumption. We further characterize when the least-squares residual provides a reliable and efficient a posteriori error estimator in the graph norm. The analysis covers mixed Dirichlet, Neumann and absorbing boundary conditions. We illustrate the method numerically for heat transport with relaxation.

## Smolyak is sharp in the uniform norm: Gelfand widths and best hyperbolic cross approximation of mixed H\"older-Zygmund spaces

https://arxiv.org/abs/2612.39499 | new | math.NA, cs.NA, math.CA, math.FA

Authors: Bernd K\"a{\ss}emodel, Kateryna Pozharska, Tino Ullrich

Abstract: We show that Smolyak's algorithm on sparse grids is optimal for the recovery of functions with bounded mixed differences in the uniform norm. For the mixed H\"older-Zygmund space $\mathbf H^r_\infty$ on $\mathbb T^d$, its error $m^{-r}(\log m)^{(d-1)(r+1)}$ with $m$ nodes is the order of the linear widths and even of the Gelfand widths, so no reconstruction from $m$ prescribed continuous linear measurements improves the worst-case order, even if the reconstruction is nonlinear. Smolyak's algorithm is also as good as best uniform approximation from the hyperbolic cross, whose error we show to be of the same order. Both lower bounds were open for $d\ge3$. In contrast, for $d\ge3$ and $r>1/2$ the optimal subspaces for the Kolmogorov widths are better by the factor $(\log m)^{(d-2)/2}$. For the Gelfand widths, we construct a trigonometric polynomial in the common kernel (null space) of the measurements whose small dyadic blocks add up coherently. For best approximation, we test an explicitly constructed function against the error functional of a tailored windowed Frolov cubature rule.

## An adaptive cut finite element method for two-phase flow with surface tension and bending forces

https://arxiv.org/abs/2612.39509 | new | math.NA, cs.NA

Authors: Nanna Berre, Eric Neiva, Andr\'e Massing

Abstract: Cut finite element methods (CutFEM) for two-phase flow have mainly been developed for interfaces with surface tension. We present an adaptive CutFEM for two-phase Navier-Stokes flow that also covers bending forces, as in the Canham-Helfrich model for vesicles. The interface is described by a level set function and can cut the background mesh arbitrarily, with ghost penalties ensuring stability. To treat surface tension and bending in a unified way, we discretize an evolution equation for the scalar mean curvature directly on the cut background mesh. The bending force follows from one further second-order equation, so that continuous finite element spaces suffice and no surface mesh is needed. A Lagrange multiplier on the interface enforces the local inextensibility of vesicle membranes. All these unknowns are computed together with velocity and pressure from a single linear system per time step. The octree meshes are refined and coarsened dynamically, so that the finest elements follow the moving interface. For a rising bubble benchmark, the errors on adaptive meshes are comparable to those on uniform meshes with 4 to 15 times more unknowns. We then simulate the dynamics of inextensible vesicles. In shear flow, the method captures both tank-treading and tumbling, and the inextensibility constraint keeps the membrane length almost unchanged. When passing through a constricted channel, the vesicles deform strongly, in qualitative agreement with results from the literature. In 3D, an initially biconcave vesicle folds into a parachute as it is squeezed into a narrow duct.

## A cut finite element method for fourth-order geometric curvature flows

https://arxiv.org/abs/2612.39554 | new | math.NA, cs.NA

Authors: Nanna Berre, Eric Neiva, Andr\'e Massing

Abstract: We present a cut finite element method for fourth-order geometric flows of closed surfaces, namely surface diffusion and Willmore flow with and without spontaneous curvature. The surface is the zero level set of a finite element function and cuts a fixed background mesh arbitrarily. We discretize an evolution equation for the scalar mean curvature, which is computed together with the normal velocity from one linear system per time step. Continuous finite elements suffice, and no surface mesh is needed. A normal-gradient stabilization controls the discrete functions independently of the cut position and extends the curvature to a neighborhood of the moving surface. For a circle under Willmore flow, we observe first-order convergence of the radius and the curvature. In three dimensions, ellipsoids relax to spheres, a perturbed torus approaches the Clifford torus, and capsules form pearls under Willmore flow with spontaneous curvature. Under surface diffusion, we follow a rod through its pinch-off until the two parts become spheres.

## Scaling and free-stream preservation of upwind summation-by-parts methods on curved meshes

https://arxiv.org/abs/2612.39647 | new | math.NA, cs.NA

Authors: Joshua Lampert, Andrew R. Winters, Hendrik Ranocha

Abstract: Upwind summation-by-parts operators combined with flux vector splitting yield high-order finite difference methods with built-in dissipation. On curved meshes, the formulation of Ranocha et al. [J. Comput. Phys. 520 (2025) 113471, DOI: 10.1016/j.jcp.2024.113471] evaluates the flux vector splitting with the contravariant vectors of the mapping, whose length is proportional to the element size. We show that this scales the dissipation incorrectly. As a consequence, the scheme depends on the unit of length, loses one order of the truncation error under element refinement in two space dimensions, requires time steps proportional to the square of the grid spacing, and does not reduce to the Cartesian scheme. Moreover, it preserves free streams only under conditions on the splitting, the operator, and the mesh, and we correct the corresponding theorem. We compare correctly scaled alternatives that only use the upwind operators, including two variants that preserve free streams for every splitting and every mesh. Numerical experiments for the compressible Euler equations illustrate the accuracy, time step restrictions, robustness, and cost of the variants.

## An improved output error bound for the Reduced Basis Method

https://arxiv.org/abs/2612.39651 | new | math.NA, cs.NA

Authors: Moritz Feuerle, Karsten Urban

Abstract: Rigorous and online-efficient error bounds for reduced basis approximations often consist of the inverse of the inf-sup constant multiplied by the dual norm of the residual. The latter one can be computed online-efficient using an offline-online affine decomposition. The inf-sup constant is often replaced by a lower bound computed e.g. by the natural-norm successive constraint method (SCM). We propose to extend the SCM to output-oriented error bounds for all terms multiplying the affine quantities. This avoids an additional stability estimate in the derivation of error bounds and yields new upper output error bounds. Numerical experiments show that these new bounds are much sharper than existing ones with no additional computational cost.

## A locking-robust quantum finite element formulation for nearly incompressible elasticity

https://arxiv.org/abs/2612.37987 | cross | quant-ph, cs.NA, math.NA

Authors: K. Solanki

Abstract: This manuscript examines how the volume constraint in nearly incompressible elasticity influences the quantum solution of the finite element equations. Interpolating pressure independently of displacement alleviates volumetric locking and leads to an indefinite system of equations. A first-order formulation is developed in which the displacement derivatives enter through maps from the nodes to the integration points. Displacement is represented on a sequence of nested grids, and the lumped mass matrix provides a local scaling for pressure. For a square clamped along one edge, the nonzero eigenvalue magnitudes remain bounded above and away from zero with increasing bulk modulus and mesh refinement, provided the mixed approximation satisfies the inf-sup condition. For a prescribed traction, the normalization required to compute the work on a quantum computer depends on whether the integration point variables are retained. Direct products of the finite element maps give a normalization proportional to the number of auxiliary grids. Retaining the integration point variables reduces this dependence to the square root of the number of grids. Although the smallest nonzero eigenvalue magnitude decreases in the first-order formulation, the reduction in normalization more than compensates for this change on all the meshes examined. Both representations give the same discrete compliance.

## A Memory-Efficient Convolutional Backbone for Operator Learning on Structured Grids

https://arxiv.org/abs/2612.38464 | cross | cs.LG, cs.NA, math.NA

Authors: Kyoungjin Jung, Dongwook Shin

Abstract: We introduce a new convolutional backbone for memory-efficient operator learning on structured grids. Each block maintains a fixed hidden width through repeated cycles of standard, depthwise, and pointwise convolutions. A linear pointwise projection at the end of each block reduces its output to a single scalar field for the next block. With blockwise activation recomputation, the proposed backbone uses 96\% less peak memory than U-Net in the training benchmark on the finest two-dimensional grid tested. On a fixed two-dimensional grid, we show that a single local convolutional block can approximate a sparse layer with finite element connectivity uniformly on compact input sets and that the network satisfies a conditional stability bound. Ablation studies examine the convolution types, block count, hidden width, and number of cycles per block. In two-dimensional Poisson experiments, DeepONet with the proposed branch achieves the lowest relative $H^1$ error with the fewest parameters among the three models tested. As a coefficient predictor in NeuFENet and FE-CON, the backbone attains errors close to the finite element discretization error with substantially fewer parameters than U-Net. For a three-dimensional Poisson problem, the proposed model's error also closely follows the FE discretization error. A single coarse-grid Poisson model provides the initial parameters for deeper fine-grid models across four target problems, including the nonlinear Ginzburg--Landau equation. Parameter transfer reduces the estimated target training time to the baseline loss threshold by 26--70\% with comparable test errors.

## Solving arbitrarily high-dimensional nonlinear filtering problem in real time via mean-field approximation

https://arxiv.org/abs/2612.38861 | cross | math.OC, cs.NA, math.NA

Authors: Jingxuan Zhang, Zeju Sun, Yuewen Chen, Shing-Tung Yau

Abstract: Solving high-dimensional nonlinear filtering (NLF) problem is a challenging task due to the curse of dimensionality. This paper introduces a numerical algorithm capable of solving arbitrarily high-dimensional NLF problems in real time by employing the online and offline method introduced by Yau and Yau and iteratively applying the mean-field approximation. First, with a time-discretization procedure, the NLF problems are reformulated using the Yau-Yau method as a sequence of local Cauchy problems of the forward Kolmogorov equation (FKE) on small time intervals. Next, under suitable structural assumptions, solutions to the FKE on each time interval are successively approximated by tensor products of solutions to an explicit low-dimensional effective equation, in the spirit of mean-field approximation for stochastic particle systems. Explicit error estimates are obtained in terms of the relative entropy between the exact solution to FKE and the approximate mean-field solution. Numerical results with examples including the cubic sensor problem and the Kuramoto model have verified the advantage of the proposed algorithm over existing numerical methods in dimensions up to $10000$. The proposed algorithm opens up new possibilities in a wide range of applications that involve estimation of high-dimensional system state process from noisy observations, by providing a real-time solver to NLF problems that is immune from the curse of dimensionality.

## Physics-Informed Wiener Chaos Operators for It\^o Stochastic Partial Differential Equations with Dynamics-Dependent Uncertainty Fidelity

https://arxiv.org/abs/2612.38890 | cross | cs.LG, cs.NA, math.NA

Authors: Huy Hoang Le, Kim-Anh Nguyen, Guang Lin

Abstract: Accurate mean-field predictions can conceal severe uncertainty quantification errors, while learning operators for It\^o stochastic partial differential equations under temporally white, spatially projected multiplicative noise faces costly trajectory ensembles and non-differentiable paths. We develop a physics-informed Wiener chaos operator method that learns deterministic Galerkin propagators from modal residuals without simulated trajectory supervision. Noise-amplitude preconditioning, exact lifting of band-limited initial states, sparse Wick-Hermite contractions, and separable differentiation enable direct Parseval evaluation of means, variances, and covariances. At fixed stochastic resolution, we establish small-noise-uniform relative variance stability against the closed Galerkin system under explicit boundedness and non-degeneracy assumptions, and derive reference-free modal and variance bounds for closed Burgers systems via flux symmetry and cubic cancellation. Experiments on linear advection-diffusion, convective Burgers, and cubic Allen-Cahn benchmarks show markedly higher relative variance error for Burgers than Allen-Cahn across paired unseen initial conditions against matched classical Wiener chaos references. Modal decompositions trace this gap to amplitude damping near compressive fronts, and an empirical scaling relation combining viscosity with cumulative deterministic compression predicts log-relative variance error on held-out profiles without refitting. Calibrated ensemble screening isolates reliable Burgers predictions before classical fallback, while cross-hardware benchmarks delineate break-even regimes.

# Cross-lists stored in other files of this day

- 2612.39386 in physics.flu-dyn.md: PARA: Patch-based Adaptive multi-Resolution, time-Advancing and scale-equivariant neural hyperbolic PDE solver
