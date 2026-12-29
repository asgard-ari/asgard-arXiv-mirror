# physics.plasm-ph, announced 2026-12-29

16 papers in full, 1 cross-lists stored in other files.

## Plasma wakefield acceleration driven by harmonically prebunched high-energy proton beams

https://arxiv.org/abs/2612.42111 | new | physics.plasm-ph

Authors: Zhiyan Yang, Yuekai Chen, Qianyi Ma, Letian Liu, Zewei Xu, Kejin Han, Jie Liu, Jiancheng Yang, Guoxing Xia, Kedong Wang, et al. (13 authors)

Abstract: Self-modulated plasma wakefield acceleration driven by long proton beams offers a path to single-stage TeV-class energy gains for future compact lepton colliders. However, even with seeding, self-modulation causes severe proton loss and reduces the wake phase velocity during growth, while competing with the hosing instability. Here, we propose prebunching the entire proton beam at multiples of the plasma wavelength using an RF cavity followed by a magnetic chicane. For AWAKE parameters, this approach achieves nearly 100% current modulation within a $\sim100$ m chicane. Theory and particle-in-cell simulations indicate that the resulting pulse train induces a strong initial wakefield that significantly increases the retention of effective drive protons as the beam evolves self-consistently. Consequently, the saturated accelerating field is doubled compared to seeding methods. Furthermore, the proposed scheme mitigates phase slippage by bypassing the instability stage. Three-dimensional simulations confirm drastically enhanced tolerance to initial hosing seeds.

## Closed-form transport cross sections from partial Rutherford scattering and their molecular-dynamics test in the one-component plasma

https://arxiv.org/abs/2612.42294 | new | physics.plasm-ph

Authors: Jawon Jo, Min Uk Lee, Jeong-Young Ji

Abstract: The usual cutoffs at small and large impact parameters fix the Coulomb logarithm of plasma transport theory only up to an additive constant. We derive transport cross sections from partial Rutherford scattering: two particles follow the unscreened Coulomb orbit only while their separation is smaller than a distance $r_c$, and the rest of the trajectory is treated as a screened, small-angle deflection. The inner parts of the momentum- and stress-transfer cross sections follow in closed form, and the far field outside $r_c$ adds a term that depends only on the ratio of $r_c$ to the Debye length. At weak coupling the resulting Coulomb logarithm does not depend on $r_c$ and reduces to the known result for the Debye potential, including the constant. We test the model with molecular-dynamics (MD) simulations of the one-component plasma. With $r_c$ equal to the Wigner--Seitz radius and no fitted parameter, the model overestimates the self-diffusion coefficient $D$ by 5--9\% for coupling parameters $0.01\le\Gamma\le3.2$. In MD, $D$ and the kinetic shear viscosity $\eta_{kk}$ require effective Coulomb logarithms that differ by 10--24\%, which no single logarithm provides. The model obtains both from one scattering angle. At the four values of $\Gamma$ between 0.05 and 0.8 at which both were measured, its ratio $\eta_{kk}/(\rho D)$, where $\rho$ is the mass density, agrees with MD to within 1.5\% and lies well below the Landau value. The remaining error is thus common to $D$ and $\eta_{kk}$, as expected if the logarithm is too small overall. At weak coupling dynamic screening explains this error: when the Lenard--Balescu correction is added to the outer part, $D$ agrees with MD to within 1\% at three values of $\Gamma$ between 0.02 and 0.05. The closed forms can be used directly in Monte Carlo collision and hydrodynamic models of moderately coupled plasmas.

## Inferring Coupling and Screening Parameters of Two-Dimensional Yukawa Liquids from Single Snapshots using Convolutional Neural Networks and Radial Distribution Functions

https://arxiv.org/abs/2612.42573 | new | physics.plasm-ph, cs.LG, physics.comp-ph

Authors: Kushman Goyal, Vishnu S. Chinta, Siddhartha S. Kausik, Rakesh Moulick

Abstract: We infer the coupling parameter $\Gamma$ and screening parameter $\kappa$ of a two-dimensional (2D) Yukawa liquid from single static snapshots with convolutional neural networks (CNNs), and compare them with methods based on the pair correlation function $g(r)$. Training data come from our own molecular dynamics code, with 256 particles in a periodic square box integrated with velocity Verlet under a Langevin thermostat. The dataset covers 20 values of $\Gamma \in [2, 1200]$ and 10 values of $\kappa \in [1, 3]$, with 10 independent runs each. After an equilibration test, 1380 liquid snapshots of 138 state points remain, divided by a five-fold split over state points. Each snapshot is rasterized into an image whose blur is tuned for the network. The CNN has three convolutional blocks with circular padding and global average pooling, with hyperparameters chosen by Optuna. It is compared with five $g(r)$ estimators on accuracy, separation of $\Gamma$ from $\kappa$, information on $\kappa$ beyond the effective coupling $\Gamma^*$, and speed. The effective coupling is fully contained in $g(r)$ ($R^2 = 0.966$), where the CNN does slightly worse because it reaches $\Gamma^*$ only through $\Gamma$ and $\kappa$. For $\kappa$ the CNN is significantly better ($R^2 = 0.49$ against 0.37), removes 44% of the error left by an exact $\Gamma^*$ against 30% for $g(r)$, and is the only method that partly separates $\Gamma$ from $\kappa$. All methods need only milliseconds per snapshot on a laptop CPU. A single snapshot thus holds screening information beyond pair correlations.

## Drift-Wave Turbulence in Strongly Coupled Dusty Plasma

https://arxiv.org/abs/2612.42726 | new | physics.plasm-ph

Authors: Sandesh Darjee, Rupak Mukherjee, Akanksha Gupta

Abstract: Viscoelasticity gives a fluid a finite memory of its deformation and can modify coherent structures and turbulent fluctuations. Such memory is relevant to strongly coupled dusty plasmas, where the Generalized Hydrodynamic (GHD) model describes it through a Maxwell relaxation time $\tau_m$. Screened vortices, which arise when the potential vorticity $\xi=\omega-\lambda^{2}\phi$ replaces the vorticity, have so far been studied only in memoryless fluids. Here we study screening and memory together in a strongly coupled dusty plasma. We solve the two-dimensional GHD equations with the screening term by a pseudo-spectral method, validated against the Burgers and Navier--Stokes equations, and we vary $\tau_m$ and $\lambda$. Without screening, increasing $\tau_m$ turns smooth vortices into vortices with spiral arms and then into a flow dominated by radiating transverse shear waves, with phase speed. A linear stability analysis of a sheared equilibrium traces these waves to a memory-induced elastic instability that is distinct from inertial instabilities and does not need a large Reynolds number. When screening is added, the memory-driven pattern of $\xi$ survives, while the energy falls by orders of magnitude, as a simple estimate predicts, and the energy spectrum steepens. For $\tau_m \gtrsim5$ the structure functions oscillate even when screening is negligible, so oscillations alone cannot be taken as a sign of vortex order once memory is present. These results show how memory and screening shape turbulence in strongly coupled dusty plasmas, and they may also apply to other complex fluids with a finite stress-memory time.

## Influence of wall geometry on vertical displacement events

https://arxiv.org/abs/2612.43009 | new | physics.plasm-ph

Authors: Jianliang Zheng, Ping Zhu, Haolong Li

Abstract: Vertical displacement events (VDEs) can generate significant halo currents and electromagnetic loads on tokamak structures. We investigate the influence of resistive-wall geometry on free-drift VDEs using nonlinear resistive-MHD simulations with NIMROD. Axisymmetric and three-dimensional simulations are performed for rounded-rectangular, semicircular, and D-shaped walls with approximately equal enclosed areas. The initial evolution of the plasma thermal energy and magnetic-axis position is similar for the three geometries. Differences become more apparent during the nonlinear phase, when non-axisymmetric perturbations accelerate thermal-energy loss, vertical displacement, and plasma-current decay. In the three-dimensional simulations, the plasma current decays to nearly zero at approximately 17, 19, and 24 ms for the semicircular, rounded-rectangular, and D-shaped walls, respectively. The semicircular wall experiences the largest halo-current and resultant-force peaks, reaching 253 kA and 3.825 kN. The corresponding peak forces for the rounded-rectangular and D-shaped walls are 0.879 and 1.709 kN. The rounded-rectangular wall has the smallest peak resultant force but the largest sampled vertical force-density perturbation. The corresponding sampled maximum for the D-shaped wall is approximately 31% lower, although non-axisymmetric activity persists for a longer period.

## Effect of the Virtual Electron-Ion Pairs on the Efficiency of Recombination in the Evolving Non-Ideal Plasmas

https://arxiv.org/abs/2612.43042 | new | physics.plasm-ph

Authors: Yurii V. Dumin

Abstract: The rate of recombination affects dramatically the evolution of non-ideal plasmas, particularly, the ultracold ones. Unfortunately, an accurate numerical simulation of this process remains a challenging task. Along with a huge difference in the characteristic spatial and temporal scales of motion of the free and bound electrons, it is unclear what is the exact criterion of a recombination event if motion of the charged particles is treated in the framework of classical mechanics. Namely, how many electron-ion pairs identified by a certain number of revolutions - according to the Lankin-Norman criterion - will ultimately recombine into the neutral atoms? To answer this question, we performed a series of simulations of such plasmas by the method of "scalable frames" and analyzed in detail the resulting trajectories. It was found that about 1/3 of the pairs can be destroyed again due to the multi-body interactions, while the remaining 2/3 of them will definitely recombine to the ground-state atoms due to the quantum transitions. Therefore, this 1.5 times discrepancy should be interpreted as the uncertainty inherent to any classical treatment of the recombination; and it can be resolved only by a self-consistent quantum analysis.

## Velocity Condensation in Rotating Hydrodynamic and Magnetohydrodynamic Turbulence: Magnetic Self-Arrest and Competitive Suppression

https://arxiv.org/abs/2612.43983 | new | physics.plasm-ph, astro-ph.SR, physics.flu-dyn

Authors: A. Lazarian

Abstract: Rapid rotation and an imposed magnetic field favor quasi-two-dimensional motions and can support inverse kinetic-energy transfer. We compare velocity condensation in rotating hydrodynamics and in nonrotating sub-Alfv\'enic turbulence with the case of an aligned field and rotation. Two distinct rotational crossovers are set by $2\Omega L\sim V_A$ and $2\Omega l_{\mathrm{inj}}\sim V_A$, where $\Omega$ is the rotation rate, $L$ and $l_{\mathrm{inj}}$ are the box and injection scales, and $V_A$ is the Alfv\'en speed. In weak rotation the nonrotating magnetic arrest scale is recovered if the magnetic coherence is nearly unchanged. The intermediate regime is of particular interest because rotation modifies box-scale dynamics while injection-scale waves remain approximately Alfv\'enic. In rapid rotation the fast wave branch becomes predominantly kinetic and the slow branch predominantly magnetic. If slow injection-scale waves set the coherence time of the differential field geometry, the geometrical arrest criterion gives $V_A^2/(2\Omega l_{\mathrm{inj}})$ as a conditional velocity scale for both self-arrest and suppression of slow-associated feeding by a competing circulation. A surviving hydrodynamic-like inverse supply may build a super-Alfv\'enic condensate despite sub-Alfv\'enic injection. We distinguish these possibilities from established results and propose numerical and liquid-metal tests without developing a new theory of magnetic-field wandering in rapid rotation.

## Interpretation and practical resolution of numerical problem in MHD linear response analyses of tokamak plasmas using RESTOK code

https://arxiv.org/abs/2612.44345 | new | physics.plasm-ph

Authors: M. Furukawa, N. Aiba

Abstract: A numerical code RESTOK (RESponse and STability of TOKamak plasmas) has been developed for computing ideal and resistive magnetohydrodynamics (MHD) linear stability and linear response of tokamak plasmas. The formulation and numerical methods adopted in RESTOK are described. It is pointed out that a static magnetic perturbation causes singularity of the matrix to be inverted in the plasma response calculation, although such static magnetic perturbations have been often applied in experiments. Moreover, it is shown that the response fields oscillates rapidly in minor radius if the applied magnetic perturbation is taken to be slightly damping for avoiding the singularity. A toy model for the plasma response problem is introduced, and analyzed using Laplace transform to interpret the problem; The matrix to be inverted becomes singular not only for the static magnetic perturbation but also for any frequency coinciding a frequency in the Alfv\'en spectra. The practical resolution for this numerical problem is found to give the magnetic perturbation at the unstable side of the complex frequency plane where no resonance occurs for stable plasmas. Some examples of the response analyses based on the resolution are presented, which show good agreement with the existing well-verified code and the theory.

## Detailed Design of a Runaway Electron Flux Probe for Measuring Runaway-Electron Parameters in Tokamaks

https://arxiv.org/abs/2612.44387 | new | physics.plasm-ph

Authors: Soumitra Banerjee, Santosh P. Pandya, Bhargav Soni, Harshita Raj, H. L. Swami, Subhadip Das, Saurav Kumar, Rakesh L. Tanna, Joydeep Ghosh

Abstract: Direct detection of Runaway Electrons in tokamaks remains challenging due to their extremely high energies and the associated intense heat loads. These energetic electrons can significantly degrade plasma performance, cause severe damage to plasma-facing components, and pose risks to structural integrity, particularly during plasma disruptions. However, they also serve as valuable diagnostic tools for investigating magnetic fluctuations and instability dynamics. To explore this dual nature, a novel RE flux probe has been designed for the ADITYA-U tokamak. Dedicated RE-dominated plasma scenarios, characterized by high loop voltage and low plasma density, provide favourable conditions for studying RE dynamics. The probe is designed to interact directly with energetic electrons incident on its plasma-facing surface and estimate their flux. The multi-stage detector configuration provides partial energy discrimination through the differential responses of the scintillation stages, while the third detector provides a HXR reference for background subtraction. The probe design and performance are assessed using analytical calculations and Particle and Heavy Ion Transport code System (PHITS) Monte Carlo simulations. Experimental calibration and validation using monoenergetic electron beams are proposed as future work. The proposed diagnostic is intended to provide a compact platform for investigating RE characteristics in ADITYA-U and may be adapted for other energetic-electron environments, including accelerator-based electron beams and laboratory plasmas.

## Leveraging time-independent density functional theory for spectroscopic calculations. Application to highly compressed hot titanium plasmas at Mott transitions

https://arxiv.org/abs/2612.45133 | new | physics.plasm-ph, cond-mat.stat-mech

Authors: M. W. C. Dharma-wardana

Abstract: Density functional theory (DFT) solves the many-particle problem efficiently to provide accurate total energies and densities while sacrificing excitation spectra. We seek to leverage DFT calculations for plasma spectroscopy without invoking time-dependent formulations which are difficult to implement for highly-compressed hot ultrafast matter. A self-interaction-corrected transition-state formulation inclusive of electron-hole relaxation is implemented for leveraging \textit{thermodynamic} average-atom models such as the neutral-pseudo-atom (NPA) model for \textit{spectroscopy}. Both numerical Kohn--Sham orbitals and an NPA-fitted hydrogenic semi-analytic benchmark are studied, achieving $0.01\%$--$0.03\%$ agreement across H-like, He-like, and Li-like 10 to 13$\times$ compressed Ti plasmas for electron temperatures $T_e$ in the keV range (10 to 30 million Kelvin) and ion temperatures $T_i \sim 20$~eV. Line broadening is evaluated via multi-ion quantum partial-wave $T$-matrix scattering via the NPA-generated ion-ion structure factor, revealing a $20$\% to $33$\% line-width narrowing from attenuated small-angle forward scattering. The interactions of emitter and perturber core levels are treated via multi-center Slater--Koster $\sigma$--$\pi$ tight-binding inside the first coordination shell. Spectroscopic signatures of the incipient \textit{Mott transition}---bonding-antibonding sub-band splitting, broadening by diagonal (Anderson) and off-diagonal (Lifshitz) disorder and enhanced phase-shift broadening---are illustrated for titanium plasmas in the ultra-fast dense-matter regime ($T_e \gg T_i$).

## Emergence of a tilted beam state from the interplay between ion motion and the hosing instability in plasma-based accelerators

https://arxiv.org/abs/2612.41956 | cross | physics.acc-ph, physics.plasm-ph

Authors: Yuhui Xia, Songtang Han, Xinyang Liu, Jianghao Hu, Ziyao Tang, Zhiyan Yang, Letian Liu, Zhuo Pan, Di Wu, Xueqing Yan, et al. (11 authors)

Abstract: The hosing instability (HI) poses a critical challenge to preserving the beam quality of witness electrons in plasma-based accelerators. While background ion motion can mitigate the HI, its self-consistent coupling to the transverse beam dynamics remains intricate. In this paper, we investigate the coupled evolution of a witness beam subject to both ion motion and the HI using theoretical modeling and three-dimensional particle-in-cell simulations. The nonlinear focusing force induced by ion motion drives intra-slice phase mixing, leading to the realignment of the beam tail toward the head at the expense of transverse emittance growth. More importantly, we demonstrate that the dynamic competition between this ion-motion-induced realignment and HI-driven centroid amplification ultimately drives the beam into a saturated, tilted state. This saturated tilt amplitude is largely decoupled from the initial beam tilt and scales approximately linearly with the initial head-slice offset, and is substantially reduced in the relativistic ion-motion regime due to enhanced nonlinear focusing forces. Finally, we show that this internally generated tilt is significantly amplified during subsequent beam extraction and transport as the betatron function expands, posing a potential challenge for downstream applications in high-energy colliders and light sources.

## FIRE: Physics-Informed Inference of Fokker-Planck Transport Coefficients for Outer Radiation Belt Electrons from Van Allen Probes Observations

https://arxiv.org/abs/2612.42092 | cross | physics.space-ph, physics.plasm-ph

Authors: Luis Eduardo Antunes Vieira, Jos\'e Paulo Marchezi, Ligia Alves da Silva, Paulo Ricardo Jauer, Livia Ribeiro Alves, Marcos Vinicius Dias Silveira, Vitor M. Souza, Fernando L. Guarnieri, Paulo J. A. Sim\~oes, David B. Jess, et al. (22 authors)

Abstract: Relativistic electrons in the outer radiation belt are shaped by radial transport, local acceleration, and loss, observed only through their net effect on the flux. We present FIRE (Fokker-Planck Inference of Radiation-belt Electrons), a physics-informed neural network, conditioned on the solar wind and geomagnetic state, that reconstructs the electron flux from 0.24 to 4.2 MeV over 2014 to 2016 as a function of L-shell, local time, pitch angle, energy, and time from the Van Allen Probes, and returns the fields of the Fokker-Planck equation: three diffusion coefficients, a source rate, and a lifetime. It reproduces the assimilated relativistic fluxes with prediction efficiencies of 0.94 to 0.97 and a withheld channel with 0.89, and follows GOES fluxes at geosynchronous orbit, outside its domain, with dayside correlations of 0.73 to 0.89. In the September 2014 storm, a dropout and a recovery in a high-speed stream, the radial diffusion coefficient and the lifetime remain at their priors, the source is not used, and energy diffusion feeds the recovery at ten times the rate of radial transport, a partition set by the fields left free, not a measurement of local acceleration. The reconstructed phase space density develops an internal maximum at $L^{*} \approx 5.2$ during the recovery, as observed. The inferred radial diffusion coefficient matches in level that derived from ground magnetometer power, and follows that of a global magnetohydrodynamic simulation across two shocks but not during the stream. The flux alone does not determine the transport coefficients; that requires wave and precipitation measurements.

## A new route to verifying Strong-Field QED

https://arxiv.org/abs/2612.43972 | cross | physics.acc-ph, hep-ph, physics.plasm-ph, quant-ph

Authors: Mostafa Behtouei

Abstract: Strong-field quantum electrodynamics (QED) predicts that the quantum vacuum behaves as a nonlinear optical medium under extremely intense electromagnetic fields. These predictions remain only partially verified. Nonlinear Compton scattering has been observed in electron-laser collisions, but vacuum birefringence has not yet been measured with real photons, and nonperturbative pair creation remains untested. The signals are exceedingly weak, and in present experiments the shot-to-shot uncertainty of the field experienced by the probe often exceeds the quantum effect being tested. Verification therefore requires not only higher intensity but also an interaction environment in which measurements can be compared with the QED prediction and distinguished from the classical one with quantified significance. We propose such a route based on structured relativistic plasmas that optimise the effective interaction length, phase coherence and field stability. Starting from a unified Maxwell-plasma-Heisenberg-Euler action, we derive the interaction geometry that allows a QED phase to accumulate coherently, the gain from plasma guiding, the phase-matching and Floquet mode-coupling conditions in periodically structured channels, a bound on the classical plasma background, and a verification figure of merit that includes the shot-to-shot spread of the quantum nonlinearity parameter. We outline a staged roadmap from plasma-wakefield facilities such as SPARC_LAB at INFN-LNF, EuPRAXIA@SPARC_LAB, AWAKE and FACET-II, through high-power laser laboratories such as CLPU, to multi-petawatt facilities such as ELI, Apollon and SEL, connected to dedicated experiments such as E-320, LUXE and HIBEF, and ultimately to future exawatt systems capable of probing the nonlinear quantum vacuum directly.

## A discrete perfectly matched layer for the Yee scheme in systems with arbitrary charge

https://arxiv.org/abs/2612.44979 | cross | physics.acc-ph, physics.comp-ph, physics.plasm-ph

Authors: Haowei Hu, Jiayi Sun, Yizhi Zhang, Wenxuan Wu, Zhilong Pan, Xiujie Deng, Chuanxiang Tang

Abstract: Simulating electromagnetic fields in unbounded vacuum on a finite computational grid is a fundamental problem in computational electromagnetics. The widely used complex-frequency-shifted convolutional perfectly matched layer (CFS-CPML) suppresses boundary reflections but can distort the long-range self-fields of charges within the computational domain. We propose a general approach to constructing absorbing layers that match the boundary response of the discrete Maxwell equations on an unbounded grid. For the three-dimensional Yee scheme, we combine discrete admittance matching with bilinear time discretization and a curl-free correction to the initial electric field at the outer wall. The resulting layer accommodates arbitrary charge and current distributions in the physical domain and achieves perfect matching at the vacuum interface for any superposition of vacuum modes. Compared with CFS-CPML, the method substantially reduces boundary errors with only modest increases in computational work and memory use.

## Scattered wave functions for nonperturbative pair production in multidimensional backgrounds, on the light front, beyond plane waves

https://arxiv.org/abs/2612.45277 | cross | hep-ph, physics.plasm-ph

Authors: Greger Torgrimsson

Abstract: We show how to calculate the probability of nonperturbative pair production in electromagnetic background fields that depend on more than one spacetime coordinate, $F_{\mu\nu}(t,x,y,z)$, by solving the Dirac equation in lightfront coordinates, $x^\pm=t\pm z$. We begin with spontaneous (Schwinger) pair production, but the main motivation is to treat high-energy particles passing through the background field, leading e.g. to stimulated (nonlinear Breit-Wheeler) pair production. To zeroth order in a high-energy expansion, one can use Volkov solutions to the Dirac equation in a background plane wave, $F_{\mu\nu}(t+z)$. Our approach allows one to go beyond this plane-wave approximation.

## Radiation reaction in locally-constant, locally-monochromatic, locally-local and locally-general fields

https://arxiv.org/abs/2612.45324 | cross | hep-ph, physics.plasm-ph

Authors: Greger Torgrimsson

Abstract: We study quantum radiation reaction experienced by high-energy electrons passing through a pulsed plane wave background field $F_{\mu\nu}(t+z)$. Most existing methods are based on a locally-constant-field (LCF) approximation, where the plane wave is approximated as a constant-crossed field during each photon emission. A few methods are based on different types of locally-monochromatic-field (LMF) approximations, where the plane wave is approximated as monochromatic during each photon emission. We show how to combine these ideas into a locally-local approximation, and how to go beyond these approximations and consider general plane waves, with the only assumption being that the pulse length and intensity should be large enough that the dominant contribution to higher orders in $\alpha$ is still given by incoherent products of $\mathcal{O}(\alpha)$ building blocks.

# Cross-lists stored in other files of this day

- 2612.42803 in astro-ph.SR.md: From the Magnetosheath to L1: Identifying Magnetosonic Solitary Structures in the Solar Wind
