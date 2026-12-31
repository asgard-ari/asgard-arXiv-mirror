# astro-ph.IM, announced 2026-12-31

11 papers in full, 9 cross-lists stored in other files.

## Rapid Gravitational-Wave Inference with Batched Parallel Tempering

https://arxiv.org/abs/2612.47196 | new | astro-ph.IM, gr-qc

Authors: Hengyu Wu, Tonghua Liu, Cheng-Gang Shao, Shuo Cao, Bing Sun, Marek Biesiada, Kai Liao

Abstract: Updates to waveform models or detector calibration can shift the inferred masses and spins of merging black holes. Distinguishing such shifts from Monte Carlo fluctuations requires repeated analyses that can take hours each. Using a multicore processor and a single consumer-grade graphics processing unit (GPU), we reanalyzed five binary black hole mergers in under two hours. These include the two loudest of the 161 new candidates in the Gravitational-Wave Transient Catalog (GWTC-5.0). Gravitational-Wave Parallel Tempering with CUDA (GWPT-CUDA) batches likelihood evaluations across temperatures and jointly samples source and calibration parameters. The processor generates waveforms in parallel, while native CUDA kernels evaluate the network likelihood over the full analysis frequency grid. For 15 source parameters per event, we normalize absolute differences from catalog values by the corresponding 90\% credible interval width in the catalog. The median normalized differences are 0.78\% for posterior medians and 1.12\% for interval widths.

## Deep learning detection of gamma-ray sources in Fermi-LAT data

https://arxiv.org/abs/2612.48069 | new | astro-ph.IM, astro-ph.HE

Authors: G. Principe (on behalf of the Fermi-LAT Collaboration), S. Bhattacharyya (on behalf of the Fermi-LAT Collaboration), D. Malyshev (on behalf of the Fermi-LAT Collaboration), G. Zaharijas (on behalf of the Fermi-LAT Collaboration)

Abstract: We present a novel end-to-end deep-learning framework for gamma-ray source detection and characterization that addresses key limitations of traditional likelihood-based analyses, which are strongly affected by large and uncertain diffuse gamma-ray backgrounds, particularly near the Galactic plane. Our approach replaces explicit background modeling with a data-driven strategy, combining a U-Net-based segmentation network with dedicated deep neural networks for source localization, flux estimation, and probabilistic validation. Trained on realistic simulations of ten years of Fermi-LAT observations, the method demonstrates robust performance across different interstellar emission models, achieving completeness and precision comparable to established likelihood-based catalogs. This work establishes a scalable and model-independent framework, paving the way for next-generation applications of deep learning in gamma-ray source detection and characterization.

## Arc-Based Global Astrometry and HPC: Context, Motivations, and the Parallel Implementations Issues

https://arxiv.org/abs/2612.48164 | new | astro-ph.IM

Authors: Alberto Vecchiato, Valentina Cesare, Beatrice Bucciarelli, Mario Gilberto Lattanzi

Abstract: One of the main goals of global astrometry is to provide an absolute (inertial) reference frame for astronomical use. In technical jargon, such a reference frame is the "materialization" of a corresponding reference system, obtained by attributing spatial coordinates and proper motions to light sources in the sky. The current approach is based on a scanning measurement technique that ultimately requires solving a large, sparse, and overdetermined system of linear equations. Since these measurements are relative to the satellite's reference frame, the unknowns of the system necessarily include the satellite's attitude with respect to the target absolute reference frame. An alternative arc-based astrometric model and measurement approach could avoid these nuisance parameters but introduces new challenges for implementing a parallel version of the solution algorithm.

## Kadane's algorithm for fast boxcar pulse detection

https://arxiv.org/abs/2612.48271 | new | astro-ph.IM, astro-ph.HE

Authors: Dotan Gazith, Pravir Kumar, Eran Assaf, Barak Zackay

Abstract: Searches for fast radio bursts (FRBs) are often limited by computing power. A common and computationally expensive component is the boxcar search for a pulse of unknown width and arrival time in each beamformed and dedispersed time series. We present a surrogate for the boxcar search based on Kadane's algorithm for the maximum-subarray sum. Subtracting a bias from the stream turns Kadane's single linear pass into a width-penalized search, and a pair of calibrated biases (one full-resolution pass and one 4x-decimated pass) covers the full range of pulse widths (1 <= w <= 128). In an injection-recovery simulation, our surrogate recovers all injections, as Heimdall's full-resolution power-of-two boxcar bank nearly does, while SIGPROC seek's decimated power-of-two scan misses 14 per cent of them. On a single CPU core, in the same implementation framework, the calibrated pair runs 3.7 times faster than Heimdall's bank. It runs 1.3 times faster than SIGPROC seek's scan, amounting to a 47 per cent increase in search recoveries per unit run time.

## Testing False Positive Biosignature Scenarios with the Habitable Worlds Observatory

https://arxiv.org/abs/2612.48967 | new | astro-ph.IM, astro-ph.EP

Authors: Edward W. Schwieterman, Joshua Krissansen-Totton, Jacob Lustig-Yaeger, Sukrit Ranjan, Natalie Hinkel, Eric Mamajek, Giada Arney, Ravi Kopparapu, Victoria Meadows, Stephanie Olson, et al. (11 authors)

Abstract: The search for life is one of the primary science cases for the Habitable Worlds Observatory. Important potential biosignatures include molecular oxygen (O$_2$) and its photochemical proxy ozone (O$_3$), which could signify the presence of a global biosphere powered by oxygenic photosynthesis, as is the case for Earth. However, some proposed planetary processes---such as a runaway greenhouse coupled with massive hydrogen escape---could lead to the abiotic accumulation of substantial free O$_2$. It is unknown how common these processes are. We propose collecting a valuable control sample for interpreting oxygen-based biosignatures on temperate and potentially habitable planets by searching for O$_2$ and/or O$_3$ on non-habitable planets. These non-habitable planets will include those that receive too much radiation (i.e., located in the "Venus Zone") and those for which habitable conditions can be excluded through spectral characterization, such as a lack of water vapor. We identify near-UV sensitivity (0.25-0.40 $\mu$m) as a key capability for detecting O$_3$ on hypothetical O$_2$-enriched Venus Zone planets, where shorter wavelengths confer advantages for inner-working-angle (IWA) and thus implied yield. If we find abiotic O$_2$ is uncommon on non-habitable planets, we can be more confident in our interpretation of O$_2$ as a biosignature on habitable worlds. On the other hand, the detection of substantial O$_2$ and/or O$_3$ on non-habitable planets would validate some predictions for planetary atmospheric evolution and demand stricter contextual standards of evidence for potential biosignatures that may be detected in the main HWO sample of candidate ExoEarths.

## An Open-Source Transit Search of 6,667 M and K Dwarfs in TESS Sectors 85--86 and the Sub-Neptune Candidate TIC 65575657

https://arxiv.org/abs/2612.47433 | cross | astro-ph.EP, astro-ph.IM

Authors: Cemre Metin Karademir

Abstract: We searched 200-s TESS-SPOC light curves of 6,667 M and K dwarfs ($T_{\rm eff} \le 5200$ K, $R_\star \le 0.80 R_\odot$, $T \le 13.5$) from Sectors 85 and 86 with an open-source pipeline; 6,657 were processed. A Box Least Squares search with analytic vetoes and a single-event detector produced 35 periodic and 19 single-transit crossings on 53 stars. Scripted rules (including a combined ${\rm SNR} \ge 7.1$) and three manual overrides classify them as 28 false alarms, 4 eclipsing binaries, 2 nearby eclipsing binaries, 11 gap-edge events, 5 noise events, 2 asteroid crossings (one confirmed in pixel data), 1 background artifact, and 1 planet candidate. With all sectors included, two of the 28 false alarms exceed 7.1: one is a nearby eclipsing binary and one (${\rm SNR} = 8.9$) is unresolved. Injections on 323 stars show that 41.3% of 1,292 periodic signals pass the search, the vetoes, and an injected-depth stand-in for the SNR cut, and 27.0% of 619 single transits pass detection, vetoes, and the gap-edge rule. Multi-day data gaps lower the BLS recovery of strong signals with only two or three transits to 40.2%. The candidate, TIC 65575657, is a $T = 10.69$ K dwarf at 102 pc with six transits in Sectors 18 and 86: $P = 5.1878696 \pm 0.0000096$ d, depth $2141^{+109}_{-101}$ ppm, and $R_p = 3.67^{+0.41}_{-0.39} R_\oplus$. Pixel-response-function fits to difference images prefer the target over the $10.7''$ neighbor TIC 65575661 by a nominal $\Delta\chi^2 = 18.6$. TRICERATOPS gives ${\rm FPP} = 0.028 \pm 0.003$ and ${\rm NFPP} = 0.0088 \pm 0.0006$; both exceed the validation limits, so the signal remains a candidate. Validation needs ground photometry of TIC 65575661 and a contrast curve. The signal had been publicly listed in 2026 October (eumemic 2026; Molina 2026); our detection is an independent blind recovery.

## Trans-Neptunian Objects in Crowded Galactic Bulge Images: a Shift-and-Stack Search of Archival DECam Time-Domain Data

https://arxiv.org/abs/2612.47732 | cross | astro-ph.EP, astro-ph.IM

Authors: S. Zahabi, Z. Potvin, M. Potvin

Abstract: We report a blind shift-and-stack search for trans-Neptunian objects (TNOs) in archival Dark Energy Camera images of a crowded Galactic bulge field at Galactic latitude -7.9 deg and ecliptic latitude -5 deg. The images, from the MISHAPS program, include about 80 r-band exposures of 150 s per night on eight nights in 2021 July and six nights in 2021 August. The pipeline subtracts templates built from other nights, stacks each night's difference images along about 940 trial motions for objects at 20 to 150 au, links nightly detections into orbits, and sets each chip's threshold from null searches along motions that no TNO follows. Planted objects give a median 50% completeness magnitude of r = 25.3 per chip in 2021 July. A first search of 28 of the 62 CCDs finds ten objects at r = 22.6 to 25.2; seven of them, at 31 to 47 au, are detected in both months. An extended search of 61 CCDs in 2021 July and 61 CCDs in 2023 adds 17 objects, six of them confirmed. A second search of 58 of the July CCDs, with a finer star subtraction that reaches a median 0.22 mag deeper, adds nine objects. One of these, found by hand below the automatic threshold, is recovered on four August nights. In total, 14 objects are confirmed with positions in two observing runs, and 22 remain candidates from a single run. Positions of 35 numbered asteroids measured the same way agree with JPL ephemerides to 0.091 arcsec rms. All arcs are one month or shorter, so the orbits remain open. The search of one CCD takes about 30 minutes on one consumer GPU. Archival bulge time-domain surveys can yield faint TNOs, and this search tests on the ground the TNO science planned for the Roman Galactic Bulge Time Domain Survey.

## Dating Kerala Inscriptions with Kerala Astronomy: A Parahita Computation

https://arxiv.org/abs/2612.48957 | cross | math.HO, astro-ph.IM, physics.hist-ph

Authors: Thomas Mathew (St. Stephen's College, Uzhavoor, India), Byju Mathew (B. C. M. College, Kottayam, India), Sivaranjan K. H. (St. Stephen's College, Uzhavoor, India), Ananthu S. (St. Stephen's College, Uzhavoor, India)

Abstract: Many historical records from Kerala mention dates in astronomical terms: the solar month and day, the weekday, the nakshatra, the tithi or the sign of Jupiter, often with an era year. The published dates sometimes differ by decades or even centuries. We use Parahita, a traditional system of Kerala astronomy, with our two open tools, the Python library jyotirganita and the Kerala Historical Ephemeris, to date records from their era and astronomical details. We study 128 entries from two compilations, Kerala Charithrathinte Adisthana Rekhakal and South Indian Inscriptions, vol. XLIII. Some records are dated to a single day, and some have several possible dates or dates that depend on the reading. Most of the remaining records state no usable year, and their details fit many dates, so astronomy alone cannot determine a single date. We also examined four published dates for the first day of the Kollam era and find that they can be attributed to differences in two conventions. The year is 824 or 825 CE, depending on whether the era's first year is counted as 0 or 1, and the day is 25 July or 25 August, depending on whether the year began with Chingam or Kanni. To our knowledge, this is the first systematic study of these records using the Parahita method. This work introduces an open and reproducible way to date such records using astronomy, alongside textual and historical evidence.

## LightCurve-aware Atmospheric Retrieval (LiCAR) I. Test on JWST NIRSpec observations of WASP-39b

https://arxiv.org/abs/2612.48964 | cross | astro-ph.EP, astro-ph.IM

Authors: D. Srivastava, A. Niedzielski, Q. Changeat

Abstract: Usually, exoplanet atmospheric retrievals fit a transmission spectrum, which is reduced from the lightcurves channel by channel, with independent depth uncertainties. Such a reduction hides the effect of systematics shared between channels in James Webb Space Telescope data. We present LightCurve-aware Atmospheric Retrieval (LiCAR), which fits an atmospheric model directly to the spectroscopic lightcurves. LiCAR samples the atmosphere together with the transit times, depth offsets, and instrumental trends, along with a suitable model of the shared noise. We tested the retrieved uncertainties on simulated Near Infrared Spectrograph (NIRSpec) G395H lightcurves with known shared noise, and applied LiCAR and a traditional two-step analysis to NIRSpec G395H, PRISM, and G140H transits of WASP-39b. When the noise covariance is known, traditional fitting of the spectrum or of the lightcurves with LiCAR constrains the atmosphere equally well. When shared noise is treated as independent, both approaches underestimate their uncertainties, but the two-step analysis more severely, and this cannot be discerned from the fit to the spectrum. A common-mode template or a Gaussian process with the same amplitude in every channel does not correct for this shared noise, but one whose amplitude is learned for each channel brings the uncertainties close to the correct values. From the G395H data alone, LiCAR finds the same atmosphere for every noise treatment, whereas the two-step analysis also allows a second solution, looking almost the same in the spectrum, with about a hundred times less water. Adding the G140H and PRISM data removes the second solution, and both analyses agree. LiCAR helps to show that fitting the lightcurves directly matters most when the noise is shared between channels and the spectrum alone allows more than one solution of the atmosphere.

## From Orbits to Observations: Predicting Planet Positions for Roman Coronagraph Reflected Light Imaging Using Gaia DR4 Astrometry

https://arxiv.org/abs/2612.49139 | cross | astro-ph.EP, astro-ph.IM

Authors: Clarissa R. Do \'O, Amanda Chavez, Ellis Bogat, \'Oscar Carri\'on-Gonz\'alez, Sarah Blunt, Alexander Venner, Jingwen Zhang, Vanessa P. Bailey, Schuyler G. Wolff, William Thompson, et al. (34 authors)

Abstract: Planning reflected light imaging with the Coronagraph Instrument aboard the Nancy Grace Roman Space Telescope requires predicting when exoplanets will be bright enough to detect and within the instrument's working angles. Here we forecast Band 1 (575 nm, 10% bandwidth) observing opportunities for 14 radial velocity (RV) planets over 18 months using reflected light atmospheric models and the Roman Coronagraph exposure time calculator. These forecasts helped the Roman Coronagraph Community Participation Program identify $\epsilon$ Eridani b, $\upsilon$ Andromedae d, and 14 Herculis b as first semester targets. We compare the original RV-only fits with joint fits incorporating Gaia Data Release 4 astrometry, which constrains orbital inclinations and longitudes of the ascending nodes for the targets. The joint fits yield inclinations of $31\pm3^\circ$, ${102^{+7}_{-8}}^\circ$, and $137.7\pm0.4^\circ$, respectively. On 2027 January 1, the addition of Gaia DR4 data reduces the 95% credible sky areas by factors of approximately 31, 8.5, and 960 relative to the RV-only fits. For $\epsilon$ Eridani b, the median projected separation of $1.011^{+0.050}_{-0.049}$ arcsec lies just beyond the adopted wide-field outer working angle of $0.994$ arcsec, with 36% of the posterior draws within the working angles. The median separations of $\upsilon$ Andromedae d and 14 Herculis b are 160 and 163 mas, just 4 and 8 mas beyond the narrow-field inner working angle of 155.6 mas. Both medians fall inside that limit by February 11, favoring early observations of these targets. A second observation opportunity opens for $\upsilon$ Andromedae d in January 2028, when its median separation reaches 169 mas.

## Predictions and Constraints for the First Roman Coronagraph Target Planets in Reflected-Light: Implications for Detections and Non-Detections

https://arxiv.org/abs/2612.49142 | cross | astro-ph.EP, astro-ph.IM

Authors: Isabela G. Huckabee, Dmitry Savransky, Nikole K. Lewis, Sarah E. Moran, Mark S. Marley, Samantha N. Hasler, Aneesh Baburaj, Bruce Macintosh, Brianna Lacy, \'Oscar Carri\'on-Gonz\'alez, et al. (20 authors)

Abstract: The Nancy Grace Roman Space Telescope Coronagraph Instrument aims to image the first mature giant exoplanets in reflected light. First semester operations include observations of the planets $\epsilon$ Eri b, $\upsilon$ And d, and 14 Her b, which have been confirmed with radial velocity but whose atmospheric compositions are unknown. We model their reflected-light spectra with the radiative transfer code PICASO for a range of intrinsic temperatures, sedimentation efficiencies, and masses. We compare the predicted Roman Coronagraph Band 1 (0.575 $\mu$m) planet--star flux contrasts with conservative and optimistic performance predictions of the instrument. We find water clouds substantially improve detectability, and models with water clouds are 2-4$\times$ brighter than clear models. $\epsilon$ Eri b is the most favorable target: several cloudy scenarios exceed the predicted conservative contrast limit, and even a cloud-free scenario exceeds the predicted optimistic contrast limit. No modeled scenario for $\upsilon$ And d or 14 Her b exceeds the conservative limit, and only a subset of cloudy scenarios exceed the optimistic limits. Regardless of planet brightness, detection is not guaranteed because the planets may fall outside the Coronagraph's field of view, and the true on-sky performance of the instrument is still unknown. At the optimistic contrast limit, a non-detection of $\epsilon$ Eri b would suggest a high intrinsic temperature, an absence of water clouds, or deep compact clouds, whereas for the other two planets it would disfavor some water cloud scenarios, with no constraint on their modeled atmospheres at the conservative limit.

# Cross-lists stored in other files of this day

- 2612.47212 in astro-ph.CO.md: Self-Supervised Contrastive Learning of DESI Quasar Spectra
- 2612.47886 in astro-ph.GA.md: GLEAM: A Fast Gaia-oriented C-based Software Package for Multi-observable Keplerian Orbit Fitting
- 2612.48066 in astro-ph.HE.md: Gamma-ray astrophysics from space
- 2612.48505 in astro-ph.SR.md: New Analysis of the Guest Star 185 CE: (Super)nova or Comet?
- 2612.48790 in astro-ph.GA.md: Heuristics Written by Language Models Rival Foundation Models for Galaxy Morphology
- 2612.48853 in astro-ph.CO.md: PTA-informed predictions of new physics at higher frequencies
- 2612.48934 in astro-ph.HE.md: Polarized Black Hole Movies with Tunable Temporal Accuracy
- 2612.48962 in astro-ph.SR.md: An Archival ALMA Search for Narrowband Radio Signals from Stars within 40pc
- 2612.49112 in astro-ph.HE.md: Soft X-ray Spectra of the Supernova Remnant Cassiopeia A with the Micro-X Sounding Rocket
