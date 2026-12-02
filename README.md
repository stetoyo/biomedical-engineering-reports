# Biomedical Engineering Reports: Biomechanics (sEMG) & Cardiovascular Devices (VAD / PIV)

Laboratory reports, measured sEMG summary tables, and plotting scripts from **Biomechanical Engineering** coursework at **Lodz University of Technology** (Winter 2025).

---

## Study 1 — Surface EMG (`sEMG`) Analysis of Latissimus Dorsi Recruitment

> **Folder:** [`emg-latissimus-dorsi-analysis/`](./emg-latissimus-dorsi-analysis/)  
> **Full Report:** [`Surface_EMG_Latissimus_Dorsi_Report.pdf`](./emg-latissimus-dorsi-analysis/Surface_EMG_Latissimus_Dorsi_Report.pdf)  
> **Supervision & Group:** Prof. Bartłomiej Zagrodny (5BET Group 2-1: Alessandro Zambon, Anna Benfatto, Artur Ciesielski, Bárbara Amorim, Joana Gomes, Maciej Pawłowski, Mikołaj Kubiak, Rebecca Tessitore)

### Experimental Protocol
Two surface EMG channels were recorded simultaneously (reference electrode over the **C7 vertebra**) and **10–500 Hz bandpass filtered** in MATLAB across three standardized exercises:
- **Channel 1:** Thoracic fibers (upper/middle latissimus dorsi)
- **Channel 2:** Lumbar fibers (lower latissimus dorsi, closer to spine)

![Surface EMG Activation Comparison](./emg-latissimus-dorsi-analysis/emg_activation_comparison.png)

### Quantitative Findings ([`emg_measurements.csv`](./emg-latissimus-dorsi-analysis/emg_measurements.csv))

| Exercise | Ch1 Avg / Peak (µV) | Ch1 Power (µV²) | Ch2 Avg / Peak (µV) | Ch2 Power (µV²) | Ch1 / Ch2 SD/Avg | Main Finding |
|---|---|---|---|---|---|---|
| **Standing Rows** | **296.26** / **1050** | **2220.18** | 143.39 / **490** | **1100.51** | 0.804 / 0.777 | Highest overall workload, peak motor-unit recruitment, and dynamic effort |
| **Close-Grip Pull-Ups** | 274.89 / 623 | 1683.94 | **164.30** / 384 | 997.39 | **0.512 / 0.473** | Highest lumbar activation & lowest variability — steady neuromuscular control |
| **Wide-Grip Pull-Ups** | 236.90 / 796 | 1702.16 | 146.69 / 397 | 1076.60 | 0.687 / 0.637 | High thoracic peaks, lower sustained activation and higher repetition variability |

---

## Study 2 — Cardiovascular Diseases, Artificial Heart Valves, VADs & PIV

> **Folder:** [`cardiovascular-devices-vad-piv/`](./cardiovascular-devices-vad-piv/)  
> **Full Report:** [`Cardiovascular_Diseases_Heart_Valves_VAD_PIV_Report.pdf`](./cardiovascular-devices-vad-piv/Cardiovascular_Diseases_Heart_Valves_VAD_PIV_Report.pdf)  
> **Author:** Alessandro Zambon

Engineering review covering cardiovascular disease burden, prosthetic valve mechanics, mechanical circulatory support evolution, and optical flow testing:

1. **Cardiovascular Disease Burden:** Global (19.8M deaths in 2022) and European epidemiology (45% of European deaths; €282B projected annual EU economic cost), major modifiable risk factors, and indications for mechanical support.
2. **Prosthetic Heart Valves:**
   - **Mechanical Valves:** Progression from peripheral-flow ball-in-cage (*Starr-Edwards*) and tilting/lifting disc (*Kay-Shiley*, *Cooley-Cutter*) designs to central-flow pyrolytic carbon bileaflet valves (*St. Jude Medical*, 85° opening angle)—high durability paired with lifelong Vitamin K antagonist anticoagulation.
   - **Bioprosthetic Valves:** Glutaraldehyde-fixed porcine aortic valves, pericardial bovine leaflets (favorable hemodynamics in small aortic roots), and thin high-tensile Red Kangaroo pericardium explored for transcatheter crimping.
3. **Ventricular Assist Devices (1st–4th Generation):**
   - **1st Gen (Pulsatile):** Pneumatic/electric membrane pumps (*Berlin Heart EXCOR*, *Thoratec PVAD*).
   - **2nd Gen (Axial Continuous-Flow):** Mechanical-bearing rotating impeller (*HeartMate II*, >=5-year lifespan, BTT/DT).
   - **3rd Gen (Magnetic/Hydrodynamic Levitation):** Contactless radial centrifugal pumps (*HeartMate 3*, *HeartWare HVAD*, up to 10 L/min, modulated pulsatility).
   - **4th Gen (Fully Implantable):** Percutaneous-driveline-free **Transcutaneous Energy Transfer Systems (TETS)** to cut driveline infection risk.
4. **Particle Image Velocimetry (`PIV`) on Pediatric VADs (*ReligaHeart PED 30/45 cc*):**
   - Double-pulsed laser and `800 Hz` CCD velocimetry (`400 µs` pulse separation) using a `37 °C`, `1.06 g/cm³` 40% aqueous glycerine blood analog.
   - Showed that **30° inlet / 150° outlet valve angulation** at `60 BPM` (`50%` systole) improves chamber washout and clears flow-stagnation zones linked to thrombosis.

---

## Repository Structure

```text
biomedical-engineering-reports/
├── README.md
├── requirements.txt
├── LICENSE
├── .gitignore
├── emg-latissimus-dorsi-analysis/
│   ├── Surface_EMG_Latissimus_Dorsi_Report.pdf
│   ├── emg_measurements.csv
│   ├── plot_emg_comparison.py
│   └── emg_activation_comparison.png
└── cardiovascular-devices-vad-piv/
    └── Cardiovascular_Diseases_Heart_Valves_VAD_PIV_Report.pdf
```

### Reproduce the EMG Plot
```bash
pip install -r requirements.txt
python emg-latissimus-dorsi-analysis/plot_emg_comparison.py
```
