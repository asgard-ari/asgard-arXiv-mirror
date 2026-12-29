# astro-ph.IM, announced 2026-12-29

18 papers in full, 11 cross-lists stored in other files.

## KLTP for Profiling Atmospheric Optical Turbulence at Dome A, Antarctica: Methodology, Instrumentation, and First Measurements

https://arxiv.org/abs/2612.41963 | new | astro-ph.IM

Authors: Ji Ouyang, Yi Hu, Zhaohui Shang, Qijun Yao, Paul Hickson, Michael C. B. Ashley, Bin Ma, Xiaohui Guo, Xu Yang, Zhongnan Dong

Abstract: Long-term monitoring of atmospheric optical turbulence is critical for astronomical site testing and for designing and operating astronomical facilities and adaptive optics (AO) systems. Dome A, located on the Antarctic Plateau, is an exceptional astronomical site due, in part, to offering excellent seeing. Nevertheless, measurements of the optical turbulence profile at this site have been limited. To address this gap, we developed and installed a lunar turbulence profiler (LTP), Kunlun Turbulence Profiler (KLTP), at Dome A in 2025 January. This paper details the KLTP's theoretical foundations, instrumentation, and turbulence reconstruction methods. The KLTP is tailored for reliable operation on the Antarctic Plateau. We refined the existing maximum entropy (MaxEnt) method and developed a basis function expansion (BFE) method to reconstruct atmospheric turbulence profiles with high accuracy and computational efficiency. Simulation results show that both algorithms are effective and robust across a range of turbulence conditions, particularly within the 10-1000 m altitude range. The average relative error (RE) in the retrieved seeing is under 10%. Analyses of the available observational data at Dome A indicate a strong yet shallow boundary layer, consistent with prior expectations and studies, enabling observations that benefit from weak free-atmosphere turbulence and achieve excellent image quality. Future measurements will facilitate statistical characterization of turbulence and its meteorological dependence, supporting telescope development on the Antarctic Plateau.

## Towards scalable CLEAN imaging: Benchmarking major- and minor-loop strategies

https://arxiv.org/abs/2612.42459 | new | astro-ph.IM

Authors: Hendrik Mueller, Keenan Fiedler, Dillon Dong, Sanjay Bhatnagar, Mingyu Hsieh

Abstract: The growing data volumes of next-generation radio interferometers make scalable image reconstruction essential. Recent advances in CLEAN include more flexible minor-loop representations and accelerated major-loop updates, but their interaction remains insufficiently explored. We benchmark combinations of Hogbom, a new neural-network-assisted method, Multiscale, Autocorr, and Asp-CLEAN with Cotton-Schwab and conjugate-gradient (CG) major-loop strategies. These methods build on mature software and established processing pipelines, offering a practical route to near-term improvements. More sophisticated minor loops generally improve convergence and reconstruction quality, but their computational cost can offset these gains. CG major-loop acceleration typically yields larger improvements with little additional cost. The benefits saturate as combinations approach comparable reconstruction quality, limiting the value of pairing CG with increasingly elaborate minor loops. Moderately deep Multiscale CLEAN coupled with CG offers a promising balance between reconstruction quality and runtime for the VLA. Neural-network transformations of Hogbom models into multiscalar representations provide an inexpensive alternative, although their performance varies between datasets.

## Water Cherenkov Radiation Detectors: Principles, Instrumentation, Simulation, and Applications

https://arxiv.org/abs/2612.42753 | new | astro-ph.IM, astro-ph.HE, physics.ins-det

Authors: Luiz Augusto Stuani Pereira

Abstract: Water Cherenkov detectors (WCDs) convert the faint, prompt, and directional light emitted by relativistic charged particles in water into electronic signals and are a cornerstone of particle and astroparticle physics. The same principle spans more than four orders of magnitude in instrumented volume, from the $\sim$12 m$^3$ stations of the Pierre Auger Observatory to the Super- and Hyper-Kamiokande underground detectors, and from high-altitude gamma-ray surveys to compact reactor monitors. Yet the literature on their radiation physics, instrumentation, and simulation is fragmented across experiment-specific reports and proceedings. This review presents a unified, radiation-physics-centered account of water Cherenkov detection. We derive the emission, threshold, and photon-yield relations and discuss how the optical properties of water shape the signal. We survey detector geometries, construction materials, and water purification, and compare photosensor technologies, wavelength shifting, and chemical doping. We describe signal formation, particle identification, muon tagging, ring-imaging reconstruction, and calibration, with the relations governing resolution. We then review the Monte Carlo chain connecting air-shower generators, Geant4 optical-photon transport, and detector-response parameterizations, including machine-learning surrogates. Applications in cosmic-ray physics, gamma-ray astronomy, neutrino physics, and applied uses are summarized with emphasis on detector configuration. We close with open challenges in cost scaling, photosensors, simulation fidelity, machine-learning reconstruction, and multi-messenger operation.

## Data Reduction for the TDS Spectrograph at CMO SAI MSU

https://arxiv.org/abs/2612.43912 | new | astro-ph.IM

Authors: A. V. Dodin, S. A. Potanin, V. A. Pimkina, K. A. Lyzenko, V. Yu. Lander, N. I. Shatsky

Abstract: We summarize seven years of experience in observations and data reduction with the Transient Double-beam Spectrograph (TDS) on the 2.5-m telescope of the Caucasian Mountain Observatory (CMO) of SAI MSU. We describe the capabilities, limitations and specific features of TDS observations of point-like sources. We present an original implementation of optimal extraction and a method of telluric correction based on synthetic spectra of standard stars. As of 2026, we have selected 174 standard stars of spectral type A0V, for 156 stars model spectra reproduce the observed spectral lines to an accuracy of $\lesssim1\%;$ of these, 77 can be used for spectrophotometric calibration to an accuracy of $\sim2\%$, alongside stars from other spectrophotometric lists. We examine the accuracy of the flux calibration for different slit widths and discuss best practices for measuring radial velocities and equivalent widths from low-resolution spectra.

## Learning the Radio Sky: Representation Learning from Visibilities to Data Archives

https://arxiv.org/abs/2612.43970 | new | astro-ph.IM

Authors: O. Bait, B. Mason, E. Lastufka, S. Voloshynovskiy, D. Schaerer, E. Murphy

Abstract: Radio astronomy is undergoing a transition in which efficient extraction of scientific information from ever-larger data volumes, rather than data acquisition, is becoming the limiting factor. The Square Kilometre Array, the next-generation Very Large Array, and the ALMA Wideband Sensitivity Upgrade will produce data at rates that make human inspection, and even human labelling, impractical. In this invited review we argue that self-supervised representation learning provides a general framework for applying artificial intelligence (AI) across the entire radio data lifecycle: from visibilities, through image reconstruction and large-scale survey analysis, to exploration and anomaly detection at the scale of an observatory archive. We illustrate this with existing work on self-supervised learning methods and foundation models, particularly in the radio domain. We then describe how these ideas could be extended to the observatory level through activities at the NSF-Simons AI Institute for Cosmic Origins (CosmicAI). We close with lessons learned, open challenges, and the need for shared radio datasets, benchmarks, and foundation models.

## Combining Heterogeneous Photometric Redshift Estimators: A Test of Post-hoc Ensemble Strategies on Rubin Observatory Data Preview 1

https://arxiv.org/abs/2612.44089 | new | astro-ph.IM, astro-ph.CO

Authors: Ruixing Liang, Aadya Agrawal, Gautham Narayan, Alex I. Malz, John Franklin Crenshaw, Joshua S. Speagle, Biprateep Dey

Abstract: For applications of photometric redshift (photo-$z$) estimates involving sample selection, it is desirable to reconcile or otherwise choose from multiple estimates that may disagree with one another. However, template-fitting, empirical, and image-based photo-$z$ estimators tend to underperform in different regions of color-magnitude-redshift space, suggesting a route toward combining outputs for this purpose. We combine five unmodified estimators on Rubin Observatory Data Preview 1 (DP1) sources in the Extended Chandra Deep Field-South (ECDF-S). The combined estimates are meant for per-object decisions, such as selecting targets for spectroscopic follow-up, not for population-level inference. We test reliability weighting, which averages the estimates with weights that decrease with a second-stage prediction of each estimator's per-object error, and direct regression of the redshift, including with the tabular foundation model TabPFN. On 1042 held-out galaxies with reference redshifts $z\le0.8$, reliability weighting and TabPFN reduce scatter by 17% and 21% and outlier rate by 40% and 45% relative to the best single estimator, and do not differ significantly. The median, a fixed-rule baseline, recovers most of the reduction in outlier rate but only a third of that in scatter. TabPFN reaches the same accuracy from photometry alone; adding the base estimates halves its bias at $z<0.5$. Both give redshift distributions with a 16-17% lower continuous ranked probability score; those of TabPFN are calibrated. Applied without refitting to Data Preview 2 in ECDF-S and COSMOS, both keep a significant reduction in outlier rate, and the weights down-weight an estimator that fails in COSMOS.

## Calibration Precision of a High-Impedance Receiver in the 21-cm Global Spectrum Experiment

https://arxiv.org/abs/2612.44788 | new | astro-ph.IM, astro-ph.CO

Authors: Cong Zhang, Jiacong Zhu, Jiaqin Xu, Shijie Sun, Shenzhe Xu, Jixia Li, Jiajun Yuan, Suonanben, Fengquan Wu, Xuelei Chen

Abstract: The 21-cm global spectrum provides an excellent window to observe the evolution of the early Universe. A high impedance receiver can be used in the global spectrum experiment, which offers a nearly uniform response over a large relative bandwidth, thus breaking the limitation imposed by the impedance matching between antenna and receiver. This paper analyzes the measurement precision of the high-impedance receiver in global spectrum experiment. We consider the main systematic errors: the vector network analyzer (VNA) measurement error, the temperature measurement error, and the gain stability error. We use Monte Carlo simulation to generate 10,000 sets of error combinations, and assess their impacts on observational results. For our experiment setup, we find that the level of systematic error is about 35 mK. This result is applicable to the Hongmeng Project (also known as the Discovering Sky at the Longest wavelength or DSL project), which will deploy an array of satellites on the cislunar orbit by a single rocket launch, to make low frequency imaging and global spectrum measurements. One of the satellites is dedicated to the 21-cm global spectrum observation in the 30-120 MHz frequency range, which employs a multi-receiver design scheme, to minimize systematic effects by cross-comparison of different receiving channels. The high-impedance channel is one to be used. Thus, within an acceptable range of systematic errors, the high-impedance receiver can provide a good measurement of the 21-cm signal, even if the 21-cm signal feature spans a broad frequency range.

## Night-to-Night Radial Velocity Stability of the GHOST Spectrograph at Gemini South

https://arxiv.org/abs/2612.44890 | new | astro-ph.IM

Authors: Henrique Reggiani, Roque Ruiz-Carmona, Vinicius Placco, Jeong-Eun Heo, Cinthya Rodriguez, Manuel Gomez-Jimenez, Emily Deibert, Eder Martioli, Venu Kalari, Joanna Thomas-Osip

Abstract: In this paper, we describe a monitoring of the night-to-night variation of two Radial Velocity Standard stars taken with the Gemini High-resolution Optical SpecTrograph (GHOST). We obtained data of two standard stars from October 2024 to July 2026. Upon discovering a discrepancy between the observed RV stability and that reported from earlier, timeline-limited commissioning data, we proposed an observational campaign to provide RV standards as calibrators for Principal Investigators (PIs) using the instrument to obtain RV data. We tried to correlate the observed RV variations with data from the cameras' temperature, ARC variations, and other parameters; from our analysis, the variations are dominated (or caused) by pressure-driven internal drift. The data show that the instrument is (conservatively) RV stable at the $150/200 \ \mathrm{m\,s^{-1}}$ level in the High and Standard resolution modes, respectively. To improve beyond that requires observing an RV standard star for data calibration. Our final conclusion is that the instrument is currently performing as expected or better than expected for all proposed science cases in the Standard and High-resolution modes for which GHOST was designed.

## Simplifying the reproduction of the dynamical decomposition of simulated galaxies with a modular pipeline architecture

https://arxiv.org/abs/2612.44894 | new | astro-ph.IM, cs.AI, cs.LG

Authors: Juan B. Cabral, Valeria A. Cristiani, Bruno Celiz, Daniela Stauber

Abstract: Context. The dynamical decomposition of simulated galaxies separates their stellar disk and spheroid, and there is no single accepted criterion to do it. GalaxyChop is a Python library that implements several decomposition methods, but its first version ignored the center of mass velocity of the galaxies, needed a compiler at installation for its Fortran90 potential, and had no standard format to save decomposed galaxies or their membership probabilities. Aims. We present a refactoring and the first stable version of GalaxyChop, which addresses these limitations. Methods. The new version introduces: 1) uniform interfaces for the preprocessing steps and the decomposition methods, inspired by the Scikit-Learn API, which can be chained in pipelines; 2) a centering on the center of mass with velocity correction, and two pure Python backends (NumPy and Numba) for the potential energy; 3) a class for decomposed galaxies that keeps the membership probabilities, with a versioned HDF5 format and a command line interface; and 4) the fix of an error that could assign particles to the wrong component. We also include TemplateTransfer, a supervised decomposer that learns from existing decompositions. We validate the library on a galaxy of IllustrisTNG and on a model with known components. Results. Numba is between 3 and 24 times faster than NumPy for 10^3 to 10^4 particles. The six methods give a disk mass fraction of the TNG galaxy from 57% to 86%. After transferring the criterion of each method, the average precision on the model with known components ranges from 0.89 to 0.98 for the disk and from 0.84 to 0.96 for the spheroid. Conclusions. The uniform interface allows us to compare several methods on the same galaxy with a few lines of code, and a supervised decomposer fits into the same interface. GalaxyChop is free software under the MIT license.

## Quantum-inspired tensor networks reveal hidden anomalies across incomplete multi-band astronomical surveys

https://arxiv.org/abs/2612.45019 | new | astro-ph.IM

Authors: Bin Yang, Ce Yu

Abstract: Large-scale multi-band surveys (Gaia DR4, Rubin LSST, Euclid, CSST) generate massive heterogeneous streams where missing passbands, heteroscedastic noise, and non-detection limits degrade deep generative detectors. Here we introduce a continuous-feature Matrix Product State (MPS) Born machine governed by a unified quantum Positive Operator-Valued Measure (POVM) contraction that analytically marginalizes missing passbands (exact Kraus channels), measurement uncertainties, and censored upper limits without imputation or retraining, while decomposing surprisal into 1-body and multi-body entanglement terms with closed-form conditional posteriors. Across nearly 300 million real sources spanning Gaia DR4 (including 106-dimensional continuous XP spectra), ZTF, 2026 Rubin LSST alerts, and Euclid DR1, MPS outperforms modern deep and parameter-free tabular baselines while running 8-153x faster on one CPU (4.7 min for 100% of the 296,695,703-star Gaia DR4 archive; 14.3 J per million alerts on CPU and 7.6 J directly metered on an L20 GPU), yielding zero-shot recoveries of pipeline-missed dark massive companions, extragalactic novae, missing-band microlensing, hostless Rubin superluminous supernovae, and uncataloged X-ray/radio extremes.

## Astreon: Sensor-Agnostic Self-Supervised Learning for Multi-Band Astronomical Imaging

https://arxiv.org/abs/2612.45362 | new | astro-ph.IM

Authors: Arnesh Batra, Karthik Gaur, Paras Balani, Ashutosh Ojha, Mywish Anand, Pranath Reddy, Hanna Parul, Sergei Gleyzer

Abstract: Astronomical surveys observe the sky at different wavelengths, spatial resolutions, and depths. These differences complicate the transfer of learned representations across instruments, particularly for models that assume a fixed set of photometric bands. We introduce Astreon, a self-supervised learning framework for multi-band astronomical imaging. Astreon encodes each band independently through a shared tokenizer conditioned on its effective wavelength and combines the resulting representations through cross-band attention. This design accommodates variable filter sets and incomplete band coverage within a single architecture. Using LeJEPA, we independently pretrain two models, Astreon-Rubin and Astreon-Roman, on observations from the Vera C. Rubin Observatory and the Nancy Grace Roman Space Telescope, respectively. Each has a 15.8-million-parameter encoder, or about 22 million parameters including the pretraining heads. To the best of our knowledge, Astreon is the first general-purpose astronomical foundation model pretrained on multi-band Roman observations, using approximately 1.5 million sources from commissioning data. We evaluate the frozen representations of both models on galaxy morphology classification, physical property estimation, and structural segmentation using observations from other surveys. On Galaxy10, linear classifiers trained across four filter configurations achieve accuracies of 74.1% with Astreon-Rubin and 74.6% with Astreon-Roman when only the r band is available, compared with 61.4 for AION-1 Base.

## LNEM: Lunar Neural Elevation Model

https://arxiv.org/abs/2612.42683 | cross | cs.CV, astro-ph.EP, astro-ph.IM, cs.AI, cs.GR

Authors: Suwan Lee, Jo Ryeong Yim, Kibaek Park, Dong-Gyu Kim, Eunhyeuk Kim, Minsup Jeong, Chae Kyung Sim, Seokju Lee

Abstract: High-resolution and high-precision digital elevation models (DEMs) of the lunar surface are essential for landing site selection and geological research. However, traditional stereo matching provides a limited representation of the 3D scene, struggling with non-textured regions and extreme illumination variations. Recent lunar neural rendering methods are also ill-suited for 3D reconstruction due to their reliance on simple pinhole approximations for pushbroom sensors. These challenges are further compounded by geometric misalignment, distributional bias, and labor-intensive handcrafted preprocessing in satellite image pipelines. To address these issues, we introduce the Lunar Neural Elevation Model (LNEM), a volumetric reconstruction method that explicitly incorporates the pushbroom imaging process. A core component of our approach is Lunar Studio, a multi-orbit dataset and pipeline constructed using Rigorous Sensor Models (RSMs) to produce geometrically consistent observations from the Lunar Reconnaissance Orbiter Camera (LROC) Narrow Angle Camera (NAC) and the Korea Pathfinder Lunar Orbiter (KPLO) Lunar Terrain Imager (LUTI). LNEM integrates this pushbroom camera formulation with learned shadow modeling, enabling geometrically grounded and illumination-aware volumetric rendering under challenging lunar lighting conditions. Extensive experiments demonstrate that LNEM achieves geometrically consistent reconstruction across multiple sensors under diverse viewing and illumination conditions, providing a scalable complement to conventional DEM pipelines. To support reproducibility and future lunar research, we release Lunar Studio, the multi-orbit dataset, and the LNEM reconstruction pipeline.

## LISA beam alignment mechanism: design, analysis, calibration and next steps

https://arxiv.org/abs/2612.42689 | cross | physics.ins-det, astro-ph.IM, gr-qc

Authors: Nils Frederik Hasselmann, Carla Lebreton, Thomas Aubrun, Jolan Gauthier, Thomas Ernst, Valentin K\"Ubler, Tim Sander, Kilian Blair-Fassl, Eva Gomez Fenes, Michael Schneider, et al. (23 authors)

Abstract: The active compensation of linear tilt-to-pathlength coupling terms can prevent angular jitter from degrading the science signal in (space-based) gravitational wave detectors, using laser interferometric measurements. Linear coupling of angular to pathlength jitter may arise from imperfections in alignment and manufacturing of the instrument optics. In conjunction with residual noise in interferometric angle measurement, linear coupling may not be fully removable in post-processing, necessitating active compensation. The design, analysis, and calibration of a mechanism, which laterally shifts the beam to this end by rotating two plane-parallel plates inclined with respect to the nominal optical axis, is presented in this publication.

## SNOW: A Tool for Mapping the Relative Response of Neutron Monitors to Solar Neutrons

https://arxiv.org/abs/2612.43058 | cross | physics.space-ph, astro-ph.IM, astro-ph.SR

Authors: Abhinandan Dass, Birupaksha De, Veronica Bindi, Cristina Consolandi, Claudio Corti, Nikolay Nikonov

Abstract: The expected solar neutron signal at ground-based neutron monitors varies with station altitude and solar zenith angle. We have developed SNOW (Solar Neutron Observability Worldmap), a numerical tool that maps the relative response of an NM64 neutron monitor at a reference atmospheric depth and accounts for station altitude when comparing individual monitors. The user specifies the event date and UTC time, assumed source spectral index, and response model. The station list can be extended. The default model combines the assumed solar neutron source spectrum, neutron survival during Sun-Earth propagation, atmospheric transmission, and the NM64 detector yield. The alternative model uses a published 6NM64 yield function derived from atmospheric cascade simulations, tabulated up to a solar zenith angle of $60^\circ$. For the September 7, 2005 solar neutron event, SNOW ranks Mexico City first among the 16 stations considered, consistent with observations. Using the default model, we find that the sea-level signal falls to 1% of its overhead value at a solar zenith angle of $\sim 47^\circ$. At similar solar zenith angles, Calgary (1123 m) has a modeled signal five times that at Nain (46 m). Both models identify the same highest-ranked station for all eight historical events within their common angular coverage. The dependence of normalized response on spectral index is sensitive to the lower energy limit and response model. SNOW facilitates rapid identification of favorable neutron monitors following solar flares for solar neutron detection and could be integrated into near-real-time space weather monitoring systems.

## Reconstructing Solar Gravity between Mars and Jupiter with Gaia DR4 Asteroid Orbits

https://arxiv.org/abs/2612.43910 | cross | astro-ph.EP, astro-ph.IM, gr-qc

Authors: Leandros Perivolaropoulos (University of Ioannina)

Abstract: We test solar gravity between Mars and Jupiter using 183,497 astrometric positions of 3,437 asteroids from Gaia Data Release 4. We define the fractional gravitational excess as the difference between the inferred inward solar acceleration and its Newtonian prediction, divided by the latter. A constant fractional excess would be indistinguishable from a change in the solar gravitational parameter. We therefore reconstruct its radial variation while simultaneously fitting this parameter and each asteroid's orbit. The fractional excess at 2.7 astronomical units (AU) minus the mean excess at 2.3 and 3.1 AU is $(-0.22 \pm 3.69)\times 10^{-10}$ (one formal standard error), consistent with the inverse-square law. Planetary perihelion precession places tighter constraints than Gaia on the power-law and Yukawa modifications of Newton's law considered here. Asteroid observations, however, can provide stronger constraints on gravitational modifications concentrated within the asteroid belt. For a Gaussian fractional excess centered at 2.7 AU with standard deviation 0.20 AU, our formal 95% upper limit on the magnitude of the additional acceleration at the center is $3.12\times 10^{-13}$ m s$^{-2}$. Alternative models of astrometric uncertainties and asteroid dynamics yield limits of $(2.8\text{--}9.1)\times 10^{-13}$ m s$^{-2}$. Our reference constraint is approximately 1,200 times tighter than that inferred from Mars's residual perihelion precession. This advantage depends critically on how rapidly the additional acceleration decreases toward Mars. The two constraints become equally stringent when a second Gaussian with the same center and twice the width contributes only 4.4% of the peak gravitational excess.

## Recursive Structure Discovery as an Inductive Bias for Symbolic Regression

https://arxiv.org/abs/2612.43955 | cross | cs.LG, astro-ph.IM

Authors: Wassim Tenachi, Rodrigo Ibata, Alejandro Miguel Illescas Gim\'enez, Yashar Hezaveh, Laurence Perreault Levasseur, Pierre-Luc Bacon

Abstract: Symbolic regression (SR) can recover analytic laws from data, but its search space is enormous. Many scientific targets are structurally simple, for example additively or multiplicatively separable, often inside a nonlinearity, yet most SR pipelines do not exploit this. We introduce a recursive structure discovery step that tests for separability using accurate derivatives from a small neural model trained with second-order updates. The method decomposes $y=f(\mathbf{x})$ into a hierarchy of simpler subfunctions, which we feed to SR as a soft structure prior rather than a hard constraint, so that guidance is followed when it helps and abandoned when it misleads. This plug-in reduces search complexity, improves interpretability, and can attach to any SR backend; here we pair it with a deep RL generator. On SRBench (Feynman, 116 equations), the structure-aware pipeline achieves state-of-the-art exact recovery at $72.4\%$, and is the first structure-aware method to remain effective under noise, recovering $61.2\%$ at $10\%$ noise where prior separability-based approaches fall to between $0.7\%$ and $10.7\%$.

## FAME: Factorized Astronomical Multimodal Embeddings

https://arxiv.org/abs/2612.44525 | cross | cs.LG, astro-ph.IM

Authors: Ilay Kamai, Hagai B. Perets, Alex M. Bronstein

Abstract: Stellar astrophysics observes the same stars through instruments with vastly different noise, resolution and coverage, and some key properties, like stellar age, are measured by none of them alone. We present FAME, a foundation model for stellar astrophysics that combines seven modalities from six large-scale surveys via pretrained modality-specific encoders and a small alignment module. Its latent space is factorized into a shared and a residual subspace, so that alignment preserves what each modality holds alone, and the shared subspace is trained with a joint-embedding objective extended by a graph-Laplacian penalty over catalogued physical coordinates. Under frozen linear probing, FAME outperforms unaligned features, is more label-efficient than a single-latent alignment baseline, and leads each of four existing astrophysics foundation models on at least five of seven targets. When the surveys that measure activity or $v\sin i$ are withheld, FAME still recovers them ($R^2=0.53$ and $0.62$), where a supervised model trained under the same schedule retains little ($0.08$ and $0.16$). Rare stellar populations are better decoded from the residual subspace, and the representation supports cross-modal spectral generation. To our knowledge, FAME is the first stellar foundation model to combine time series, spectra and astrometry at the million-star scale. Code: https://github.com/IlayMalinyak/FAME

## Life as an anomaly against a systemic baseline

https://arxiv.org/abs/2612.45217 | cross | physics.pop-ph, astro-ph.EP, astro-ph.IM

Authors: Tereza Constantinou

Abstract: On exoplanets, life is recognisable as a deviation from abiotic expectation. Yet, that expectation is set by latent variables, historical or stochastic, that cannot be recovered from a spectrum alone. Observations of obligate uninhabited neighbours can help constrain these otherwise inaccessible variables; having shared a natal disc, a stellar irradiation history, and a linked dynamical evolution with the target world. Systemic retrievals use these biologically-uncomplicated worlds to marginalise over shared latent parameters, and define a system-specific abiotic baseline. It is against this baseline that potentially biological anomalies can be identified.

# Cross-lists stored in other files of this day

- 2612.41471 in astro-ph.GA.md: Sub-Arcsecond 2D Optical Imaging and Host-Deblended Light Curves of Quasars from Gaia DR4 1D Scans
- 2612.41473 in astro-ph.GA.md: Fast, accurate integration of coupled radiative transfer and chemistry
- 2612.41546 in astro-ph.HE.md: Towards a Universal Photon-Hadron Discriminant for Surface Detector Arrays
- 2612.42364 in astro-ph.GA.md: Local Group Massive-Star Contamination in Gaia DR4 (Gaia-CRF4): Reference-Frame Spin Bias, Dust Mimicry, and Spurious H$\alpha$ Redshifts in M31 and M33
- 2612.43031 in astro-ph.HE.md: Early UV follow-up of gravitational wave events with the Ultraviolet Transient Astronomy Satellite
- 2612.43052 in astro-ph.GA.md: Ephsta: A pipeline for resolving blended stars in the era of Euclid and Roman follow-up microlensing observations
- 2612.43122 in astro-ph.SR.md: Adversarial Domain Adaptation for M-Dwarf Stellar Parameter Estimation
- 2612.43218 in astro-ph.HE.md: Black Hole Magnetospheres Resolved with Physics-Informed Neural Networks
- 2612.43782 in astro-ph.GA.md: Remeasuring Extreme Galaxy Sizes in Euclid Q1
- 2612.44251 in astro-ph.GA.md: Magnitude-dependent corrections to Gaia DR4 photometry from Landolt standards
- 2612.45008 in astro-ph.GA.md: Astro-DSB: Physics-Informed Generative Super-Resolution for Astronomical Imaging Surveys
