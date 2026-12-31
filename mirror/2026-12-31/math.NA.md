# math.NA, announced 2026-12-31

32 papers in full, 0 cross-lists stored in other files.

## QuasiP: A COCO-Based Toolbox for Continuation of Quasi-periodic Solutions in Nonlinear ODEs

https://arxiv.org/abs/2612.47197 | new | math.NA, cs.NA, math.DS

Authors: Junqing Wu, Jun Jiang, Mingwu Li

Abstract: We introduce a COCO-based toolbox for numerical continuation of quasi-periodic solutions in first and second-order nonlinear ODEs. It enables the computation of quasi-periodic solution branches with torus-doubling characteristics for both autonomous and non-autonomous dynamical systems. It currently integrates two state-of-the-art numerical approaches: namely the multi-step variable-coefficient formulation (m-VCF), which directly solves the partial differential equations governing the invariant torus, and the Fourier series expansion-based shooting method (FSE-SHT), which searches for invariant trajectories satisfying a Poincar\'e map. A robust phase condition is employed to resolve the phase ambiguity of the invariant torus arising from unknown base frequencies. Lyapunov stability analysis is performed as a post-processing step after continuation. Numerical examples demonstrate that m-VCF is highly robust and accurate, and is thus suited to in-depth analysis, while FSE-SHT features fewer unknowns and supports parallel computation, rendering it suitable for high-dimensional systems. Furthermore, the toolbox reduces naturally to the computation of periodic solutions.

## The shape perturbation approach for microscopic geometrical random variations in the stochastic homogenization of elastic materials

https://arxiv.org/abs/2612.47262 | new | math.NA, cs.NA

Authors: Merlin Fallahpour, Helmut Harbrecht

Abstract: We are concerned with the quantification of shape uncertainty in the microstructure of composite materials. We consider a porous material, where the individual holes are randomly perturbed but the underlying statistics is periodic. We linearize the effective tensor with respect to the random shape variation on the unit cell by means of a second order shape Taylor expansion to obtain problems that can be solved by deterministic homogenization. By considering clusters of cells we obtain more accurate approximations to the stochastic homogenization problem under consideration, although the numerical computations can be performed mainly on the unit cell. Numerical results confirm that this approach provides very accurate approximations without requiring a high computational cost. Indeed, the linearized effective tensor approximates the expectation and the variance of the true effective tensor with high accuracy, even for larger values of the perturbation parameter.

## Sparse by design: block preconditioners for gated extreme learning machines

https://arxiv.org/abs/2612.47275 | new | math.NA, cs.LG, cs.NA

Authors: Davide Elia De Falco, Francesco Calabr\`o, Victorita Dolean

Abstract: Extreme learning machines (ELMs) reduce the training of a physics-informed network for a linear differential problem to a single linear least-squares problem. The resulting matrix is dense and ill-conditioned, hence difficult to solve: a dense factorization costs the cube of the number of features, and iterative solvers stall. In this work, we show that multiplying the neurons by the functions of a flat-top partition of unity, called gates, makes the feature matrix sparse, and that its blocks naturally supply the preconditioners. Moreover, on uniform cells, in any dimension and for any activation, every block of the Gram matrices of the features and of their derivatives is a power of the cell size times one of finitely many reference blocks, which in one dimension form a block-Toeplitz matrix. We further analyse preconditioners built from local singular value decompositions. We show that plateau blocks bound the spectrum from below; block Jacobi bounds it from above and makes the preconditioned normal equations banded, so that they are solved directly at linear cost; an additive Schwarz method on overlapping patches of gates has a condition-number bound that is computed once from reference configurations and holds for every number of cells. Gating does not systematically improve accuracy; what it provides is a better structure and a natural preconditioner to accelerate the computations.

## Asymptotic convergence of nonlinear GMRES: sharp rates and irregular residual behavior

https://arxiv.org/abs/2612.47292 | new | math.NA, cs.NA

Authors: Leo G. Rebholz, Fei Xue

Abstract: To address the open problem of characterizing the asymptotic convergence of extrapolation methods, we study nonlinear GMRES near a solution and show that its long-term convergence can be considerably more subtle than its step-by-step residual minimization suggests. Under local smoothness and coercivity assumptions, we establish a sharp uniform local convergence rate in finite dimensions and connect it to the linearized residual iteration. For normal linearizations, residual reduction factors converge along every sufficiently small nonterminating orbit, whereas nonnormality can lead to more complicated behavior. Through explicit examples, we show that finite convergence histories can obscure a substantial change in the worst-case asymptotic rate. We also construct a smooth problem for which the asymptotic behavior depends sensitively on the initial residual direction: even with a locally contractive underlying iteration, the root convergence factor need not exist. This can occur despite the existence of a common limiting distribution of residual reduction factors. These phenomena already arise at depth one, a minimal setting that also has a natural interpretation as adaptive relaxation: each step chooses a relaxation parameter by minimizing an affine model of the residual.

## A propagation condition for uniform boundary observability of semi-discrete wave equations in one dimension

https://arxiv.org/abs/2612.47355 | new | math.NA, cs.NA, math.OC

Authors: Ahmet Kaan Aydin

Abstract: We study which space semi-discretizations of the one-dimensional wave equation are uniformly observable from the boundary when the mesh is refined. We take a nodal approach that considers schemes with one repeated cell, and we prove general theorems based on a propagation condition (PC) on this cell. If (PC) holds, waves cross every mesh without reflection, and the scheme is uniformly observable on any mesh. If it fails, the observability constant grows at least exponentially on uniform meshes. Under (PC) we also prove a two-sided inequality for the energy of the last cell on regular meshes, which allows more general observation designs. To show the power of the method, we apply it to Gauss collocation and finite elements of arbitrary order. We show that Gauss collocation is uniformly observable at every order, while finite elements with the consistent mass and spectral elements are not uniformly observable at any degree.

## Propagate Till You Make It: Fine Shape Registration via Horizontal Random Walks in Shape Space

https://arxiv.org/abs/2612.47479 | new | math.NA, cs.LG, cs.NA

Authors: Shira Faigenbaum-Golovin, Alex Winn, Doug Boyer, Ingrid Daubechies

Abstract: Given a collection of shapes that share similar features but with subtle geometric variations, establishing consistent correspondence across the collection is challenging. Existing registration methods typically rely on pairwise alignment, treating shapes independently, overlooking the intrinsic relationships within the collection. Moreover, by restricting correspondences to existing sampled points, they may miss more accurate correspondences lying between sample. In this paper, we introduce Iteratively Reweighted Shape Registration via Horizontal Random Walks (IRSR), a framework that shifts the registration problem from individual shapes to the geometry of the shape space as a whole. Building on Horizontal Diffusion Maps (HDM), IRSR exploits a joint spectral representation that captures both within-shape geometry and cross-shape relationships. Through an iterative projection and weighted pull-back procedure, the method generates new sampling points on each shape while simultaneously refining the learned shape-space geometry. This establishes a feedback mechanism in which improved registration leads to a refined representation of the shape space, which, in turn, guides subsequent registration. On the theoretical side, we study the spectral convergence of HDM and establish perturbation bounds for its spectral representation. We characterize how geometric and sampling perturbations affect the learned shape-space coordinates, providing a mathematical foundation for the iterative registration framework. We first demonstrate the method on a synthetic model - a manifold of ellipses with varying eccentricities, equal perimeters, and different levels of sampling perturbations. Later, we apply IRSR to a collection of anatomical surfaces motivated by questions in evolutionary anthropology.

## Robust $H(\mathrm{div})$-Conforming Splitting Schemes for the Incompressible Navier--Stokes Equations

https://arxiv.org/abs/2612.47581 | new | math.NA, cs.MS, cs.NA

Authors: Natalia Nebulishvili, Dominik T. Still, Katharina Kormann, Martin Kronbichler, Wolfgang A. Wall, Richard Schussnig

Abstract: This work establishes a higher-order $H(\mathrm{div})$-conforming consistent splitting method for the incompressible Navier--Stokes equations. The formulation combines Raviart--Thomas finite elements for the velocity with a discontinuous pressure approximation, and decouples the Navier--Stokes system. The resulting scheme allows for consecutive solution of the momentum and pressure updates, avoiding a saddle-point system with a minimal number of steps, features consistent boundary conditions, and offers efficient linearization variants. Compared to projection schemes, no splitting error is observed, allowing for arbitrarily high-order time integration. The $H(\mathrm{div})$-conforming approach shows good energy conservation properties, and yields less degrees of freedom than related $L^2$-conforming method of comparable order using the same number of cells. Numerical experiments with an analytical solution demonstrate the expected spatial convergence rates and temporal convergence up to third order, decreasing divergence errors under time-step refinement, and robustness under mesh deformation. Benchmark problems, such as the 3D Taylor--Green vortex and the Orr--Sommerfeld stability problem, are utilized to further assess the method for transitional flows and the evolution of small perturbations.

## Fast on-the-fly error estimation for low-rank approximation

https://arxiv.org/abs/2612.47622 | new | math.NA, cs.NA

Authors: Per-Gunnar Martinsson, Yuji Nakatsukasa

Abstract: This paper describes a fast randomized method for estimating the Frobenius-norm error of a low-rank approximation before its factors have been fully computed. Applications include adaptive rank selection and screening inexpensive but potentially unreliable approximation schemes. The method assesses how well $\operatorname{ran}(F)$ captures $\operatorname{ran}(A)$ for a tall matrix $F$ obtained, for instance, by randomized range finding or by sampling columns of $A$. A small independent Gaussian probe sample $AG$ is fitted to $F$ by sketched least squares, and the residual is evaluated in the original space. For $F$ of size $m\times r$, a fast sketch reduces the cost after acquiring $AG$ from $O(mr^2)$ for orthogonalization to nearly $O(mr)$ plus a small least-squares solve. Since orthogonal projection minimizes the residual norm for the given probes, the usual upper confidence bound on the error remains valid regardless of the quality of the sketch. If columns are added to $F$ independently of the probes, the same probes can be used to test a fixed tolerance at every step, with the same confidence guarantee as for a single check. Measuring the residual in the sketch alone is cheaper, but its reliability depends on the sketch. For generalized Nystr\"om and CUR approximations, available samples can be reused to estimate the error. Numerical experiments illustrate the accuracy of the estimates and demonstrate substantial savings when candidate spaces are inexpensive to construct or are checked repeatedly.

## On the sign and scale of diagonal shifts in Newton's method for multilinear systems

https://arxiv.org/abs/2612.47649 | new | math.NA, cs.NA

Authors: Parisa Tayerani, Mahmood Mousavi

Abstract: A Newton iteration can satisfy a stringent residual tolerance at a root whose sign differs from that of the desired solution. For the multilinear system F(x) = A x^{m-1} - b = 0, weighting row i by e^{x_i} yields the shifted Jacobian J(x) + diag(F(x)) after row scaling. This exponentially weighted (EW) matrix is invertible at the origin for m >= 3 and b > 0, yet a positive start can still converge to a negative solution. For a semi-symmetric strong M-tensor with positive solution 1, EW converges from all sufficiently small positive starts to -1 for odd m and to +1 for m = 4, and this sign selection persists under small perturbations of b. Along an invariant line, a specific target magnitude makes the second linear system inconsistent. In two sparse families with nonuniform solutions and dimensions up to 512, all 432 EW runs at orders three and five passed the residual test near the negative solution. In dense order-three tests, unconstrained trust-region and Levenberg-Marquardt iterations reached mixed-sign endpoints from small positive starts. Comparisons with a nonnegative diagonal shift and a positive homotopy separate the effects of sign, scale and initialization on root selection. When the 640 Newton and EW runs of two dense studies were repeated, 37 classifications changed; all 37 lie on paths where the predicted rounding error reached the size of the iterate.

## Improved singular Zienkiewicz elements in arbitrary dimension

https://arxiv.org/abs/2612.47667 | new | math.NA, cs.NA

Authors: Tairui Bei, Yuwen Li

Abstract: We modify the rational bubbles of the singular Zienkiewicz triangle so that their sum is the cubic bubble of the triangle. As a result, the order of interpolation error is raised by 1 without changing the 12 degrees of freedom. Extending this idea to tetrahedra, we construct a $C^1$ element with 64 degrees of freedom whose shape function space contains $P_5$. More generally, for every $d\ge2$ and $k\ge 2^{d-1}+1$ we construct a $C^1$ element on a $d$-simplex containing $P_k$. On each facet we use the polynomial $C^1$ element in dimension $d-1$ for the function value trace and polynomials of degree at most $k-1$ for the normal derivative trace. We prove unisolvence and an interpolation error estimate of order $k-1$ in $H^2$. As an application of the improved singular Zienkiewicz triangular element, we derive a divergence-free Stokes element with 12 degrees of freedom per triangle for the velocity. Compared with the lowest-order Guzm\'an--Neilan Stokes element, it raises the order of velocity accuracy from 1 to 2 without adding extra degrees of freedom.

## Uniform exponential decay property of a fully discrete FD approximation to variable coefficients 1-d wave equation with boundary damping

https://arxiv.org/abs/2612.47755 | new | math.NA, cs.NA

Authors: Rashmita Baruah, P. Danumjaya, Anil Kumar, Amiya Kumar Pani

Abstract: This paper investigates the uniform exponential stabilization of semidiscrete and fully discrete finite difference approximations to a one-dimensional variable-coefficient wave equation with boundary damping and a nonnegative, spatially dependent internal damping coefficient $\gamma(x)$ that may vanish on subsets of the domain. Using a first-order mixed formulation in terms of velocity and flux, we derive discrete energy identities and multiplier estimates without introducing artificial numerical viscosity, thereby controlling high-frequency numerical modes uniformly with respect to both the spatial mesh size $h$ and the time step $\tau$. Under condition $a(x) + x a_x(x) \ge \delta > 0$, we establish a mesh-independent exponential energy decay that holds uniformly up to the vanishing internal damping limit $\gamma \to 0$, and analyze its implications for long-time numerical convergence. We further relax this hypothesis to the gradient bound such as $|a_x(x)| \le M$, distinguishing between strictly positive interior damping ($\gamma\geq \gamma_0 > 0$, where $M \geq a_0$ ) and the vanishing damping limit ($\gamma \to 0$, where $M < a_0$ with $0<a_0 \leq a(x)$ ). Finally, computational experiments confirm our theoretical decay rates across smooth and degenerate regions, and demonstrate that uniform mesh-independent decay holds even for alternating sign high frequency initial flux when $M > a_0$ and $\gamma \equiv 0$.

## HX preconditioners for symmetric-matrix-valued problems in $H(\operatorname{div})$ with applications to planar elasticity

https://arxiv.org/abs/2612.47767 | new | math.NA, cs.NA

Authors: Addison Cartmell, Jay Gopalakrishnan, Will Pazner

Abstract: We describe and analyze a Hiptmair-Xu preconditioner for symmetric-matrix-valued problems in $H(\operatorname{div})$. The preconditioner uses symmetric-matrix-valued $H^1$-conforming and scalar $H^2$-conforming finite element spaces as auxiliary spaces. The construction is applicable to a wide range of elements, requiring only four mild assumptions that are satisfied by many elements in the literature, among them the Johnson-Mercier, Arnold-Douglas-Gupta, Arnold-Winther, Hu-Zhang, and Huang-Zhang-Zhou-Zhu elements. We use properties of the discrete elasticity complex to prove robustness of the preconditioner with respect to mesh size and mass-weighting parameter. A practical algorithm can be constructed by using multigrid approximations for the auxiliary space solvers. Numerical experiments corroborate the theoretical results. We demonstrate the effectiveness of the preconditioner on a linear elasticity problem in the Hellinger-Reissner formulation in the nearly incompressible regime.

## Exponential stability of the semi-implicit Euler method for hybrid stochastic differential delay equations with super-linear coefficients

https://arxiv.org/abs/2612.47845 | new | math.NA, cs.NA, math.ST, stat.TH

Authors: Wei Liu, Can Lv, Xinyi Wang

Abstract: The stability of the semi-implicit Euler method is proved for a class of hybrid stochastic differential delay equations (HSDDEs), both of whose drift and diffusion coefficient may contain super-linear terms. We focus on the effect of Markovian switching in the HSDDEs and show that the numerical method is able to reproduce the mean-square exponential stability of the underlying stochastic system even when some subsystems are unstable. Numerical simulations are provided to illustrate the theoretical result.

## Convergence and Richardson extrapolation of the Wilson flow in lattice Yang-Mills theory

https://arxiv.org/abs/2612.48297 | new | math.NA, cs.NA, hep-lat, math-ph, math.MP

Authors: Tsogtgerel Gantumur

Abstract: The Wilson flow is the gradient flow of Wilson's plaquette action for lattice gauge fields. We prove that it converges with second order to the Yang-Mills heat flow, for smooth solutions on the flat torus in dimensions d>=2 and compact matrix structure groups. If the initial link variables are the parallel transports of the initial connection, the estimate holds in every fixed discrete Sobolev norm, and no gauge transformation is needed to compare the two solutions. The main difficulty is that, because of gauge invariance, the equation has no diffusion along the gauge orbits. We prove stability in two ways, by adding a gauge term that restores the missing diffusion, as in the DeTurck trick, and by estimating the original equation directly. The first argument also covers small perturbations of the initial data, down to the scale-critical Sobolev index d/2-1. Furthermore, we show that the error has an expansion in even powers of the mesh size, with coefficients independent of the mesh. Richardson extrapolation from two meshes therefore cancels the leading term, and gives fourth-order accuracy. This is an alternative to the Zeuthen flow, which removes the leading error by modifying the flow equation. Extrapolation from m meshes gives accuracy of order 2m. The initial link variables need not be the exact parallel transports, and the values of the connection at the link midpoints are sufficient for every m.

## Randomized Tucker Tensor Train Decompositions Using Singular Value Decomposition for High-Dimensional Tensors

https://arxiv.org/abs/2612.48340 | new | math.NA, cs.NA

Authors: Zuojie Yu, Wensheng Jia, Maolin Che

Abstract: In low-rank tensor decomposition of high-dimensional data, Tucker Tensor Train (T3) decomposition integrates Tucker and Tensor Train decompositions, simultaneously characterizing multi-mode interactions and chain-like low-rank structures. This paper proposes accelerating the T3 decomposition algorithm via randomization and a hierarchical hybrid strategy with deterministic fallback. Unlike independent randomization applied separately in each mode, the randomization is uniformly embedded into the alternating Tucker and Tensor Train steps, accompanied by a hierarchical hybrid strategy with deterministic fallback. Experimental results demonstrate that, compared with the deterministic T3-SVD, the randomized T3-rSVD achieves significant speedup while maintaining comparable reconstruction accuracy.

## Patch stabilization for cut finite element method with large polynomial degrees

https://arxiv.org/abs/2612.48411 | new | math.NA, cs.NA

Authors: Buyang Li, Guotao Lin

Abstract: Unfitted finite element methods simplify mesh generation by allowing computational meshes to be independent of physical boundaries. Although ghost-penalty stabilization yields condition-number bounds independent of the cut position, the resulting condition numbers can still grow exponentially with the polynomial degree $p$, limiting high-order accuracy and solver efficiency. We propose and analyze a degree-scaled patch-projection stabilization that eliminates this exponential growth while retaining the full continuous active finite element space, without cell aggregation or degree-of-freedom elimination. For symmetric Nitsche discretizations of the Dirichlet Poisson problem on simplicial meshes, we establish cut-independent stability, $hp$-error estimates, and $O(p^4h_{\min}^{-2})$ $L^2$ operator conditioning. To control the unpreconditioned stiffness matrix, we construct a conforming Lagrange basis for every degree $p$ by maximizing determinants in edge, face, and interior bubble spaces. In this basis, the Euclidean stiffness-matrix condition number grows only polynomially with $p$, uniformly in the cut configuration. Two- and three-dimensional numerical experiments confirm substantially slower condition-number growth at high degrees while maintaining high accuracy.

## Mixed finite element discretizations and BDDC preconditioners for the extracellular--membrane--intracellular model

https://arxiv.org/abs/2612.48445 | new | math.NA, cs.NA

Authors: Hanyu Chu, Miroslav Kuchta, Luca Franco Pavarino, Stefano Zampini

Abstract: The extracellular--membrane--intracellular (EMI) model couples intracellular and extracellular conduction through dynamic membrane conditions. We compare two mixed schemes for the current density and bulk potential with a three-field scheme that retains the membrane potential as a Lagrange multiplier. All three use lowest-order Raviart--Thomas elements and piecewise-constant potentials. One two-field scheme uses the jump of the previous bulk potential as the membrane datum. In our tests, its flux and bulk-potential errors grow as the time step decreases at fixed mesh size. The other two-field scheme uses the time derivative of the constitutive relation. We show that it reproduces both bulk fields of the three-field scheme at every step if the initial flux is compatible with the initial membrane potential. The three-field scheme exhibits first-order spatial convergence. For the resulting saddle-point system, we construct a balancing domain decomposition by constraints (BDDC) preconditioner whose averaging preserves local current balance and the membrane constraint. After eliminating interior unknowns and under stated regularity and trace-compatibility assumptions, we prove an effective condition number bound of $C(1+\log(H/h))^2$ on a benign quotient space, with $C$ independent of the time-step size, the number of subdomains, and conductivity jumps. Two- and three-dimensional experiments confirm robustness to mesh refinement, subdomain count, time steps from $10^{-6}$ to $0.05$, and conductivity contrasts exceeding $10^{6}$. Weak-scaling tests on a synthetic three-dimensional cell monolayer with up to 16384 MPI processes show that adaptive coarse spaces keep iteration counts moderate and that three-level BDDC substantially reduces setup and solve times at scale.

## A Conservative Mixed Virtual Element Method for the Nonlinear Schr\"odinger Equation

https://arxiv.org/abs/2612.48469 | new | math.NA, cs.NA

Authors: Xianxian Cao, Zhen Guan, Meng Li, Junjun Wang

Abstract: In this paper, we develop a fully discrete mixed virtual element method for the two-dimensional nonlinear Schr\"odinger equation on polygonal meshes. The method combines an $H(\operatorname{div})$-conforming virtual element space with the leapfrog time discretization. For the first time, a series of discrete functional inequalities are established and rigorously proved in the mixed virtual element framework considered here. Based on these inequalities, we derive an unconditional optimal error estimate for the scalar variable without any coupling condition between the spatial mesh size $h$ and the time step $\tau$. Numerical experiments on different types of meshes verify the theoretical convergence rates and demonstrate the mass and energy conservation properties of the proposed method.

## A Dual-Space Langevin Sampling Framework for Linear Inverse Problems with Nonsmooth Regularization

https://arxiv.org/abs/2612.48506 | new | math.NA, cs.NA

Authors: Chaofeng Dong, Qinian Jin, Wei Wang, Yuxin Xia

Abstract: We develop a dual-space Langevin sampling method for linear inverse problems with strongly convex, possibly nonsmooth regularizers. We exploit the differentiability of the convex conjugate to construct a dual posterior of Gibbs form relative to a Gaussian reference measure without smoothing the regularizer. A recovery map derived from convex duality induces the corresponding primal distribution. We prove that both measures are well defined and locally Lipschitz in the data with respect to the Hellinger distance. For finite-dimensional data, we introduce the Dual Unadjusted Langevin Algorithm (DULA), which generates a Markov chain in the data space. The recovery map sends the dual posterior mode to the unique Tikhonov minimizer. We derive second-moment bounds and nonasymptotic Wasserstein sampling error estimates for the dual and primal iterates. For fixed data dimension, under a source condition and suitable choices of parameters and burn-in, the laws of the primal iterates converge to the point mass at the regularizer-minimizing solution at rate $O(\sqrt{\delta})$ in $2$-Wasserstein distance as the noise bound $\delta\to0$. The sample averages have mean-square error $O(\delta)$. Numerical experiments in seismic travel-time tomography and computed tomography illustrate the effectiveness of DULA in recovering sparse and piecewise constant structures.

## Enhancing Eigenvalue Approximation by Continuous Interior Penalty Finite Element Method

https://arxiv.org/abs/2612.48621 | new | math.NA, cs.NA

Authors: Yuhang Zi, Haijun Wu

Abstract: We analyze a continuous interior penalty finite element method (CIP-FEM) for the Laplace eigenvalue problem and establish optimal order error estimates for general penalty parameters. For Cartesian meshes, an explicit formula of the penalty parameter for the CIP-FEM of any order is given to enhance the eigenvalue approximation, yielding a two-order improvement in the convergence rate compared with the standard FEM of the same order. Numerical tests illustrate the error estimates for eigenvalues and demonstrate the improved convergence order of the CIP-FEM.

## A variational formulation of the hierarchical Poincar\'e-Steklov method

https://arxiv.org/abs/2612.48710 | new | math.NA, cs.NA

Authors: Per-Gunnar Martinsson, Mats G. Larson

Abstract: We introduce a variational formulation of the hierarchical Poincar\'e-Steklov (HPS) method for second-order elliptic boundary value problems in two dimensions. Variational HPS (vHPS) retains local spectral collocation and hierarchical elimination, but replaces pointwise flux equilibrium by energy pairings of the local discrete harmonic extensions. For symmetric coercive problems, if the local collocation problems are uniquely solvable, the global trace matrix is symmetric positive definite after imposing the Dirichlet data, and remains so under hierarchical elimination. A conforming closed-edge formulation retains shared corner unknowns and yields the best approximation in energy among the admissible fields generated by the local collocation solves. A lifted open-edge formulation removes independent corner unknowns to preserve the block structure of corner-free classical HPS. For scalar-diffusion problems with smooth coefficients and solutions on tensor-product rectangular meshes of the unit square, we prove convergence of order $h^q$ in energy and $h^{q+1}$ in $L^2$ at fixed degree, where $q$ is the degree of the independent edge data. The leaf degree is $p=q$ for closed edges and $p=q+2$ for lifted open edges. For Poisson problems, the closed-edge $L^2$ convergence order is one (for even $q$) or two (for odd $q$) higher than that established for certain classical HPS discretizations at the same leaf degree. Numerical experiments show stable behavior at $q\ge 20$, and typically lower rounding-error floors than classical HPS on problems with nonidentical leaves. In Helmholtz tests, both variants often attain a given accuracy on coarser meshes than classical HPS. Compression experiments indicate that both formulations retain the rank structure exploited by accelerated HPS solvers. Triangular patches illustrate geometric flexibility and the potential for local refinement.

## Stability Analysis and Finite Volume Approximation of Non-Isothermal Incompressible Viscoelastic Flows in Bounded Domains

https://arxiv.org/abs/2612.48801 | new | math.NA, cs.NA

Authors: Changjuan Zhang, Yong Wang, Wenpei Wu

Abstract: We study the initial-boundary value problem for the incompressible non-isothermal elastic Navier-Stokes equations. For initial data close to a constant equilibrium state in $H^2$, we prove the global existence and uniqueness of the solution and its exponential decay to equilibrium. We also construct a finite volume approximation in two and three dimensions, and prove the positivity of the numerical temperature and a fully discrete relative free energy identity. Numerical experiments concern the accuracy of the scheme and the evolution of small perturbations.

## A randomized low-regularity integrator for the cubic NLS with white-noise dispersion

https://arxiv.org/abs/2612.48825 | new | math.NA, cs.NA

Authors: Bing Li, Yifei Wu, Fangyan Yao

Abstract: We prove first-order strong convergence in time of an explicit, fully discrete randomized integrator for the cubic nonlinear Schr\"odinger equation with white-noise dispersion on $\mathbb{T}^d$. For deterministic initial data $u_0\in H^s(\mathbb{T}^d)$, with $s=1$ if $d=1$ and $s>d/2$ if $d\geq2$, we obtain the error bound $$ \left(\mathbb{E}\max_{0\le n\le M}\|u(t_n)-u_N^n\|_{L^2}^2\right)^{1/2} \le C(h+N^{-s}) $$ on a short deterministic time interval. The expectation is taken over both the Brownian motion and the random sampling times. The time step $h$ and the Fourier cutoff $N$ can be chosen independently. The method is based on a decomposition of the cubic phase into a term depending only on the frequency of $\bar u$ and a sum of cross terms. For $s<2$, we average the oscillatory factor associated with the first term over a frequency-dependent number of independent random times to avoid a loss of two spatial derivatives. For the remainder of the cubic interaction, all Fourier modes share a single random time per step. Here the second-order spatial derivatives cancel, and we use fourth-moment estimates for the gradient to bound the quadrature error. With fast Fourier transforms, each step costs $O(N^d\log(2+N))$ operations, including the cost of sampling the Brownian path.

## On the nonlinear Schr\"odinger equations with self-steepening effects: high-order structure-preserving algorithms and simulations of integrable turbulence and rogue waves

https://arxiv.org/abs/2612.48832 | new | math.NA, cs.NA

Authors: Meng Li, Feng Wang, Huifei Wang

Abstract: Nonlinear wave propagation in dispersive media exhibits rich dynamical behaviors, including the formation of localized coherent structures, integrable turbulence, and rogue waves. The interplay between dispersion, nonlinear interactions, and the self-steepening effect can lead to complex wave-field dynamics and pronounced amplitude fluctuations. The nonlinear Schr\"odinger equation with self-steepening (SSNLSE) provides a mathematical framework for investigating these phenomena. In this work, we develop high-order structure-preserving space-time finite element methods for the SSNLSE and its generalized form, achieving high-order accuracy in both space and time while simultaneously preserving mass, energy, and momentum. From a theoretical perspective, the relationship between the peak drift velocity and the self-steepening effect is established via linearized plane-wave analysis and subsequently verified numerically. Rogue waves and integrable turbulence are systematically investigated under two types of random initial data. In particular, the evolution of random wave fields, the formation and development of rogue waves, and their associated statistical and spectral properties are numerically explored. Moreover, the effects of self-steepening and other model parameters on the occurrence and statistical characteristics of extreme wave events are examined. The numerical results provide new insights into the complex dynamics of nonlinear wave systems with self-steepening effects and demonstrate that the proposed high-order methods can effectively capture long-time evolution while achieving high-order accuracy and preserving the underlying physical invariants.

## Random Batch Method for System with Signal-Dependent Diffusion: Convergence Rate and Solution Behavior

https://arxiv.org/abs/2612.48871 | new | math.NA, cs.NA

Authors: Jingyuan Hu, Yueying Yang, Li Chen, Zhiwen Zhang

Abstract: We investigate the random batch method for interacting particle systems with nonlocal nonlinear diffusion. The nonlocal diffusion coefficient for each particle is approximated using only particles within the same randomly chosen batch, reducing the cost of evaluating interactions. We establish mean-square estimates for the continuous-time systems and their explicit Euler--Maruyama schemes separately. Under suitable strong convexity conditions, the mean-square error is bounded uniformly in time for both the continuous systems and the Euler schemes. Furthermore, we carry out numerical experiments for signal-dependent Keller--Segel systems using the random batch method, considering a singular Bessel kernel and vanishing background diffusion. The results illustrate the critical-mass phenomenon predicted by the theory on bounded domains.

## Shape optimization of waveguide junctions with Boundary Integral Neural Networks

https://arxiv.org/abs/2612.49000 | new | math.NA, cs.LG, cs.NA, math.OC

Authors: Mehdi Elasmi, Tim Laufer, Nilo Schwencke, Willy D\"orfler

Abstract: We consider time-harmonic scattering of a guided mode at a two-dimensional junction connecting two semi-infinite waveguides with Dirichlet walls. The problem is reduced to the bounded junction by exact Dirichlet-to-Neumann (DtN) operators on the ports and recast as a direct boundary integral equation, whose unknown Cauchy data are represented by a Boundary Integral Neural Network (BINN) trained on the residual of the collocated equation. Our goal is to optimize the shape of the junction such that the transmitted energy is maximal. The walls are parametrized by Non-Uniform Rational B-Spline (NURBS) curves with $C^1$ coupling to the guides, and we propose a BINN-based shape optimization: a trust-region method with a BINN that receives the shape parameters and the wave number as additional inputs and serves as a differentiable surrogate of the transmission, followed near the optimum by a trust-region quasi-Newton method with shape gradients from a forward and an adjoint BINN. The first phase explores the design space non-locally, the second refines the design locally with the accuracy of a BINN trained for a single shape. In numerical studies, the BINN accurately reproduces boundary element solutions, including those of strongly reflecting junctions. For a sharp S-bend, the optimization with a broadband objective and a bending-energy penalty yields a smooth junction that transmits almost all of the incident energy over the design band and coincides with the design of an adjoint-based optimization with a boundary element method.

## Provably stable open boundaries for shallow water flows over variable bathymetry

https://arxiv.org/abs/2612.49097 | new | math.NA, cs.NA

Authors: Andrew R. Winters

Abstract: We construct numerical boundary flux functions for the two-dimensional shallow water equations with a variable bottom topography that provably bound the boundary contribution to the total energy, which is the mathematical entropy, by external data in every flow regime. In the spirit of Roe, the fluxes are built from characteristic variables and the signs of the flux Jacobian eigenvalues. Here, however, the characteristic variables are nonlinear and derived from an energy analysis of the full nonlinear equations. This analysis yields a one-parameter family of boundary matrices, and the free parameter is fixed by requiring congruence to the diagonal matrix of eigenvalues. The bottom topography then enters the characteristic variables through the total water height and a solution dependent scaling. We derive explicit fluxes for subcritical and supercritical inflow and outflow that are consistent, reduce to known versions in the absence of a bottom topography, and can be used in any discretization that weakly imposes boundary conditions through a numerical flux. In numerical experiments with a high-order discontinuous Galerkin spectral element method, the fluxes remain stable on curved boundaries and in long-time simulations for which standard boundary treatments can crash, as well as when a moving shoreline crosses an open boundary. We also show that the bound restricts the reference level of the bottom topography, e.g., when heights are measured from the mean sea level, and give a simple remedy.

## RL-SPAI: Algebraically Guided Reinforcement Learning for Sparse Approximate Inverse Preconditioning

https://arxiv.org/abs/2612.47904 | cross | cs.LG, cs.NA, math.NA

Authors: Xiaofeng Guo, Meiyue Shao, Muzhi Song

Abstract: Sparse approximate inverse (SPAI) preconditioners are attractive for accelerating the convergence of Krylov subspace methods on large-scale unstructured sparse linear systems. We propose IBEX-SPAI, a purely algebraic dynamic SPAI algorithm that combines adaptive nonzero allocation with exact residual-reduction evaluation, replacing the Grote--Huckle approximation at negligible extra cost. However, it still relies on greedy pattern augmentation and lacks a sequence-level perspective. To overcome this limitation, we propose the RL-SPAI framework, which integrates reinforcement learning into SPAI construction and uses algebraic information to keep the search space tractable. Experiments with multiple Krylov solvers on unstructured sparse matrices of orders $10^3$--$10^7$ from the SuiteSparse Matrix Collection show that IBEX-SPAI outperforms the Grote--Huckle method at comparable or lower setup cost. Moreover, preconditioners constructed by RL-SPAI with Proximal Policy Optimization deliver stronger performance than both classical algebraic and graph neural network methods.

## A Regularized Inexact Dual Barrier Method for Sparse Semidefinite Programming with Sketching-Based Preconditioning

https://arxiv.org/abs/2612.48171 | cross | math.OC, cs.NA, math.NA

Authors: Stefania Bellavia, Pinki Khatun, Greta Malaspina, Margherita Porcelli

Abstract: We present a regularized inexact dual logarithmic barrier framework for large-scale semidefinite programming with sparse dual matrices. Operating in the dual space, the method avoids forming dense primal matrices until the last iteration. The regularization is exploited twice: it makes the barrier subproblems strongly convex, so that convergence is established under weaker assumptions than for the unregularized method, and it adds a positive shift to the ill-conditioned Newton systems, which allows us to solve them by a Randomized Nystrom preconditioned Conjugate Gradient method (RNys-PCG). We prove convergence of the method and derive probabilistic bounds on the number of RNys-PCG iterations. Numerical experiments on maximum cut and matrix completion problems show substantial speedups over traditional preconditioning techniques.

## KL convergence of SGLD algorithm under a fourth-moment stochastic-gradient noise assumption

https://arxiv.org/abs/2612.48437 | cross | cs.LG, cs.NA, math.NA, math.PR, stat.ML

Authors: Iosif Lytras

Abstract: Stochastic gradient Langevin dynamics has been a very popular machine learning algo- rithm in Machine learning for both sampling and optimization tasks. The article tackles the problem of bounding the KL divergence of the SGLD algorithm and the Langevin SDE in the long run, under a fourth moment stochastic gradient noise assumption. We also provide non-asymptotic rates of convergence guarantees for the performance of the algorithm from sampling under Log-sobolev inequality matching the state of the art rates of the full-gradient case. We also provide similar results, for the convex case. We apply our estimates to give non-asymptotic guarantees for the performance of SGLD algorithm as an optimizer in both non-convex and convex regimes.

## Finite-Data Exactness of JetEDMD

https://arxiv.org/abs/2612.48444 | cross | math.DS, cs.NA, math.NA

Authors: Taiki Yamada, Masahiro Ikeda, Isao Ishikawa

Abstract: Data-driven estimation of the Koopman operator is usually justified in the limit of infinitely many data. From finitely many data, Extended Dynamic Mode Decomposition (EDMD) recovers the matrix representing the operator on a finite-dimensional space of observables exactly if this space is invariant, a condition rarely satisfied by nonlinear systems. We prove that Jet Extended Dynamic Mode Decomposition (JetEDMD), a generalization of EDMD based on jets in a reproducing kernel Hilbert space, is exact under a weaker condition: the Koopman generator only needs to map the space into a larger finite-dimensional one. For suitable kernels, including the Gaussian and exponential kernels, every polynomial vector field with an equilibrium satisfies this condition, and finitely many samples in general position suffice for exact estimation. This class contains genuinely nonlinear systems, such as multistable systems and systems with a limit cycle. The estimated matrix then provides the exact Taylor coefficients of analytic Koopman eigenfunctions at the equilibrium up to a finite order. Combining these local coefficients with Pad\'e approximation, we recover limit cycles as singularities of the eigenfunctions, exactly for the Hopf normal form and approximately for the van der Pol oscillator.

## Scale-Invariant Solutions of Overdetermined Linear Systems

https://arxiv.org/abs/2612.48639 | cross | math.OC, cs.NA, math.NA

Authors: Mark H. Holmes

Abstract: Multiplying one equation of an inconsistent system by a nonzero constant can change the least-squares solution. We seek a fit that is invariant under independent rescalings of the equations and equivariant under invertible changes of coordinates in the unknowns. We measure distances to the hyperplanes defined by the equations and update the metric by Tyler's iteration. Although the trace-normalized metric can approach a singular matrix, we prove that the entire map from the right-hand side to the fitted unknowns converges for every design of full column rank with nonzero rows. Its limit is independent of the positive starting weights. Among weighted least-squares operators and their limits, it uniquely minimizes the variance of the leverage scores. We characterize the limit by a probability distribution on square subsystems. Row ranks determine whether the operator error decays geometrically or has exact order $1/k$. The same ranks specify a sequence of smaller fits that recovers the limit. An exact perturbation identity describes the effect of changing the coefficients when two fits have matching leverages.
