# astro-ph.IM, announced 2027-01-01

11 papers in full, 4 cross-lists stored in other files.

## PROTEUS: simulating the coupled interior-atmosphere evolution of rocky planets through deep time

https://arxiv.org/abs/2612.49162 | new | astro-ph.IM, astro-ph.EP, physics.ao-ph, physics.geo-ph

Authors: Tim Lichtenberg, Harrison Nicholls, Mara Attia, Laurent Soucasse, Patrick Bos, Mariana Sastre, Dan J. Bower, Robb Calder, Lorenzo Cesario, Emeline Decocq, et al. (29 authors)

Abstract: PROTEUS (https://proteus-framework.org) is an open-source framework that simulates the coupled evolution of the interiors and atmospheres of rocky planets and sub-Neptunes through deep time. A simulation begins in the magma ocean epoch of a young planet and ends with a solid mantle or permanently molten interior, beneath an atmosphere that is outgassed, altered, or lost. Interior structure, mantle energetics, volatile exchange, atmospheric energy balance, escape, the host star, tides, and accretion events are each modelled by a separate module. PROTEUS integrates these modules forward in time, so that each responds to the current state of the others, and derives synthetic spectra and phase curves from the evolved planet. Because the terrestrial planets of the Solar System passed through the same regime, the framework also serves to reconstruct the early Earth, Venus, Mars, and Mercury. PROTEUS is written in Python and configured through a single TOML file.

## Searching for the Palomar Triple-Transients in the Harvard's Digital Access to a Sky Century

https://arxiv.org/abs/2612.50008 | new | astro-ph.IM, astro-ph.GA

Authors: Zhengjie Tian, Quentin Andrew Parker, Partha Sarathi Pal, SeyedAbdolreza Sadjadi, Andreas Ritter

Abstract: We investigate reported short-lived ``transient" point sources recently discovered on a 1952 Palomar red exposure and absent from a blue exposure taken 50 minutes later. We analyzed 14,457 DASCH digital cut-outs of the area obtained from scanning a century's worth of blue-sensitive plates taken between 1887 and 1989 to look for evidence for historical precursors. We applied spatial-background subtraction, Gaia-based astrometric refinement, image-specific empirical point-spread-function modeling, and identical selection criteria at the triple transient position and for 10 blank fields looking for viable astrophysical images. Of 14,410 cut-outs, 4,505 yielded acceptable astrometric solutions with 850 passing PSF quality control. We identified 15 candidates, five at the Triple Transients position and 10 across the 10 blank fields. The corresponding occurrence fractions are 0.588 % and 0.118 %. The Palomar transient field excess has an exact one-sided probability of $p=0.0086$. Further visual inspection and comparison with resolution-matched Palomar images left 3 from 5 strong candidates ac21759, ac40196, and dnb01775 in the Palomar transient field. Their Johnson-$B$ magnitudes were $11.95\pm0.04$, $14.37\pm0.07$, and $14.96\pm0.07$ at epochs 1919.66, 1947.31, and 1977.45, respectively. The same vetting applied to the 10 blank fields reduced the transient detections from 10 to 3. The most reliable transient detections across all fields have normalized cumulative profiles broadly consistent with bona-fide brightness-matched stellar sources on the same plates. These statistically significant independent source detections against 10 empty fields establish recurrent, short-duration optical activity at the reported Palomar transient position region over several decades and strengthen an astrophysical interpretation of the 1952 event.

## A binned likelihood for finite Monte Carlo simulations with correlated events

https://arxiv.org/abs/2612.50066 | new | astro-ph.IM, hep-ex, physics.data-an

Authors: Kozo Fujisue

Abstract: To produce model predictions of complex observables in physics, Monte Carlo simulations are often employed. These simulations are frequently produced in several stages, such as the generation of cosmic-ray induced air showers followed by the simulation of detector responses. In such cases, a single parent event can be used to generate multiple child events, leading to correlations between the child events. When the predictions are compared to real data, the finite statistics of the simulated events, including such correlations, must be taken into account. In this study, we present a binned likelihood that incorporates the statistical uncertainty of finite Monte Carlo simulations with reused parent events. For practical use, likelihoods with different levels of approximation are introduced for both frequentist and Bayesian analyses. We demonstrate that the proposed likelihoods improve the coverage compared with existing methods that ignore these correlations.

## BURSTT-OGA16: A Prototype VLBI Outrigger Station in Ogasawara, Japan

https://arxiv.org/abs/2612.50129 | new | astro-ph.IM

Authors: Hiroto Masaoka, Rafa Nanda Akilah, Ryota Uchiumi, Shih-Hao Wang, Mareki Honma, Kazuyoshi Sunada, Tomoaki Oyama, Takuya Akahori, Shintaro Yoshiura, Yusuke Kono, et al. (47 authors)

Abstract: Precise localization of fast radio bursts (FRBs) within their host galaxies is essential for identifying progenitors and characterizing local environments. The Bustling Universe Radio Survey Telescope in Taiwan (BURSTT) is a wide-field array to localize bright nearby FRBs with Very Long Baseline Interferometry (VLBI). We present OGA16 (the Ogasawara 16-antenna array), the first international prototype outrigger station of BURSTT, located in Japan $\sim$2080 km from the main station in Fushan and operating at 400-800 MHz. We measure a delay stability of <0.16 ns RMS after calibration, an array system equivalent flux density (SEFD) of $\sim$300 kJy (10% accuracy), and a Fushan-Ogasawara trigger latency of 131 ms (median) and <738 ms (99%). We detect VLBI fringes of a giant radio pulse (GRP) from the Crab pulsar between OGA16 and the main station. These results demonstrate the station-level sensitivity, timing, and phase coherence required for triggered VLBI observations of FRBs, establishing OGA16 as a pathfinder for future outrigger stations and low-frequency VLBI networks.

## Time Origins and Metadata Defects in ESA Gaia DR4 VOParquet and TAP Products

https://arxiv.org/abs/2612.50386 | new | astro-ph.IM, astro-ph.EP, astro-ph.SR

Authors: River Tamoor Baig

Abstract: Applying the embedded VOTable XML time origin in ESA's Gaia Data Release 4 (DR4) orbital catalogs shifts periastron 7.5 yr (2,739.375 d) early. Although all 10 orbital VOParquet products declare J2010.0, fixed-element tests on 14 radial-velocity systems, three along-scan astrometric systems, and 34 matched resolved pairs, alongside cross-table phase comparisons, show that periastron is referenced to J2017.5. Using J2010.0 displaces orbital phase beyond 0.10 cycle for 80.44% of 6,596,994 primary solutions and beyond 0.25 cycle for 50.81%. A table-wide offset is unsafe, however, because nonzero external dates in constrained radial-velocity rows already hold full Julian Dates, while other products bind intervals or spacecraft-centric times to barycentric time. Auditing representative headers across all 142 public DR4 bulk products and selected Table Access Protocol (TAP) columns uncovers defects in 27 products beyond ESA's Known Issues as of 2026 December 22. These span three malformed XML headers, shared TAP and VOParquet unit errors across over 71 million populated cells, incompatible Unified Content Descriptors, and linear units on logarithmic stellar ages and accretion rates. In Solar System epoch spectra, headers and documentation both specify barycentric times. Measured transit delays across three archive bins support spacecraft reception times instead. I provide column-specific conversion rules, a provenance-checked Python reference implementation that suspends overrides when headers change, and numerical tests that catch errors even when metadata and documentation agree.

## Updates from NectarCAM, a camera for the Medium-Sized Telescopes of CTAO

https://arxiv.org/abs/2612.50650 | new | astro-ph.IM

Authors: Am\'elie Cl\'ement, Vincent Marandon, CTAO NectarCAM Collaboration

Abstract: NectarCAM is a Cherenkov camera designed for the medium-sized telescopes (MSTs) of the Cherenkov Telescope Array Observatory (CTAO) at its Northern site. It is optimized for the detection of very-high-energy gamma rays in the energy range from approximately 80 GeV to 50 TeV. The camera features a modular architecture comprising 1855 pixels, each sampled at 1 GHz, and provides a field of view of 8 degrees. The first camera has been fully integrated and is currently undergoing extensive performance testing in a dark room at a test bench of CEA Paris-Saclay under varying temperature conditions. In parallel, the integration of additional cameras has begun. In this contribution, we present the current status of the NectarCAM project along with the latest performance results.

## Projected performance of the upgraded prototype Schwarzschild-Couder Telescope

https://arxiv.org/abs/2612.50932 | new | astro-ph.IM, astro-ph.HE

Authors: Miguel Escobar Godoy (on behalf of the CTAO SCT Project)

Abstract: The Schwarzschild-Couder Telescope (SCT) is a medium-sized telescope candidate for the Cherenkov Telescope Array Observatory (CTAO) featuring novel dual-mirror optics and a finely pixelated silicon photomultiplier (SiPM) camera. The prototype SCT (pSCT) with a 9.7 meter diameter primary mirror was inaugurated in 2019 at the Fred Lawrence Whipple Observatory in southern Arizona and detected the Crab Nebula with a partially instrumented camera with 1,536 pixels. Currently, the pSCT camera is being upgraded with improved camera electronics and achieved first light in April 2026 with a partially instrumented focal plane. The fully instrumented camera will have an 8{\deg} field of view and a total number of 11,328 pixels. In this proceeding, we present preliminary results on instrument response functions and performance metrics of the fully instrumented pSCT using Monte Carlo simulations analyzed using ctapipe, the official Python framework for CTAO data processing.

## Learning to Remove Interstellar Emission via Latent Space Alignment

https://arxiv.org/abs/2612.51035 | new | astro-ph.IM, astro-ph.HE, hep-ex

Authors: Sanja Dumen\v{c}i\'{c} (CAC, University of Nova Gorica), Saptashwa Bhattacharyya (CAC, University of Nova Gorica), Giacomo Principe (INFN, Trieste), Dmitry Malyshev (ECAP, Friedrich-Alexander University), Gabrijela Zaharija\v{s} (CAC, University of Nova Gorica), Roberto Ruiz De Austri (IFIC, University of Valencia), Sascha Caron (NIKHEF, Amsterdam)

Abstract: Accurately modelling and removing the Diffuse Interstellar Emission (IEM) is key to detecting and characterizing $\gamma$-ray sources and uncovering faint or novel astrophysical signals in Fermi-LAT data. In this work, we investigate representation learning for simulated Fermi-LAT $\gamma$-ray maps using a deep neural network (DNN) trained exclusively on the reconstruction of the $\gamma$-ray background. We show that the learned compressed latent space naturally separates diffuse background and source populations, with total-sky (background + source) maps forming a continuum between them according to background dominance. Building on this structure, we apply latent space alignment to map total-sky representations toward the background manifold, establishing a compact and flexible foundation for background subtraction and future conditional generative tasks.

## Organic complexity in UV-irradiated CH$_3$OH:NH$_3$ ice residues

https://arxiv.org/abs/2612.49240 | cross | astro-ph.EP, astro-ph.IM

Authors: Marissa A. Maney, Mahesh Rajappan, Noam Lotem, John M. Eiler, Karin I. \"Oberg

Abstract: Meteorites contain a vast array of organic molecules, some of which may have contributed to prebiotic chemistry on early Earth. One potential source of this molecular complexity is the energetic processing of interstellar and protostellar ices, where ultraviolet (UV) radiation gives rise to radicals, driving a rich organic ice chemistry. To investigate this organic production channel, we irradiate methanol-ammonia (CH$_3$OH:NH$_3$) ice analogs under astrophysically relevant conditions, including isotopically labeled mixtures to confirm carbon and nitrogen assignments. Following UV irradiation and thermal processing, refractory organic residues are recovered and analyzed using high-resolution Orbitrap mass spectrometry. The residues contain a diverse suite of organic products, including hexamethylenetetramine (HMT) and related compounds, and are enriched in nitrogen but depleted in oxygen relative to the starting ice composition (starting ice: C/O:H/C:N/C = 1.0:5.0:0.3; residue: 5.1:1.9:0.5). We identify seventeen molecular formulas consistent with amino acids, including formulas corresponding to fifteen of the twenty proteinogenic amino acids. These include molecular formulas consistent with arginine, asparagine, and a C$_7$ amino acid that, to our knowledge, have not previously been reported in astrophysical ice analog experiments, although structural isomers cannot be distinguished by the present analysis. Eleven of these overlap with formulas reported in samples from asteroid Bennu. These results demonstrate that UV processing of ammonia-rich interstellar ice analogs produces chemically diverse, nitrogen-rich organic residues containing numerous molecular formulas consistent with amino acids, supporting interstellar ice photochemistry as a source of prebiotically relevant organic material incorporated into primitive asteroids and meteorites.

## Asteroids in full color: a unified SDSS-SkyMapper catalog and taxonomy

https://arxiv.org/abs/2612.50200 | cross | astro-ph.EP, astro-ph.IM

Authors: A. Sergeyev, B. Carry, F. Tinaut-Ruano, C. Wolf, C. Onken, I. Slyusarev

Abstract: Broadband colors from wide-field surveys are the main source of taxonomic information for most asteroids. Merging surveys in a common photometric system increases the size and homogeneity of color catalogs. The near-ultraviolet (near-UV) u band helps to separate the primitive complexes. We build a homogeneous catalog of asteroid colors from SDSS DR17, Stripe 82, and SkyMapper DR4, and derive probabilistic taxonomic classifications and phase-color trends. Asteroids were identified with SkyBoT ephemerides, and stationary and spurious sources were removed. The SkyMapper colors were transformed into the SDSS system and averaged with the SDSS colors. We classified the asteroids into ten taxonomic complexes with a Bayesian classifier based on four colors, and tested it by cross-validation against spectroscopic classes. The catalog provides SDSS-system colors for 566,120 asteroids (485,268 from SDSS and 152,070 from SkyMapper, with 71,218 in common). Of the 484,956 asteroids with at least two color indices, 262,346 (54.1%) received a taxonomic label. The S, C, and X complexes account for 86.6% of them. The complexes recover the expected albedo ordering and the radial compositional gradient of the main belt, although the classifier does not use albedo. The u-g color separates the C complex into groups with a flat near-UV continuum and with near-UV absorption consistent with hydrated silicates. The u-g phase slope is steepest for the silicate group and smallest for the primitive group. In g-r the primitive and X groups become bluer with phase angle. At faint magnitudes, members of the narrow complexes are increasingly assigned to broader ones. Individual asteroids with a rare-complex label require spectroscopic confirmation.

## Simultaneous H$\alpha$ Polarimetric and Spectral Differential Imaging of AB Aur: A Localized H$\alpha$ Excess at $f_1$ and the Optical Variation of AB Aur b

https://arxiv.org/abs/2612.50787 | cross | astro-ph.EP, astro-ph.IM, astro-ph.SR

Authors: Taichi Uyama, Miles Lucas, Jun Hashimoto, Ya-Wen Tang, Yuuhiko Aoyama, Thayne Currie, Ruobing Dong, Olivier Guyon, Kellen Lawson, Julien Lozi, et al. (25 authors)

Abstract: AB Aur hosts a complex protoplanetary disk and an enigmatic signal widely identified as a protoplanet (AB Aur b). We present 2024 Subaru/SCExAO+VAMPIRES imaging with simultaneous narrowband H$\alpha$ and adjacent-continuum (H$\alpha$_cont) filters, which allows polarimetric and spectral differential imaging (PDI and SDI) on the same data set, with simultaneous SCExAO/CHARIS near-infrared imaging, and re-reduced 2021 VLT/SPHERE/ZIMPOL H$\alpha$/continuum data. VAMPIRES detected AB Aur b in total intensity in both filters, with no large change in shape and a polarization below $24\%$. CHARIS also detected it, whereas ZIMPOL did not. Since 2020 its optical flux has varied more than the star's, while its near-infrared brightness remained similar, suggesting they trace different components. Like the HST H$\alpha$ variability, this is a potential signature of variable accretion. These results and earlier near-infrared and H$\alpha$ observations are consistent with an accreting object embedded in circumplanetary material. In H$\alpha$ polarized intensity the $S_2$ spiral, the bridge and the $f_1$ arm are detected. The $f_1$ arm follows a logarithmic spiral of sky pitch angle $67^\circ \pm 6^\circ$ out to an inflection node at $29 \pm 2$ au, beyond which it flattens to $39^\circ \pm 4^\circ$. After SDI, only $f_1$ retains a likely H$\alpha$ excess, which coincides with the brightest polarized emission at its radius in both filters and can arise from a local density or illumination enhancement scattering the stellar H$\alpha$ line or from in-situ H$\alpha$. The suppression of $S_2$ and the bridge and the stable stellar line-to-continuum ratio suggest that the excess is local to $f_1$ and may include an in-situ component.

# Cross-lists stored in other files of this day

- 2612.49224 in astro-ph.HE.md: LAC-TEL: A two-layer Water Cherenkov Detector Array (WCDA) for detecting cosmic ray electrons and $\gamma-$rays
- 2612.50140 in astro-ph.CO.md: Photometric Selection and the Color Dependence of the Cosmic Quasar Dipole
- 2612.50144 in astro-ph.GA.md: A Proper Motion Study in the Carina Star-Forming Region from James Webb Space Telescope and Nancy Grace Roman Space Telescope Observations
- 2612.50411 in astro-ph.SR.md: Stellar Spectral Libraries for Stellar Population Studies
