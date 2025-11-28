# Laser-Induced Plasma Effects on Dynamic Refractive Index

## Table of Contents

- [Laser-Induced Plasma Effects on Dynamic Refractive Index](#laser-induced-plasma-effects-on-dynamic-refractive-index)
- [Background: Fundamental Physics of Plasma Refractive Index](#background-fundamental-physics-of-plasma-refractive-index)
- [Physical Mechanisms of Refractive Index Changes](#physical-mechanisms-of-refractive-index-changes)
- [Mathematical Models and Key Equations](#mathematical-models-and-key-equations)
- [Temporal Dynamics and Multi-Scale Evolution](#temporal-dynamics-and-multi-scale-evolution)
- [Measurement Techniques and Applications](#measurement-techniques-and-applications)
  - [Plasma Diagnostics Applications ](#plasma-diagnostics-applications-)
  - [Material Processing and Fabrication](#material-processing-and-fabrication)
  - [Advanced Characterization Methods](#advanced-characterization-methods)
- [Specific Material Systems and Phenomena](#specific-material-systems-and-phenomena)
- [Bibliography](#bibliography)

**id:** `6fe15323-314a-4c13-9e8c-43806ee65dc3` | **type:** `REPORT`

**Query / Prompt:**

> Laser induced plasma and Dynamic Refractive Index

_Generated: 2025-11-28T13:30:05.033433+00:00 UTC_

## Background: Fundamental Physics of Plasma Refractive Index

><div style="text-align: justify"> The refractive index of plasma depends on the ratio of plasma frequency to laser frequency, with relativistic effects and density variations creating spatial gradients that can focus or guide laser beams. These refractive index changes form the basis for plasma-based optical elements like waveguides and focusing structures. (6 sources)
</div>

<div style="text-align: justify"> The refractive index of plasma provides the fundamental mechanism through which intense laser pulses interact with and modify plasma optical properties. The basic expression for plasma refractive index is given by η = (1 - ωp²/ω₀²)^(1/2), where ωp is the plasma frequency and ω₀ is the driving laser frequency (Ibbotson et al., 2010)</Paper> (Kaluza et al., 2008)</Paper>. This relationship shows that the refractive index decreases as plasma density increases, since the plasma frequency ωp = (nee²/ε₀me)^(1/2) depends directly on electron density ne (Kaluza et al., 2008)</Paper>.

When intense laser pulses propagate through plasma, relativistic effects become important and modify the basic refractive index expression. The relativistic correction introduces the Lorentz factor γ, giving η(r) = (1 - ne²e²/(γ(r)meε₀ω²))^(1/2), where γ varies spatially due to the laser intensity profile (Hooker, 2013)</Paper>. For laser beams with Gaussian intensity profiles peaked on axis, this relativistic variation creates a transverse refractive index profile that is also peaked on axis, naturally forming a focusing structure similar to gradient-index optical fibers (Ibbotson et al., 2010)</Paper> (Hooker, 2013)</Paper>.

The spatial variation of the refractive index can arise from multiple physical mechanisms beyond relativistic effects. Plasma channels with lower density on axis create axially peaked refractive index profiles that provide laser guiding (Hooker, 2013)</Paper>. Additionally, steep local refractive index variations can occur due to plasma depletion and buildup, as well as varying degrees of relativistic electron heating (King et al., 2023)</Paper> (Frazer et al., 2020)</Paper>. The complete description of the refractive index profile includes contributions from preformed plasma channels, plasma wave effects, and relativistic laser guiding, where the focusing strength scales with the normalized laser amplitude a² (Cros, 2017)</Paper>.
</div>

**Citations in this section:**

- T. Ibbotson, N. Bourgeois, T. P. Rowlands-Rees, L. S. Caballero, S. Bajlekov, P. A. Walker, S. Kneip, S. Mangles, S. Nagel, C. Palmer, N. Delerue, G. Doucas, D. Urner, O. Chekhlov, R. Clarke, E. Divall, K. Ertel, P. Foster, S. Hawkes, C. Hooker, B. Parry, P. Rajeev, M. Streeter, S. Hooker. **Investigation of the role of plasma channels as waveguides for laser-wakefield accelerators**, 2010 (corpusId: 119485411)
- M. Kaluza, M. Santala, J. Schreiber, G. Tsakiris, K. Witte. **Time-sequence imaging of relativistic laser–plasma interactions using a novel two-color probe pulse**, 2008 (corpusId: 122727659)
- S. Hooker. **Developments in laser-driven plasma accelerators**, 2013 (corpusId: 118490534)
- M. King, R. Wilson, E. F. J. Bacon, E. J. Dolier, T. P. Frazer, J. Goodman, R. Gray, P. McKenna. **Perspectives on laser-plasma physics in the relativistic transparency regime**, 2023 (corpusId: 259169966)
- T. P. Frazer, R. Wilson, M. King, N. M. H. Butler, David Carroll, M. Duff, A. Higginson, J. Jarrett, Z. Davidson, C. Armstrong, Huiya Liu, D. Neely, R. Gray, Paul McKenna. **Enhanced laser intensity and ion acceleration due to self-focusing in relativistically transparent ultrathin targets**, 2020 (corpusId: 225311509)
- B. Cros. **Laser-driven Plasma Wakefield: Propagation Effects**, 2017 (corpusId: 55682760)

## Physical Mechanisms of Refractive Index Changes

><div style="text-align: justify"> Refractive index changes in laser-induced plasma arise from competing effects: Kerr nonlinearity creates positive changes that focus the beam, while plasma formation produces negative changes that defocus it. Additional mechanisms include structural rearrangement, thermal effects, shock waves, and absorption changes through defect creation. (8 sources)
</div>

<div style="text-align: justify"> The dynamic refractive index changes in laser-induced plasma result from a complex interplay of multiple competing physical mechanisms operating on different timescales. The primary mechanism driving filamentation is the balance between self-focusing and plasma defocusing effects. Self-focusing stems from the Kerr effect, which manifests as a positive refractive index change that acts like a focusing lens, converging the beam and maximizing optical intensity at the central focus (Qin et al., 2024)</Paper>. However, when the optical intensity reaches the ionization threshold, plasma formation creates free electrons that contribute a negative refractive index change, preventing further self-focusing and creating a defocusing effect (Hughes, 2007)</Paper> (Rosenthal et al., 2014)</Paper>. This dynamic competition between positive Kerr-induced changes and negative plasma-induced changes collectively shapes the phenomenon of filamentation (Qin et al., 2024)</Paper>.

Beyond the fundamental plasma effects, several additional mechanisms contribute to refractive index modifications in different material systems. In transparent solids, ultrafast laser-induced refractive index changes involve physical rearrangement of the structural network, with densification induced by fast temperature changes and plasma shock waves having significant impact on the final refractive index change (Lapointe et al., 2020)</Paper> (Sakakura et al., 2007)</Paper>. The laser energy transfer process begins with strong-field nonlinear ionization creating electron-hole plasma, followed by energy transfer to free carriers through inverse Bremsstrahlung and subsequent transfer to the material matrix through collisional processes, ultimately leading to local temperature elevation and material rearrangement (D</Paper>.

The refractive index changes can manifest as either positive (Type I) or negative (Type II) modifications depending on the underlying physical processes. Positive changes result from structural densification and glass matrix restructuring initiated by two-photon electronic excitation (D</Paper> (D</Paper>. Negative changes are associated with photo-expansion, hydrodynamic evolution from plasma generation, and material rarefaction (D</Paper>. An important additional mechanism involves changes in the absorption spectrum through the Kramers-Kronig relations, where increased absorption due to photoinduced defects such as color centers leads to corresponding variations in the refractive index (Lapointe et al., 2020)</Paper>.

The temporal evolution of these refractive index changes can be extremely rapid, with femtosecond laser-induced phase transitions achieving refractive index contrasts of approximately 100% or more within tens of femtoseconds (Huang et al., 2025)</Paper>. This substantial contrast is determined by plasma dispersion and can be tuned by varying the plasma density, with the time-dependent plasma frequency governing the dispersive behavior of the refractive index during the laser pulse duration (Huang et al., 2025)</Paper>.
</div>

**Citations in this section:**

- Muyang Qin, Xinjing Zhao, Hanyue Fan, Ruizhe Leng, Yanhao Yu, Aiwu Li, Bingrong Gao. **Ultrafast Laser Processing for High-Aspect-Ratio Structures**, 2024 (corpusId: 272339825)
- M. Hughes. **Modified chalcogenide glasses for optical device applications**, 2007 (corpusId: 118586695)
- E. Rosenthal, J. Palastro, N. Jhajj, S. Zahedpour, J. Wahlstrand, H. Milchberg. **Sensitivity of propagation and energy deposition in femtosecond filamentation to the nonlinear refractive index**, 2014 (corpusId: 14343237)
- J. Lapointe, J. Bérubé, Y. Ledemi, Albert Dupont, V. Fortin, Y. Messaddeq, R. Vallée. **Nonlinear increase, invisibility, and sign inversion of a localized fs-laser-induced refractive index change in crystals and glasses**, 2020 (corpusId: 216642364)
- M. Sakakura, Masahide Terazima, Y. Shimotsuma, K. Miura, K. Hirao. **Observation of pressure wave generated by focusing a femtosecond laser pulse inside a glass.**, 2007 (corpusId: 30155833)
- C. D’Amico, G. Martin, J. Troles, G. Cheng, R. Stoian. **Multiscale Laser Written Photonic Structures in Bulk Chalcogenide Glasses for Infrared Light Transport and Extraction**, 2021 (corpusId: 236304263)
- C. D’Amico, C. Caillaud, P. Velpula, M. Bhuyan, Madhura Somayaji, J. Colombier, J. Troles, L. Calvez, V. Nazabal, A. Boukenter, R. Stoian. **Ultrafast laser-induced refractive index changes in Ge_15As_15S_70 chalcogenide glass**, 2016 (corpusId: 123966997)
- Yindong Huang, Bin Zhou, Aijun Xuan, Mingxin Gao, J. Lou, X. Qu, Zengxiu Zhao, Ce Shang, Xuchen Wang, Chao Chang, V. Asadchy. **Terahertz frequency conversion at plasma-induced time boundary**, 2025 (corpusId: 280322989)

## Mathematical Models and Key Equations

><div style="text-align: justify"> The mathematical description of plasma refractive index involves several key models: the basic plasma dispersion relation, relativistic corrections using the Lorentz factor, the Drude model for free carriers, and combined equations accounting for both Kerr nonlinearity and plasma effects. These equations form the foundation for predicting and controlling laser-plasma interactions. (9 sources)
</div>

<div style="text-align: justify"> The fundamental equation for plasma refractive index is the dispersion relation η = (1 - ωp²/ω₀²)^(1/2), where ωp is the plasma frequency and ω₀ is the driving laser frequency (Ibbotson et al., 2010)</Paper>. The plasma frequency itself is defined as ωp = (nee²/ε₀me)^(1/2), where ne is the electron density, e is the electron charge, ε₀ is the vacuum permittivity, and me is the electron mass (Kaluza et al., 2008)</Paper>. This can also be expressed in terms of critical density as η = (1 - ne/ncr)^(1/2), where ncr = ε₀meωL²/e² is the critical density for laser propagation (Kaluza et al., 2008)</Paper>.

For high-intensity laser interactions, relativistic effects modify the basic refractive index expression to η(r) = (1 - ne²e²/(γ(r)meε₀ω²))^(1/2), where γ(r) is the spatially-varying Lorentz factor (Hooker, 2013)</Paper> (Ibbotson et al., 2010)</Paper>. This relativistic correction accounts for the intensity-dependent nature of the refractive index in strong electromagnetic fields.

The Drude model provides a comprehensive framework for describing optical properties of laser-induced plasma through the complex permittivity ε̃ = ε₁₀ - ωpl²/(ω² + iωγ), where ε₁₀ describes bound electron contributions, ωpl is the plasma frequency, and γ is the collision frequency (Sarpe et al., 2012)</Paper>. The complex refractive index is then ñ = ε̃^(1/2) (D</Paper>. For electron-hole plasma, the dielectric constant can be calculated using ε* from the Drude model, with the refractive index expressed as ne-h = √ε* (Feng et al., 2021)</Paper>.

Combined models account for both nonlinear optical effects and plasma formation through temporal refractive index changes Δn(ξ) = n₂I(ξ) - (e²/2ε₀mec)∫ρ(ξ')dξ', where the first term represents the Kerr effect and the second term accounts for free carrier plasma effects (Gong et al., 2021)</Paper> (Gong et al._1, 2021)</Paper>. Plasma formation itself is described by multiphoton ionization equations that specify generated plasma density under consideration of free electron recombination (Gao et al., 2021)</Paper>.
</div>

**Table**

| Paper | Plasma Generation Mechanism | Refractive Index Modeling | Laser Parameters And Characteristics | Application Or Phenomenon Studied | Material/Medium Of Interaction | Observed Plasma/Refractive Index Effect |
| --- | --- | --- | --- | --- | --- | --- |
| Investigation of the role of plasma channels as waveguides for laser-wakefield accelerators | Self-focusing and channel-assisted guiding | Theory of self-focusing and self-guiding | 30 TW input laser power | Laser-wakefield acceleration, self-focusing, and self-guiding | Plasma channels, gas-jet, or cell | Self-focusing, self-guiding, channel-assisted guiding |
| Real-time observation of transient electron density in water irradiated with tailored femtosecond laser pulses | Multiphoton and avalanche ionization | generic rate equation | femtosecond, bandwidth-limited, temporally asymmetric, shaped pulses | Ionization mechanisms in water | water | Dynamics of free-electron plasma |
| Femtosecond-Laser-Ablation Dynamics in Silicon Revealed by Transient Reflectivity Change | Multiphoton ionization and avalanche ionization create plasma at high fluences. | Drude model, integrated with the Two-Temperature Model, using a temperature-dependent refractive index. | The laser used had a central wavelength of 1030 nm, a temporal width of 300 fs, a repetition rate of 2 MHz, and a maximum pulse energy of 40 µJ. | Femtosecond laser-induced ablation and excitation dynamics in monocrystalline silicon, involving electron-hole plasma. | Monocrystalline silicon (Si). | Reflectivity increased to a temporary stable state. |
| Intensity-dependent self-induced dual-color laser phase modulation and its effect on terahertz generation | dual-color laser filamentation | Intensity-induced refractive index change | dual-color laser; infrared pump energy | THz generation in dual-color laser filament | Gases, air | Intensity-induced refractive index change causes linear phase shift |
| Intensity-dependent self-induced dual-color laser phase modulation and its effect on terahertz generation | dual-color laser filamentation | Intensity-induced refractive index change | Dual-color laser; infrared pump energy | THz generation | Gases, air | Intensity-induced refractive index change shifts optimum phase |
| Generation of annular femtosecond few-cycle pulses by self-compression and spatial filtering in solid thin plates. | Multiphoton ionization, collision ionization, and avalanche ionization create plasma, influenced by laser intensity, pulse energy, and plate positions. | Plasma-induced refractive index change is proportional to plasma density, calculated via multiphoton-ionization and Keldysh's rate. | 40 fs, 790-800 nm, 0.5-0.8 mJ pulses generated annular few-cycle pulses (5.0-8.8 fs). | Self-compression and few-cycle pulse generation using plasma-induced negative dispersion. | Solid thin plates, specifically fused silica plates. | Plasma-induced negative dispersion leads to pulse self-compression and annular beam formation. |

**Citations in this section:**

- T. Ibbotson, N. Bourgeois, T. P. Rowlands-Rees, L. S. Caballero, S. Bajlekov, P. A. Walker, S. Kneip, S. Mangles, S. Nagel, C. Palmer, N. Delerue, G. Doucas, D. Urner, O. Chekhlov, R. Clarke, E. Divall, K. Ertel, P. Foster, S. Hawkes, C. Hooker, B. Parry, P. Rajeev, M. Streeter, S. Hooker. **Investigation of the role of plasma channels as waveguides for laser-wakefield accelerators**, 2010 (corpusId: 119485411)
- M. Kaluza, M. Santala, J. Schreiber, G. Tsakiris, K. Witte. **Time-sequence imaging of relativistic laser–plasma interactions using a novel two-color probe pulse**, 2008 (corpusId: 122727659)
- S. Hooker. **Developments in laser-driven plasma accelerators**, 2013 (corpusId: 118490534)
- C. Sarpe, J. Köhler, T. Winkler, M. Wollenhaupt, T. Baumert. **Real-time observation of transient electron density in water irradiated with tailored femtosecond laser pulses**, 2012 (corpusId: 55311290)
- Jean-Luc D'eziel, Joey Dumont, D. Gagnon, Louis J. Dub'e, S. Messaddeq, Y. Messaddeq. **Constructive feedback for the growth of laser‐induced periodic surface structures**, 2015 (corpusId: 92974646)
- T. Feng, Gong Chen, Hainian Han, J. Qiao. **Femtosecond-Laser-Ablation Dynamics in Silicon Revealed by Transient Reflectivity Change**, 2021 (corpusId: 245491495)
- C. Gong, I. Kawayama, H. Murakami, T. Teramoto, M. Tonouchi. **Intensity-dependent self-induced dual-color laser phase modulation and its effect on terahertz generation**, 2021 (corpusId: 231590438)
- C. Gong, I. Kawayama, H. Murakami, T. Teramoto, M. Tonouchi. **Intensity-dependent self-induced dual-color laser phase modulation and its effect on terahertz generation**, 2021 (corpusId: 257043983)
- Yitan Gao, Yabei Su, Siyuan Xu, Xiaoxian Zhu, K. Zhao, S. Fang, Jiangfeng Zhu, Zhiyi Wei. **Generation of annular femtosecond few-cycle pulses by self-compression and spatial filtering in solid thin plates.**, 2021 (corpusId: 238423537)

## Temporal Dynamics and Multi-Scale Evolution

><div style="text-align: justify"> Laser-induced plasma refractive index changes evolve across multiple timescales, from femtosecond ionization creating 100% refractive index contrasts to microsecond thermal effects. The dynamics involve fast electron density decay, hydrodynamic expansion, shock wave propagation, and thermal cooling, each contributing different mechanisms to the overall refractive index evolution. (7 sources)
</div>

<div style="text-align: justify"> The temporal evolution of refractive index changes in laser-induced plasma spans an enormous range of timescales, from sub-femtosecond ionization events to millisecond thermal relaxation processes. The fastest changes occur during the laser pulse itself, where femtosecond laser-induced phase transitions from neutral gas to plasma achieve refractive index contrasts of approximately 100% or more within tens of femtoseconds (Huang et al., 2025)</Paper>. During this initial phase, ionization onset occurs at approximately -20 fs, and after t = 40 fs, the ionization probability saturates and the electron density becomes time-independent (Huang et al., 2025)</Paper>.

The early post-pulse dynamics are dominated by plasma decay processes, where the fast temporal evolution of the refractive index is explained by the exponential decay of the electron density (Pokharel et al., 2025)</Paper>. Over the first few nanoseconds, the response is dominated by the presence of free electrons and their recombination with ions (Trabold et al., 2019)</Paper>. The time-dependent plasma frequency governs this evolution through ωp(t) = ρe(t)e²/ε₀me, which directly affects the dispersive behavior of the refractive index (Huang et al., 2025)</Paper>.

Following the initial plasma dynamics, hydrodynamic effects dominate the intermediate timescales. These effects last a few tens of nanoseconds and involve the generation and propagation of shock waves, thermal expansion, and cavitation bubble formation (Trabold et al., 2019)</Paper> (Hayasaki et al., 2011)</Paper>. Interferometric observations reveal that phase changes during this period indicate refractive index modifications caused by high-density plasma, high-pressure shock waves, densification, and thermal expansion (Hayasaki et al., 2011)</Paper>.

On longer timescales, thermal effects become the dominant mechanism governing refractive index changes. The gas finally thermalizes on a microsecond to millisecond timescale (Trabold et al., 2019)</Paper>. For nanosecond pulse lasers, while the photoacoustic signal generation occurs within nanoseconds, the thermal cooling time reaches microsecond to millisecond scales, causing corresponding refractive index changes that persist over these extended periods (Xia et al., 2022)</Paper>. The refractive index change caused by heat cannot be ignored in the range of the pulse laser spot area, and different amounts of incident pulse energy excite different heat, pressure, and photoacoustic signals, resulting in correspondingly different refractive index changes (Xia et al., 2022)</Paper>.

This multi-scale temporal evolution creates complex dynamics where pondermotive forces from high-intensity laser fields make the actual processes more dynamical than static plasma models predict (Homma et al., 2011)</Paper>. The spatial and temporal evolution of dielectric properties can be measured through time-resolved absorption and phase-shift measurements, providing detailed information about plasma relaxation processes (Jurgens et al., 2024)</Paper>.
</div>

**Citations in this section:**

- Yindong Huang, Bin Zhou, Aijun Xuan, Mingxin Gao, J. Lou, X. Qu, Zengxiu Zhao, Ce Shang, Xuchen Wang, Chao Chang, V. Asadchy. **Terahertz frequency conversion at plasma-induced time boundary**, 2025 (corpusId: 280322989)
- S. Pokharel, Richard Miles, A. Tropina. **Refractive index modification and plasma characteristics of a femtosecond laser-induced filament in nitrogen**, 2025 (corpusId: 276308907)
- B. M. Trabold, M. Suresh, J. R. Koehler, M. Frosz, F. Tani, P. Russell. **Spatio-temporal measurement of ionization-induced modal index changes in gas-filled PCF by prism-assisted side-coupling.**, 2019 (corpusId: 155283879)
- Y. Hayasaki, M. Isaka, A. Takita, S. Juodkazis. **Time-resolved interferometry of femtosecond-laser-induced processes under tight focusing and close-to-optical breakdown inside borosilicate glass.**, 2011 (corpusId: 19325899)
- Zhiying Xia, Bin Ni, Ruijie Hou, Yang Zhang, L. Hou, J. Hou, J. Marsh, Xuefeng Liu, Jichuan Xiong. **Temporal Evolution of Refractive Index Induced by Short Laser Pulses Accounting for Both Photoacoustic and Photothermal Effects**, 2022 (corpusId: 249945089)
- K. Homma, D. Habs, T. Tajima. **Probing vacuum birefringence by phase-contrast Fourier imaging under fields of high-intensity lasers**, 2011 (corpusId: 119306163)
- Peter Jürgens, Clara L. Garcia, Peter Balling, T. Fennel, A. Mermillod-Blondin. **Diagnostics of fs Laser‐Induced Plasmas in Solid Dielectrics**, 2024 (corpusId: 269883115)

## Measurement Techniques and Applications

><div style="text-align: justify"> Multiple interferometric and optical techniques measure plasma refractive index changes, including multi-wavelength interferometry, shadowgraphy, and time-resolved methods. Applications span from waveguide fabrication and laser ablation monitoring to plasma diagnostics and material processing control. (9 sources)
</div>

<div style="text-align: justify"> ### Interferometric Methods

- **Multi-wavelength interferometry** - Uses different wavelengths to separate electron, ion, and atomic contributions to refractive index changes, with characteristic electron concentrations measurable at different wavelengths (2.4×10¹⁸ cm⁻³ at 405 nm vs 4.5×10¹⁷ cm⁻³ at 671 nm) (Loktionov et al., 2018)</Paper>

- **Phase-shift measurement** - Calculates optical path differences from plasma-induced refractive index changes, where negative values confirm interaction with free electrons rather than neutral gas effects (Donadello et al., 2020)</Paper>

- **Time-resolved quantitative shadowgraphy** - Provides spatio-temporally resolved characterization of refractive index variations (Δn ≈ 10⁻⁴-10⁻³) induced by light-plasma filaments, sensitive enough to detect both Kerr effect and plasma contributions (Minardi et al., 2007)</Paper>

### Plasma Diagnostics Applications 

- **Electron density mapping** - Interferometry enables local refractive index analysis to determine electron number density distributions in various plasma systems (Loktionov et al., 2018)</Paper>

- **Dense plasma characterization** - Optical refractive diagnostics using synchronized pulsed lasers analyze internal structures, wave phenomena, and turbulence in z-pinches, plasma foci, and laser-produced plasmas (Soto et al., 2024)</Paper>

- **Ground state depletion monitoring** - Probing refractive index changes from reduced atomic ground state populations provides information on plasma density, with vapor contributions (δn = 10⁻⁴-10⁻³) being 3-4 orders of magnitude larger than plasma dispersion effects (Demeter et al., 2023)</Paper>

### Material Processing and Fabrication

- **Waveguide writing control** - Transient plasma distribution monitoring during laser irradiation predicts final refractive index profiles in ion-migrated waveguides, with plasma shape determining the axis of ion migration and local index increases (Fernandez et al., 2014)</Paper>

- **Laser ablation optimization** - Dynamics measurements of photoinduced plasma generation help understand femtosecond laser ablation processes and photonic crystal damage mechanisms (Tamming et al., 2022)</Paper> (Rangel-Rojo et al., 2006)</Paper>

- **Beam propagation modeling** - Simulation and analysis of plasma generation position shifts due to refractive index effects at liquid-air interfaces, accounting for container and surface refraction influences (Xue et al., 2024)</Paper>

### Advanced Characterization Methods

- **Lasing material optimization** - Understanding ground and excited state refractive indices is crucial for laser applications operating under high excitation conditions where large refractive index changes occur (Tamming et al., 2022)</Paper>

- **Multi-component analysis** - Linear combination models separate contributions from different gas species and plasma constituents (electrons, ions, atoms) in dilute gas mixtures (Donadello et al., 2020)</Paper>
</div>

**Table**

| Paper | Measurement Technique | Measured Property | Laser Type And Parameters | Medium/Material Under Study | Application/Goal | Plasma Characteristic Studied |
| --- | --- | --- | --- | --- | --- | --- |
| Application of polarization interferometry to plasma diagnostics | Two- and three-wavelength polarization interferometers | Transparent media optical properties | UV-NIR (380-900 nm) spectral range | Transparent media, plasma, birefringent objects | plasma diagnostics, measurement of transparent media optical properties | atom and electron number densities |
| Time-resolved quantification of plasma accumulation induced by multi-pulse laser ablation using self-mixing interferometry | Self-mixing interferometry (SMI) and high-speed imaging. | Plasma electron number density. | Pulsed fiber laser, 532 nm wavelength, 1.2 ns pulse duration, 50-300 kHz repetition rate. | Plasma plumes generated from stainless steel (AISI 301) and commercially pure titanium (grade 2) targets in a standard atmosphere. | Plasma concentration monitoring and control | The study focuses on plasma electron number density, accumulation, and expansion dynamics. |
| Time-resolved refractive index and absorption mapping of light-plasma filaments in water. | Time-resolved quantitative shadowgraphy with two-plane imaging was used to characterize the laser-induced plasma and refractive index changes. | Refractive index variation, transient absorption, and derived electron density. | An amplified Ti:Sapphire laser system delivering 800 nm, 100 fs pulses at a 1 kHz rate was used. | The laser-induced plasma and refractive index changes are investigated in de-ionized water. | space-time characterization of refractive index and absorption | Spatio-temporal refractive index, absorption, electron density, formation, evolution, size, and solvation effects of light-plasma filaments. |
| Development of a Miniaturized 2-Joule Pulsed Plasma Source Based on Plasma Focus Technology: Applications in Extreme Condition Materials and Nanosatellite Orientation | Shadowgraphy, using a pulsed Nd-YAG laser and a shadowgram-type optical system. | Voltage, current, current derivative, plasma dynamics, pinch length, and pinch radius. | A pulsed Nd-YAG laser with a 170-picosecond pulse duration and 532 nm wavelength was used. | Deuterium gas at pressures ranging from 1 to 20 mbar. | Material modification, nanosatellite thruster development, fusion reactor material testing, and experimental plasma physics education. | Z-pinch effect, plasma dynamics (axial, pinch, disruptions), pinch length and radius, and current sheath thickness. |
| Generation of 10-m-lengthscale plasma columns by resonant and off-resonant laser pulses | Schlieren imaging was used to probe refractive index changes and plasma column properties. | Transmitted pulse energy, transverse pulse width, plasma column core radius, and sheath layer width. | Ultra-short, ~120 fs pulses with 780 nm or 810 nm central wavelengths. | Rubidium vapor. | Creating long, homogeneous plasma columns for plasma wakefield accelerators, lightning protection, and remote sensing. | The study focuses on the plasma column's transverse width, core radius, sheath layer width, and ionization fraction. |
| Controlling plasma distributions as driving forces for ion migration during fs laser writing | in situ plasma emission microscopy | plasma distribution, refractive index distribution | 500 fs pulse duration, 500 kHz repetition rate, and 1030 nm wavelength. | La-phosphate glass samples (Kigre-QxErSpa100) doped with Er2O3 and Yb2O3. | Enabling direct control over ion-migration and index distribution for waveguide writing and other fs-laser induced ion-migration applications. | The study focuses on the plasma's 2D spatial distribution, including its size, shape, position, aspect ratio, area, filamentation, and focal shift. |

**Citations in this section:**

- E. Loktionov, V. Telekh. **Application of polarization interferometry to plasma diagnostics**, 2018 (corpusId: 126334623)
- Simone Donadello, Valentina Finazzi, A. Demir, B. Previtali. **Time-resolved quantification of plasma accumulation induced by multi-pulse laser ablation using self-mixing interferometry**, 2020 (corpusId: 220936239)
- S. Minardi, A. Gopal, M. Tatarakis, A. Couairon, G. Tamosauskas, R. Piskarskas, A. Dubietis, P. di Trapani. **Time-resolved refractive index and absorption mapping of light-plasma filaments in water.**, 2007 (corpusId: 45636791)
- L. Soto, C. Pavez, J. Pedreros, J. Jain, Jose Moreno, Patricio San Martín, Fermín Castillo, Daniel Zanelli, Luis Altamirano. **Development of a Miniaturized 2-Joule Pulsed Plasma Source Based on Plasma Focus Technology: Applications in Extreme Condition Materials and Nanosatellite Orientation**, 2024 (corpusId: 272356391)
- G. Demeter, J. Moody, M. Kedves, F. Batsch, M. Bergamaschi, V. Fedosseev, Eduardo Granados, P. Muggli, H. Panuganti, G. Z. D. Porta. **Generation of 10-m-lengthscale plasma columns by resonant and off-resonant laser pulses**, 2023 (corpusId: 256846997)
- T. Fernandez, J. Siegel, J. Hoyo, B. Sotillo, P. Fernández, J. Solís. **Controlling plasma distributions as driving forces for ion migration during fs laser writing**, 2014 (corpusId: 55513776)
- R. R. Tamming, J. Hodgkiss, Kai Chen. **Frequency domain interferometry for measuring ultrafast refractive index modulation and surface deformation**, 2022 (corpusId: 252532601)
- R. Rangel-Rojo, A. Castelo, M. Flores-Arias, C. Gómez-reino, C. López-Gascón, G. F. de la Fuente. **Refractive index modification in glass by laser backwriting ablation of metals.**, 2006 (corpusId: 45623821)
- Yuanyuan Xue, Ye Tian, Jiamin Li, M. Sui, Kezeng Pan, Shilei Zhong. **Characteristics of laser induced plasma near a flat gas-liquid interface and its effect on the performance of laser induced breakdown spectroscopy (LIBS) detection**, 2024 (corpusId: 269939431)

## Specific Material Systems and Phenomena

><div style="text-align: justify"> Different materials exhibit distinct refractive index behaviors under laser-induced plasma formation, from atmospheric gases showing self-induced birefringence and filamentation to fused silica creating high-density plasma with dramatic index changes that can bend laser trajectories. Each material system has unique characteristics that determine the magnitude and spatial distribution of refractive index modifications. (7 sources)
</div>

<div style="text-align: justify"> Atmospheric gases represent one of the most extensively studied material systems for laser-induced plasma effects, where the propagation of laser filaments is well understood as a dynamic balance between Kerr self-focusing and defocusing on laser-generated plasma (Bejot et al., 2008)</Paper> (Berge et al., 2006)</Paper> (Kasparian et al., 2008)</Paper> (Braun et al., 1995)</Paper>. In gases such as argon, nitrogen, and nitrous oxide, ultrashort laser pulses create self-induced birefringence that originates from the difference between the nonlinear refractive indices induced by the filament on the axes parallel and orthogonal to its polarization, generating refractive index changes in the 10⁻⁵ range (Bejot et al., 2008)</Paper> (Chen et al., 2007)</Paper>. These atmospheric systems enable self-channeling of ultrashort laser pulses through extended distances, with demonstrations of pulse propagation through 20 meters of air while maintaining constant pulse characteristics (Braun et al., 1995)</Paper>.

Solid transparent materials, particularly fused silica, exhibit dramatically different behavior with much larger refractive index modifications. In fused silica, femtosecond laser pulses can produce plasma densities on the order of 10¹⁹ cm⁻³, corresponding to refractive index changes as high as 0.01 (Wang et al., 2015)</Paper>. These substantial refractive index gradients are sufficient to bend the propagation trajectory of femtosecond pulses, with light traveling through the plasma wedge bending toward regions of lower plasma density where the refractive index is higher (Wang et al., 2015)</Paper>. The bending effect becomes more pronounced with higher pulse energies, as stronger photoionization creates larger gradients due to enhanced asymmetry in the plasma density distribution (Wang et al., 2015)</Paper>.

Preformed plasma systems present another distinct category where radial density gradients create lens-like effects that lead to refraction of femtosecond pulses, with the deflection angle determined by the radial change in refractive index according to the Drude model relationship between refractive index and electron density (Ivanov et al., 2023)</Paper>. In these systems, additional modulation of the local refractive index occurs through field ionization and ponderomotive action during relativistic laser pulse propagation, contributing to plasma channel formation (Ivanov et al., 2023)</Paper>.

The material-dependent nature of these effects spans several orders of magnitude in refractive index change, from 10⁻⁵ modifications in atmospheric gases to 10⁻² changes in solid dielectrics, with each system offering unique advantages for different applications ranging from atmospheric remote sensing to precision waveguide fabrication.
</div>

**Citations in this section:**

- P. Béjot, Yannick Petit, L. Bonacina, J. Kasparian, M. Moret, Jean-Pierre Wolf. **Ultrafast gaseous "half-wave plate".**, 2008 (corpusId: 20734224)
- L. Bergé, S. Skupin, R. Nuter, J. Kasparian, J. Wolf. **Ultrashort filaments of light in weakly ionized, optically transparent media**, 2006 (corpusId: 14752058)
- J. Kasparian, J. Wolf. **Physics and applications of atmospheric nonlinear optics and filamentation.**, 2008 (corpusId: 26278633)
- A. Braun, G. Korn, X. Liu, D. Du, J. Squier, G. Mourou. **Self-channeling of high-peak-power femtosecond laser pulses in air.**, 1995 (corpusId: 33984309)
- Yu-hsin Chen, S. Varma, Ilya Alexeev, H. Milchberg. **Measurement of transient nonlinear refractive index in gases using xenon supercontinuum single-shot spectral interferometry.**, 2007 (corpusId: 23657980)
- Zhaohui Wang, B. Zeng, Guihua Li, Hongqiang Xie, W. Chu, F. He, Y. Liao, Weiwei Liu, Hui Gao, Ya Cheng. **Time-resolved shadowgraphs of transient plasma induced by spatiotemporally focused femtosecond laser pulses in fused silica glass.**, 2015 (corpusId: 28238463)
- K. Ivanov, D. Gorlova, I. Tsymbalov, I. Tsygvintsev, S. Shulyapov, R. Volkov, A. B. Savel'ev. **Laser-driven pointed acceleration of electrons with preformed plasma lens**, 2023 (corpusId: 262054634)

## Bibliography

- <a name="bib-1"></a>**T. Ibbotson, N. Bourgeois, T. P. Rowlands-Rees, L. S. Caballero, S. Bajlekov, P. A. Walker, S. Kneip, S. Mangles, S. Nagel, C. Palmer, N. Delerue, G. Doucas, D. Urner, O. Chekhlov, R. Clarke, E. Divall, K. Ertel, P. Foster, S. Hawkes, C. Hooker, B. Parry, P. Rajeev, M. Streeter, S. Hooker** — _Investigation of the role of plasma channels as waveguides for laser-wakefield accelerators_ — 2010 — (corpusId: 119485411)
- <a name="bib-2"></a>**M. Kaluza, M. Santala, J. Schreiber, G. Tsakiris, K. Witte** — _Time-sequence imaging of relativistic laser–plasma interactions using a novel two-color probe pulse_ — 2008 — (corpusId: 122727659)
- <a name="bib-3"></a>**S. Hooker** — _Developments in laser-driven plasma accelerators_ — Nature Photonics — 2013 — (corpusId: 118490534)
- <a name="bib-4"></a>**M. King, R. Wilson, E. F. J. Bacon, E. J. Dolier, T. P. Frazer, J. Goodman, R. Gray, P. McKenna** — _Perspectives on laser-plasma physics in the relativistic transparency regime_ — European Physical Journal A — 2023 — (corpusId: 259169966)
- <a name="bib-5"></a>**T. P. Frazer, R. Wilson, M. King, N. M. H. Butler, David Carroll, M. Duff, A. Higginson, J. Jarrett, Z. Davidson, C. Armstrong, Huiya Liu, D. Neely, R. Gray, Paul McKenna** — _Enhanced laser intensity and ion acceleration due to self-focusing in relativistically transparent ultrathin targets_ — 2020 — (corpusId: 225311509)
- <a name="bib-6"></a>**B. Cros** — _Laser-driven Plasma Wakefield: Propagation Effects_ — 2017 — (corpusId: 55682760)
- <a name="bib-7"></a>**Muyang Qin, Xinjing Zhao, Hanyue Fan, Ruizhe Leng, Yanhao Yu, Aiwu Li, Bingrong Gao** — _Ultrafast Laser Processing for High-Aspect-Ratio Structures_ — Nanomaterials — 2024 — (corpusId: 272339825)
- <a name="bib-8"></a>**M. Hughes** — _Modified chalcogenide glasses for optical device applications_ — 2007 — (corpusId: 118586695)
- <a name="bib-9"></a>**E. Rosenthal, J. Palastro, N. Jhajj, S. Zahedpour, J. Wahlstrand, H. Milchberg** — _Sensitivity of propagation and energy deposition in femtosecond filamentation to the nonlinear refractive index_ — 2014 — (corpusId: 14343237)
- <a name="bib-10"></a>**J. Lapointe, J. Bérubé, Y. Ledemi, Albert Dupont, V. Fortin, Y. Messaddeq, R. Vallée** — _Nonlinear increase, invisibility, and sign inversion of a localized fs-laser-induced refractive index change in crystals and glasses_ — Light: Science & Applications — 2020 — (corpusId: 216642364)
- <a name="bib-11"></a>**M. Sakakura, Masahide Terazima, Y. Shimotsuma, K. Miura, K. Hirao** — _Observation of pressure wave generated by focusing a femtosecond laser pulse inside a glass._ — Optics Express — 2007 — (corpusId: 30155833)
- <a name="bib-12"></a>**C. D’Amico, G. Martin, J. Troles, G. Cheng, R. Stoian** — _Multiscale Laser Written Photonic Structures in Bulk Chalcogenide Glasses for Infrared Light Transport and Extraction_ — Photonics — 2021 — (corpusId: 236304263)
- <a name="bib-13"></a>**C. D’Amico, C. Caillaud, P. Velpula, M. Bhuyan, Madhura Somayaji, J. Colombier, J. Troles, L. Calvez, V. Nazabal, A. Boukenter, R. Stoian** — _Ultrafast laser-induced refractive index changes in Ge_15As_15S_70 chalcogenide glass_ — 2016 — (corpusId: 123966997)
- <a name="bib-14"></a>**Yindong Huang, Bin Zhou, Aijun Xuan, Mingxin Gao, J. Lou, X. Qu, Zengxiu Zhao, Ce Shang, Xuchen Wang, Chao Chang, V. Asadchy** — _Terahertz frequency conversion at plasma-induced time boundary_ — 2025 — (corpusId: 280322989)
- <a name="bib-15"></a>**C. Sarpe, J. Köhler, T. Winkler, M. Wollenhaupt, T. Baumert** — _Real-time observation of transient electron density in water irradiated with tailored femtosecond laser pulses_ — 2012 — (corpusId: 55311290)
- <a name="bib-16"></a>**Jean-Luc D'eziel, Joey Dumont, D. Gagnon, Louis J. Dub'e, S. Messaddeq, Y. Messaddeq** — _Constructive feedback for the growth of laser‐induced periodic surface structures_ — 2015 — (corpusId: 92974646)
- <a name="bib-17"></a>**T. Feng, Gong Chen, Hainian Han, J. Qiao** — _Femtosecond-Laser-Ablation Dynamics in Silicon Revealed by Transient Reflectivity Change_ — Micromachines — 2021 — (corpusId: 245491495)
- <a name="bib-18"></a>**C. Gong, I. Kawayama, H. Murakami, T. Teramoto, M. Tonouchi** — _Intensity-dependent self-induced dual-color laser phase modulation and its effect on terahertz generation_ — Scientific Reports — 2021 — (corpusId: 231590438)
- <a name="bib-19"></a>**C. Gong, I. Kawayama, H. Murakami, T. Teramoto, M. Tonouchi** — _Intensity-dependent self-induced dual-color laser phase modulation and its effect on terahertz generation_ — Scientific Reports — 2021 — (corpusId: 257043983)
- <a name="bib-20"></a>**Yitan Gao, Yabei Su, Siyuan Xu, Xiaoxian Zhu, K. Zhao, S. Fang, Jiangfeng Zhu, Zhiyi Wei** — _Generation of annular femtosecond few-cycle pulses by self-compression and spatial filtering in solid thin plates._ — Optics Express — 2021 — (corpusId: 238423537)
- <a name="bib-21"></a>**S. Pokharel, Richard Miles, A. Tropina** — _Refractive index modification and plasma characteristics of a femtosecond laser-induced filament in nitrogen_ — Journal of Physics D: Applied Physics — 2025 — (corpusId: 276308907)
- <a name="bib-22"></a>**B. M. Trabold, M. Suresh, J. R. Koehler, M. Frosz, F. Tani, P. Russell** — _Spatio-temporal measurement of ionization-induced modal index changes in gas-filled PCF by prism-assisted side-coupling._ — Optics Express — 2019 — (corpusId: 155283879)
- <a name="bib-23"></a>**Y. Hayasaki, M. Isaka, A. Takita, S. Juodkazis** — _Time-resolved interferometry of femtosecond-laser-induced processes under tight focusing and close-to-optical breakdown inside borosilicate glass._ — Optics Express — 2011 — (corpusId: 19325899)
- <a name="bib-24"></a>**Zhiying Xia, Bin Ni, Ruijie Hou, Yang Zhang, L. Hou, J. Hou, J. Marsh, Xuefeng Liu, Jichuan Xiong** — _Temporal Evolution of Refractive Index Induced by Short Laser Pulses Accounting for Both Photoacoustic and Photothermal Effects_ — Applied Sciences — 2022 — (corpusId: 249945089)
- <a name="bib-25"></a>**K. Homma, D. Habs, T. Tajima** — _Probing vacuum birefringence by phase-contrast Fourier imaging under fields of high-intensity lasers_ — 2011 — (corpusId: 119306163)
- <a name="bib-26"></a>**Peter Jürgens, Clara L. Garcia, Peter Balling, T. Fennel, A. Mermillod-Blondin** — _Diagnostics of fs Laser‐Induced Plasmas in Solid Dielectrics_ — Laser &amp; Photonics Reviews — 2024 — (corpusId: 269883115)
- <a name="bib-27"></a>**E. Loktionov, V. Telekh** — _Application of polarization interferometry to plasma diagnostics_ — 2018 — (corpusId: 126334623)
- <a name="bib-28"></a>**Simone Donadello, Valentina Finazzi, A. Demir, B. Previtali** — _Time-resolved quantification of plasma accumulation induced by multi-pulse laser ablation using self-mixing interferometry_ — Journal of Physics D: Applied Physics — 2020 — (corpusId: 220936239)
- <a name="bib-29"></a>**S. Minardi, A. Gopal, M. Tatarakis, A. Couairon, G. Tamosauskas, R. Piskarskas, A. Dubietis, P. di Trapani** — _Time-resolved refractive index and absorption mapping of light-plasma filaments in water._ — Optics Letters — 2007 — (corpusId: 45636791)
- <a name="bib-30"></a>**L. Soto, C. Pavez, J. Pedreros, J. Jain, Jose Moreno, Patricio San Martín, Fermín Castillo, Daniel Zanelli, Luis Altamirano** — _Development of a Miniaturized 2-Joule Pulsed Plasma Source Based on Plasma Focus Technology: Applications in Extreme Condition Materials and Nanosatellite Orientation_ — Micromachines — 2024 — (corpusId: 272356391)
- <a name="bib-31"></a>**G. Demeter, J. Moody, M. Kedves, F. Batsch, M. Bergamaschi, V. Fedosseev, Eduardo Granados, P. Muggli, H. Panuganti, G. Z. D. Porta** — _Generation of 10-m-lengthscale plasma columns by resonant and off-resonant laser pulses_ — Optics &amp; Laser Technology — 2023 — (corpusId: 256846997)
- <a name="bib-32"></a>**T. Fernandez, J. Siegel, J. Hoyo, B. Sotillo, P. Fernández, J. Solís** — _Controlling plasma distributions as driving forces for ion migration during fs laser writing_ — 2014 — (corpusId: 55513776)
- <a name="bib-33"></a>**R. R. Tamming, J. Hodgkiss, Kai Chen** — _Frequency domain interferometry for measuring ultrafast refractive index modulation and surface deformation_ — Advances in Physics: X — 2022 — (corpusId: 252532601)
- <a name="bib-34"></a>**R. Rangel-Rojo, A. Castelo, M. Flores-Arias, C. Gómez-reino, C. López-Gascón, G. F. de la Fuente** — _Refractive index modification in glass by laser backwriting ablation of metals._ — Optics Express — 2006 — (corpusId: 45623821)
- <a name="bib-35"></a>**Yuanyuan Xue, Ye Tian, Jiamin Li, M. Sui, Kezeng Pan, Shilei Zhong** — _Characteristics of laser induced plasma near a flat gas-liquid interface and its effect on the performance of laser induced breakdown spectroscopy (LIBS) detection_ — Plasma Sources Science & Technology — 2024 — (corpusId: 269939431)
- <a name="bib-36"></a>**P. Béjot, Yannick Petit, L. Bonacina, J. Kasparian, M. Moret, Jean-Pierre Wolf** — _Ultrafast gaseous "half-wave plate"._ — Optics Express — 2008 — (corpusId: 20734224)
- <a name="bib-37"></a>**L. Bergé, S. Skupin, R. Nuter, J. Kasparian, J. Wolf** — _Ultrashort filaments of light in weakly ionized, optically transparent media_ — 2006 — (corpusId: 14752058)
- <a name="bib-38"></a>**J. Kasparian, J. Wolf** — _Physics and applications of atmospheric nonlinear optics and filamentation._ — Optics Express — 2008 — (corpusId: 26278633)
- <a name="bib-39"></a>**A. Braun, G. Korn, X. Liu, D. Du, J. Squier, G. Mourou** — _Self-channeling of high-peak-power femtosecond laser pulses in air._ — Optics Letters — 1995 — (corpusId: 33984309)
- <a name="bib-40"></a>**Yu-hsin Chen, S. Varma, Ilya Alexeev, H. Milchberg** — _Measurement of transient nonlinear refractive index in gases using xenon supercontinuum single-shot spectral interferometry._ — Optics Express — 2007 — (corpusId: 23657980)
- <a name="bib-41"></a>**Zhaohui Wang, B. Zeng, Guihua Li, Hongqiang Xie, W. Chu, F. He, Y. Liao, Weiwei Liu, Hui Gao, Ya Cheng** — _Time-resolved shadowgraphs of transient plasma induced by spatiotemporally focused femtosecond laser pulses in fused silica glass._ — Optics Letters — 2015 — (corpusId: 28238463)
- <a name="bib-42"></a>**K. Ivanov, D. Gorlova, I. Tsymbalov, I. Tsygvintsev, S. Shulyapov, R. Volkov, A. B. Savel'ev** — _Laser-driven pointed acceleration of electrons with preformed plasma lens_ — Physical Review Accelerators and Beams — 2023 — (corpusId: 262054634)
