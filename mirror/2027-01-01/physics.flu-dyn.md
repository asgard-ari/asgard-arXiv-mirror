# physics.flu-dyn, announced 2027-01-01

18 papers in full, 4 cross-lists stored in other files.

## Squeezing flow in a poroelastic medium between a rigid particle and a plane

https://arxiv.org/abs/2612.49258 | new | physics.flu-dyn, cond-mat.soft

Authors: Yuan-Nan Young, James J. Feng

Abstract: We study squeezing flow in a poroelastic medium as a rigid sphere moves under a constant load toward a planar wall, expelling pore fluid and deforming the solid skeleton. In the lubrication limit, we derive a model that couples pore pressure, finite skeleton deformation, and relative phase motion, with particle motion determined by the leading-order force balance. We compare two networks whose elastic moduli differ by a factor of ten, keeping all other material properties fixed. In the stiff network the sphere slows to a stop at a finite distance from the wall as the skeleton takes up the applied load. The center pressure falls as the interstitial flow subsides. A separate static calculation also gives the equilibrium gap at which elastic stress alone supports the load. At small strain the distance the sphere travels before arrest is inversely proportional to the compressional modulus. By treating the network as a set of vertical columns that compress in one dimension, we estimate the minimum stiffness required for arrest before local fluid depletion. In the soft network the sphere continues to descend, and the minimum fluid fraction on the axis falls toward zero. The center pressure rises even as the fluid carries a decreasing share of the load. For both constant interphase friction and the Kozeny--Carman permeability law, fluid depletion cannot occur in finite time if the divergence of the fluid velocity stays bounded above.

## Matrix-free input-output analysis of wavy-wall channel flow with a physics-informed preconditioner

https://arxiv.org/abs/2612.49279 | new | physics.flu-dyn

Authors: Jino George, Baole Wen, Chang Liu

Abstract: Input-output analysis has been widely employed to uncover flow sensitivity and inform flow control, while existing approaches are limited in their state-space dimension or rely on an efficient time stepper for large-scale problems. This work presents a matrix-free frequency-domain framework for input-output analysis of wavy-wall channel flow with two-dimensional base flows. This method only needs the action of the forward and adjoint frequency response operators without explicitly forming large-scale matrices. The associated large-scale systems of linear equations are iteratively solved using the generalized minimal residual method with a novel physics-informed preconditioner based on the resolvent operator associated with the streamwise-averaged base flow. We compare the accuracy and computational efficiency of the proposed matrix-free method with those of the previously developed sparse-matrix method for wavy-wall channel flow. The leading singular value and singular vectors show close agreement, while the matrix-free method is $19$ times faster than the sparse-matrix method and consumes only $1.8 \%$ of the memory demanded by the sparse-matrix method at the same spatial resolution of $170\times 170$. The matrix-free method further allows input-output analysis up to the grid size of $600\times 600$, corresponding to the state-space dimension of $\mathcal{O}(10^6)$, an order of magnitude larger than what is allowed by the sparse-matrix method with the same computational resources. We then conduct input-output analysis of flow between streamwise wavy walls at a higher Reynolds number enabled by this matrix-free method, and the resulting forcing mode shows a thinner peak compared with that at a lower Reynolds number.

## The origin and growth of inertial drag in porous media

https://arxiv.org/abs/2612.49286 | new | physics.flu-dyn, physics.comp-ph

Authors: Mohammad Jadidi

Abstract: Inertia raises the pressure drop across a porous medium above the value given by Darcy's law. This inertial drag is described by correlations with constants fitted to each medium. It remains uncertain where in the pores it arises, and whether it can be predicted without an inertial simulation or experiment. Both questions are examined with 4025 lattice-Boltzmann simulations of 17 classic and random media and six lattices based on triply periodic minimal surfaces. Three lattices are tortuous, with winding channels, and three are pore-throat lattices, with wide chambers joined by narrow throats. An exact relation, known for ducts, shows that the inertial drag is the viscous dissipation of the departure of the mean flow from the Stokes flow and of the fluctuations. This dissipation is distributed along the channels in tortuous lattices but concentrated near the throats in pore-throat lattices. At weak inertia, the relation predicts the drag from two creeping-flow solutions with a median error of 3%. A new correlation developed in this study, the two-number drag law, extends the prediction to strong inertia. Its two numbers are the onset coefficient and the share of the pore space with a straight path along the flow. For media outside its fit, with the onset taken from slow-flow simulations, the median error is 10%, compared with 47% for the Ergun law. For lattices, it is 11% from creeping flow and geometry alone. Against two experiments on printed lattices, the error is 14 to 33%.

## Reciprocal theorem for elastoinertial rectification of oscillatory flow in a weakly deformable three-dimensional channel

https://arxiv.org/abs/2612.49373 | new | physics.flu-dyn

Authors: Shrihari D. Pande, Evgeniy Boyko, Ivan C. Christov

Abstract: Oscillatory flows in deformable channels generate a steady (rectified) flow by coupling wall compliance with geometric and inertial nonlinearities. We use the Lorentz reciprocal theorem to calculate the rectified flow for a slender three-dimensional channel with a rectangular cross-section and a deformable top wall, at arbitrary Womersley number and cross-sectional aspect ratio. Taking the steady flow in the undeformed rigid channel as the auxiliary problem and using a perturbation expansion for weak compliance, we obtain an identity that relates the cycle-averaged flow rate and pressure drop, to first order in compliance, to integrals of the primary oscillatory flow alone. This integral relation gives the streaming flow rate under pressure control and the streaming pressure drop under flow-rate control. The streaming pressure drop (or flow rate) is decomposed into the sum of a contribution from the effective slip at the undeformed wall position, which is explicit, and a contribution from advective inertia, which reduces to quadratures of known functions in the shallow limit and otherwise requires the solution of one linear problem on the cross-section, obtained here by the finite element method. The elastoviscous number enters only through the complex wavenumber of the primary pressure. We show that confining sidewalls lower the streaming flow rate at small Womersley numbers and weaken its peaks, and that the peaks at larger Womersley numbers correspond to standing pressure waves, whose locations we estimate in closed form.

## A Memory-Efficiency Evaluation Framework for GPU-Based CFD Solvers: Theoretical Lower Bounds, Cost Modeling, and Guided Optimization

https://arxiv.org/abs/2612.49712 | new | physics.flu-dyn, cs.DC

Authors: Hanbing Zou, Haotian Chen, Haocheng Wen, Bing Wang

Abstract: In GPU-based 3D computational fluid dynamics (CFD) simulations, memory capacity often limits per-GPU cell count before computational speed becomes the bottleneck, forcing simulations onto more GPUs. However, existing evaluations lack a clear reference metric for how efficiently a solver translates available memory into usable grid capacity. Inspired by the Roofline model, we propose a framework that establishes an algorithm's minimum inherent memory requirement as the theoretical memory lower bound, defines memory efficiency accordingly, and combines it with speed to estimate the required GPU count and total GPU-hour cost. We applied this framework to JANC, a JAX-based 3D reacting flow solver. Module-level and full-step evaluations pinpointed low efficiency in the point-implicit chemical integration and MUSCL reconstruction modules, yielding a baseline full-step efficiency of 7.4% and revealing substantial memory overhead. Analysis traced this overhead mainly to implementation-level redundancy within these modules and numerous intermediate fields retained in global memory across module boundaries. Eliminating internal redundancy and fusing consecutive modules to avoid storing temporary variables raised full-step memory efficiency to 62.8%, enabling a single 16 GB Tesla V100 GPU to accommodate 94.8 million grid cells. Furthermore, Roofline analysis showed a transition from memory-bandwidth-bound to compute-bound execution, achieving more than a sixfold speedup. Cost evaluation for a 3D reacting flow simulation with 100 million grid cells over 10,000 time steps showed that these improvements reduced required GPUs by a factor of 8.5 and lowered total cost from 35.9 to 5.54 GPU-hours, demonstrating the framework's utility in guiding memory optimization for GPU-based CFD solvers.

## Discriminator-based inner-layer forcing model for wall turbulence

https://arxiv.org/abs/2612.49807 | new | physics.flu-dyn

Authors: Ming Liu, Zhuchen Liu, Chisachi Kato, Yosuke Hasegawa

Abstract: High-fidelity numerical simulations of wall-bounded turbulent flows are limited by the prohibitive computational cost of resolving fine-scale dynamics in the near-wall region. To overcome this limitation, we propose a novel discriminator-based inner-layer forcing model that accurately reproduces near-wall turbulence on coarse grids. A neural-network discriminator is first trained to distinguish instantaneous fluctuating velocity fields at a certain wall-parallel plane obtained from fine and coarse direct numerical simulations. The discriminator is used to construct a target fluctuation field, from which an artificial body forcing is determined and imposed in \textit{a posteriori} simulations on coarse grids. The model is applied to fully developed turbulent channel flows over $Re_b = 4600$--$40000$ ($Re_\tau = 150$--$1000$). Although the forcing is applied only to the fluctuating velocity component at the single wall-parallel plane near each wall, it substantially improves the mean and fluctuating velocities throughout the channel. The optimal forcing location is found to be $y^+ = 20$, where the mean relative error in the skin-friction coefficient is reduced from 29.53\% to 7.19\% when averaged over cases with different Reynolds numbers and discrimination-region sizes. The model remains effective at higher Reynolds numbers, and a discriminator trained at low $Re_\tau$ can also be transferred to high-$Re_\tau$ flows. Furthermore, accurate predictions are successfully achieved even when utilizing a local discrimination region of $l_x^+\times l_z^+ = 300\times150$, opening up the possibility of developing a localized forcing model suitable for large-scale LES of wall-bounded flows.

## Scale-to-scale alignment of vorticity and strain rate in turbulence of dilute polymer solutions at high Deborah number

https://arxiv.org/abs/2612.50081 | new | physics.flu-dyn, cond-mat.soft

Authors: Hayato Masuda, Yusuke Koide, Yutaro Motoori, Susumu Goto

Abstract: A widely accepted picture of the energy cascade in Newtonian turbulence involves vortices successively stretching smaller, next-generation vortices. To elucidate how a small amount of polymer modulates this process, we conduct direct numerical simulations of turbulence in polymer solutions with a relaxation time much longer than the largest-eddy turnover time. We visualize scale-decomposed vortices and examine the alignment between vorticity and strain rate across scales. Although the forcing-scale strain rate still stretches next-generation vortices, stretching between generations is significantly suppressed at smaller scales, where the flow becomes quasi-two-dimensional. This suggests that polymers modify the vortex-stretching picture of the energy cascade.

## Spatio-temporal energy spectra of drops in turbulence

https://arxiv.org/abs/2612.50353 | new | physics.flu-dyn

Authors: Ianto Cannon, Daniel Mor\'on, Marc Avila, Alberto Vela-Mart\'in

Abstract: We present spatio-temporal energy spectra of drops in homogeneous isotropic turbulence, computed from an ensemble of hundreds of direct numerical simulations of the Cahn--Hilliard--Navier--Stokes equations across Weber numbers $\mathrm{We}\in\{0.73,\,1.82,\,2.91,\,3.64\}$. Simulations are analysed during the stage of dynamic equilibrium between the drop and the surrounding turbulence, before breakup occurs. We compute spatio-temporal spectra of the turbulent kinetic energy, the interfacial force exerted on the fluid, and the interfacial area of the drops. The force spectrum confirms that drops act as a spectral shortcut: absorbing kinetic energy from large, slow eddies and returning it to small, fast eddies, with a crossover near the drop diameter and inertial timescale. The interfacial area spectrum reveals that deformation energy is concentrated at the drop-diameter length scale and at slow oscillation frequencies.

## A closed-form solution for the maximum spreading of an impacting drop

https://arxiv.org/abs/2612.50381 | new | physics.flu-dyn

Authors: Dmitry Zharikov, Maxim Piskunov, Dmitry Kolomenskiy

Abstract: A new concise expression for the maximum spreading factor of an impacting drop is derived from a reduced-order model that accounts for inertia, viscous friction and Taylor-Culick retraction. The formula recovers the expected asymptotic limits, and its two empirical coefficients are calibrated against Navier-Stokes simulations.

## Optical locking of a sheared dielectric spheroid: An exact saddle-node-on-invariant-circle threshold and its stochastic rounding

https://arxiv.org/abs/2612.50451 | new | physics.flu-dyn

Authors: Himanshu Mishra, Mohd. Meraj Khan, Anubhab Roy, Arnab Choudhury

Abstract: A small prolate spheroid in simple shear flow tumbles along a degenerate family of Jeffery orbits, whereas a linearly polarized light beam pulls its long axis toward the polarization direction. We study the competition of the two torques when the beam propagates along the vorticity axis. In the dipole limit any optical torque destroys the Jeffery degeneracy and drives the orientation onto the flow--gradient plane; we verify this attraction numerically for particles up to about half a wavelength long. On this plane the azimuth obeys the Adler equation, and tumbling ends at a saddle-node-on-invariant-circle bifurcation when the ratio of optical to hydrodynamic torque exceeds a critical value set by the particle shape alone. We prove that the sinusoidal torque behind this classical threshold is exact on the plane at every particle size, so that finite size enters only through the torque coefficient. Rotational Brownian motion, treated with Langevin simulations and the Fokker--Planck equation, rounds the transition. Near the threshold and at large rotational P\'eclet number, the tumbling frequency follows a universal scaling law without adjustable parameters, and the particle still tumbles at the threshold itself. For a high-index spheroid in water, we estimate that the transition can be reached with near-infrared powers of tens to hundreds of milliwatts.

## Thermal front sharpness as an indicator of ocean surface vorticity

https://arxiv.org/abs/2612.50543 | new | physics.flu-dyn

Authors: Saksham Gakhar

Abstract: Submesoscale fronts in the upper ocean drive vertical exchange and concentrate buoyant material such as oil and debris. The most dynamically active of these fronts stand out by their strong vorticity ($\zeta$) at horizontal scales of a few kilometers. Direct observation of frontal vorticity remains difficult, because no satellite directly measures surface currents at these scales and airborne Doppler radars cover only limited areas for brief periods. Thermal imagery, by contrast, is readily acquired from satellites, aircraft, and drones, yet it captures temperature rather than motion. Numerical models associate sharp fronts with strong vorticity, but few observations test this link across many fronts. Here we ask whether the sharpness of a front in a thermal image, defined as the magnitude of the horizontal sea surface temperature (SST) gradient, $|\nabla_h T|$, indicates the vorticity of the underlying flow. We analyze roughly 15,000 front points from 12 flights over the California Current in October 2022 and April 2023, pairing SST from an airborne infrared camera (MOSES) with surface currents from a Doppler radar (DopplerScatt) flown on the same aircraft during NASA's S-MODE campaigns. Vorticity increases with front sharpness on all 12 flights, by an average of $0.17f$ for every additional 0.1 $^\circ$C/km, where $f$ is the Coriolis parameter. Mean vorticity rises from near zero at the weakest fronts to $0.50f$ at fronts sharper than 0.3 $^\circ$C/km, where surface currents also converge. Point-to-point scatter is large, so front sharpness is not a map of vorticity, but it shows which fronts tend to have the strongest cyclonic vorticity. A ship, drone, or aircraft that can visit only a few fronts should therefore go to the sharpest first. The two usable 2021 flights disagreed, however, so salinity data may be needed to determine where this link holds.

## Stages and features of the transient rise of a single bubble in a viscoelastic liquid

https://arxiv.org/abs/2612.50752 | new | physics.flu-dyn, physics.comp-ph

Authors: Dieter Bothe (Technische Universit\"at Darmstadt), Matthias Niethammer (Technische Universit\"at Darmstadt), G\"unter Brenn (Graz University of Technology)

Abstract: When does the rise of a bubble in a viscoelastic liquid begin to depend sharply on its volume? We follow air bubbles of 40, 50, 60 and 70 $\mathrm{mm}^3$ from rest in an aqueous polyacrylamide solution by three-dimensional direct numerical simulation. All four reach their first velocity maximum within 13 ms, lose 84-91% of their upward velocity and accelerate again. A linear calculation for a spherical bubble predicts all four peak velocities to within 4 mm/s. The distinction between slow and fast rise emerges during recovery. At 150 ms after their respective velocity minima the bubbles have regained 5, 39, 80 and 94% of the preceding loss. At 60 $\mathrm{mm}^3$ the bubble has nearly the same elongation as it slows through 50 mm/s and as it regains this velocity. The slope of its outline near the lower tip is 2.7 times as large on the second passage. In a reduced model the resistance on the upper half weakens before the lower half assists the rise. The model admits slow and fast steady rise at the same volume when transport depends on shape and stretched liquid is replaced at a rate that increases with velocity. We use both assumptions to test a possible mechanism for the jump. Vertical cuts through the simulated stress field reveal a further change during fast rise. At two instants with nearly identical rise velocities and rear slopes, the distance from the upper pole to a curved layer of high polymer stress more than doubles. As the layer moves down one side, the circumferential stress decreases close to the surface but remains high farther out.

## A proof of spectral stability of plane Couette and pipe Poiseuille flows at all Reynolds numbers

https://arxiv.org/abs/2612.49478 | cross | math.AP, math.SP, physics.flu-dyn

Authors: Matthew J. Colbrook, Christiane Tretter

Abstract: We prove that plane Couette flow and pipe Poiseuille flow are spectrally stable for every Reynolds number $R>0$. For plane Couette flow between the plates $y=\pm1$, the spectral gap is exactly $\pi^2/(4R)$. For Poiseuille flow in the unit circular pipe, the gap is greater than $1/R$ and at most $\mu/R$, where $\mu$ is the first Dirichlet eigenvalue of the disc in the first azimuthal mode. The bounds hold on the unbounded domains and for arbitrary periods. In particular, both gaps are of the order of the viscosity. In each case Green's formula reduces the no-slip conditions to the vanishing of certain moments. In the channel we split the interval at the critical level. We prove that the determinant of the sum of the two Dirichlet-to-Neumann maps has positive real part. For the pipe, regularity at the axis leaves a single moment to estimate in the presence of pressure. The channel proof is analytic. The pipe proof combines analysis with rigorous bounds on matrix polynomials and on the residuals of approximate solutions. A common resolvent argument gives the spectral bounds for the full operators.

## Symmetry-Respecting Hamiltonian of Kelvin Waves: The Ultraviolet Origin of a Long-Standing Infrared Paradox

https://arxiv.org/abs/2612.49576 | cross | cond-mat.other, nlin.CD, physics.flu-dyn

Authors: Evgeny Kozik, Boris V. Svistunov

Abstract: The Kelvin-wave cascade has long been mired in controversy: Geometric symmetries dictate local energy transfer in wave-number space and a 17/5 spectrum, whereas an explicit derivation predicts nonlocal transfer and an 11/3 spectrum. The two spectra are so close that they are difficult to distinguish reliably in direct simulations and even in a recent experiment. We trace the paradox to the standard ultraviolet regularization, which gives rise to a spurious torque in the Kelvin-wave model. Symmetry-respecting regularization of the Hamiltonian restores locality and resolves the controversy. The flaw, not in a derivation but in a premise accepted by both sides, was exposed by artificial intelligence, illustrating its potential for critical reasoning.

## Physics-Informed Neural Network for Temperature Estimation of Liquid Cooled Multi-Chip Packages

https://arxiv.org/abs/2612.49637 | cross | eess.SY, cs.SY, physics.flu-dyn

Authors: Hefei Xu, Zheng Liu

Abstract: The cost of high-fidelity computational fluid dynamics (CFD) simulations motivates temperature estimation with few training geometries. This study develops a quick temperature estimation method using physical priors and few training geometries for a 2,700 W multi-chip package with liquid cooling. A convolutional neural network (CNN) uses geometry encoding and coordinate queries, while a compact U-Net predicts complete fields. Each architecture is evaluated through a physics-informed neural network (PINN) and a data-driven model. Paired comparisons use nested subsets of different training geometries, with loss weights fixed after a common validation screen using 9 training geometries. The primary metric is mean absolute percentage error over the full field relative to CFD temperatures. With 3 training geometries, CNN-PINN and U-Net-PINN achieved mean test errors of 17.5% and 26.5%, compared with 18.7% and 40.8% for their data-driven counterparts. U-Net-PINN trained on 3 geometries also achieved lower error than U-Net-Data trained on 9 geometries, which attained 29.5%. U-Net-PINN retained lower test error at all 4 evaluated sizes, with relative error reductions of 35.2% and 17.9% compared with U-Net-Data at 3 and 9 geometries, respectively. With 9 training geometries, CNN-Data achieved the lowest mean test error at 10.9%. The results show that using physical priors can improve accuracy in temperature estimation for chips, especially with limited training data.

## Nonequilibrium Maxwell-demon NEMD formalism for transport: Thermal conductivity from heat flow and from viscous heating

https://arxiv.org/abs/2612.49775 | cross | cond-mat.stat-mech, physics.comp-ph, physics.flu-dyn

Authors: Hesam Arabzadeh, Brad Lee Holian

Abstract: A Maxwell demon that divides a periodic fluid into two regions can drive either heat or momentum between them. In our previous work, the demon sheared a dense Lennard-Jones fluid and gave its shear viscosity. Here we obtain the thermal conductivity $\lambda$ of the same fluid in two independent ways. In the first, two Nos\'e--Hoover thermostats hold the regions at different temperatures, and $\lambda$ follows from the heat that the thermostats exchange with the fluid. In the second, no temperature difference is imposed: shear flow heats the fluid unevenly, and the resulting temperature profile gives $\lambda$ at no extra cost. Fourier's law predicts a parabola in each region for the first case and a quartic for the second, and both are observed. Under shear, the temperature is a linear function of the square of the flow velocity, and the slope gives the Prandtl number. The conductivity depends on the width $w$ of the regions much more strongly than the viscosity does: it is 22\% below its large-system limit in our smallest box, where the viscosity is only 2\% below. In the hydrodynamic limit, heat flow gives $\lambda=7.21\pm0.05$ and viscous heating gives $\lambda=7.0\pm0.1$ in units of the pair-potential minimum. With the viscosity from our previous work, the Prandtl number (ratio of shearing to heat-flow diffusivities) is $0.78$, close to the value $2/3$ of a dilute monatomic gas.

## Direct observation of nonlinear hydrodynamic electron flow in graphene

https://arxiv.org/abs/2612.50093 | cross | cond-mat.mes-hall, cond-mat.str-el, physics.flu-dyn

Authors: Chaoxin Ding, Jorge Estrada-\'Alvarez, Maya Klang, Debang Shi, Sofie K\"olling, Takashi Taniguchi, Kenji Watanabe, Christian L. Degen

Abstract: Hydrodynamics provides a universal framework for describing the collective behavior of interacting many-body systems, while its inherent nonlinearity presents long-standing challenges. In recent years, solid-state systems have emerged as a promising platform for exploring hydrodynamics. Specifically, interacting electrons can exhibit Poiseuille flow and current vortices that are characteristics of viscous fluids in the linear regime. Here, we report direct observation of nonlinear electron hydrodynamics at room temperature. Using a scanning single-spin magnetometer, we image the non-reciprocal electron flow through a graphene constriction, serving as an experimental hallmark for the nonlinear convection term in the Navier-Stokes equation. We demonstrate that the direction of non-reciprocal current flow is determined by the sign of charge carriers and opposite for electrons and holes. Finally, by imaging magnetotransport, we observe a non-reciprocal transverse deflection of the charged fluid that escapes classical hydrodynamics and requires introducing a hitherto unrecognized Hall convection term into the Navier-Stokes equation. Our results highlight the potential of local imaging techniques for revealing emergent electronic transport phenomena and open new possibilities to explore unconventional nonlinear hydrodynamics in condensed matter.

## Dry or Wet? A Model Study of the Effect of a Water Film on a Skipping Stone

https://arxiv.org/abs/2612.51074 | cross | math.DS, physics.flu-dyn

Authors: Dawid Hanrahan, Marcin Waryszak

Abstract: We ask whether a stone that is wet when it leaves the hand skips on water better or worse than an identical dry one. No published study that we found addresses the question directly, so we combine a literature review, order-of-magnitude estimates and Monte Carlo simulations of a simplified model of the collision of a spinning disc with water. In the idealised description, spin thins a continuous film during the flight to at most about 18 micrometres, which is 0.2% of the mass of the stone; the collision is inertial; and a dry stone is wetted within its first few collisions. With a fixed attitude, a wet stone gains $0.010 \pm 0.001$ skips out of 11 at equal launch speed and loses 0.009 at equal momentum. When the spin axis is allowed to precess, wetting often changes the number of skips in individual throws, but increases and decreases largely cancel. In the original runs, in all six configurations tested for equivalence, the 90% confidence interval for the mean difference between wet and dry stones lay within a margin of $\pm 0.1$ skips. An independent implementation confirmed this in eleven comparisons of twelve, and a confirmatory run planned in advance confirmed it for the twelfth as well, where it found a small difference from zero ($-0.026 \pm 0.010$). The sign of the difference depends on the variant of the model and on the convention of comparison. The model underestimates the number of skips and has not been validated quantitatively, so for a real stone the equivalence of the two surface states remains a hypothesis. Moisture is more likely to matter through the friction between the fingers and the stone.

# Cross-lists stored in other files of this day

- 2612.50268 in astro-ph.GA.md: A Maxwell-Like Hydrodynamic Description of Rotation-Velocity Patterns in Spiral Galaxies
- 2612.50387 in physics.plasm-ph.md: Transitions from high to low transport and spontaneous imbalance in interchange-driven Alfv\'enic turbulence
- 2612.50555 in physics.comp-ph.md: Efficient DSMC simulation of weakly ionized hypersonic air flow
- 2612.50737 in physics.comp-ph.md: GPU-native $h$-adaptive flux reconstruction via distributed linear tree coupled with an overset method for wall bounded turbulent flows
