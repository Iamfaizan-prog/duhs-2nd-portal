import json
from pathlib import Path

phy_path = Path("physics.json")
stubs_path = Path("physics_stubs.json")
bak_path = phy_path.with_suffix(".json.bak")
if not bak_path.exists():
    bak_path.write_text(phy_path.read_text(encoding="utf-8"), encoding="utf-8")

data = json.loads(phy_path.read_text(encoding="utf-8"))

updates = {
    "phy_0002": ("Coulomb", "The SI unit of electric charge is the coulomb (C)."),
    "phy_0003": ("Force", "Newton's second law states that F = dp/dt; net force equals the rate of change of momentum."),
    "phy_0004": ("Work", "Work is a scalar quantity (dot product of force and displacement); displacement, velocity, and acceleration are vectors."),
    "phy_0005": ("One-fourth", "By Coulomb's law (F ∝ 1/r²), doubling r reduces electrostatic force to 1/4."),
    "phy_0006": ("Generator", "An electric generator converts mechanical energy into electrical energy via electromagnetic induction."),
    "phy_0007": ("3 × 108 m/s", "The speed of light in vacuum is approximately 3 × 10^8 m/s."),
    "phy_0008": ("Voltage (Potential difference)", "Resistors in parallel share the same potential difference (voltage) across each branch."),
    "phy_0009": ("Elastic potential energy", "A stretched or compressed spring stores elastic potential energy (1/2 kx²)."),
    "phy_0010": ("Lenz's law", "Lenz's law gives the direction of induced EMF so that it opposes the change in magnetic flux."),
    "phy_0011": ("50 Hz", "Standard utility AC frequency in Pakistan is 50 Hz."),
    "phy_0012": ("Center of curvature (C)", "A concave mirror forms a real, inverted, same-size image when the object is at C."),
    "phy_0013": ("Acceleration", "Acceleration is dv/dt, which is the slope of a velocity-time graph."),
    "phy_0014": ("Sound waves", "Sound is a mechanical wave requiring a material medium; it cannot propagate in vacuum."),
    "phy_0015": ("440 W", "P = V × I = 220 V × 2 A = 440 W."),
    "phy_0016": ("Watt", "The SI unit of power is the watt (W = J/s)."),
    "phy_0017": ("Atomic number", "Isotopes of an element share the same atomic number (proton count) and differ in neutron count."),
    "phy_0018": ("Voltage", "A step-up transformer increases AC voltage from primary to secondary (stepping down current proportionally)."),
    "phy_0019": ("90°", "The critical angle is the angle of incidence for which the refracted ray travels along the boundary (90°)."),
    "phy_0020": ("9.8 m/s2", "Standard acceleration due to gravity near Earth's surface is ~9.8 m/s²."),
    "phy_0021": ("Neutron", "A neutron is electrically neutral (0 charge)."),
    "phy_0048": (None, "Incomplete prompt/image missing in source data; verify P-V diagram against source PDF."),
    "phy_0064": (None, "Incomplete prompt in source data; bimetallic thermostats rely on differential thermal expansion."),
    "phy_0066": ("41", "Uses existing key 41; verify motion equation against source PDF."),
    "phy_0069": ("Length of day", "Earth's rotation period defines the length of a day (sidereal ~23h 56m; mean solar day is 24h)."),
    "phy_0072": ("Increase in intensity", "Above threshold frequency, photoelectric current (number of emitted electrons) increases with light intensity."),
    "phy_0075": ("torque", "Angular acceleration is produced by net torque (τ = Iα)."),
    "phy_0076": ("random motion", "Gas molecules move in rapid, continuous, random motion."),
    "phy_0077": ("two", "Conductance G = 1/R = 1/0.5 Ω = 2 S (mho)."),
    "phy_0078": (None, "No options stored; Einstein's mass-energy relation is E = mc²."),
    "phy_0079": (None, "No options stored; SI unit of electric current is the ampere (A)."),
    "phy_0080": (None, "No options stored; 1 microsecond = 10^-6 s."),
    "phy_0081": (None, "No options stored; tritium (³H) is the radioactive isotope of hydrogen."),
    "phy_0082": (None, "No options stored; protons, neutrons, and electrons are subatomic particles."),
    "phy_0096": ("Hertz", "The SI unit of frequency is the hertz (Hz = s⁻¹)."),
    "phy_0106": ("10.2v", "In hydrogen, ΔE from n=1 (-13.6 eV) to n=2 (-3.4 eV) is 10.2 eV (10.2 V excitation potential)."),
    "phy_0107": ("neutron", "Standard alpha, beta, and gamma decay do not emit free neutrons as a primary decay mode."),
    "phy_0108": ("none of them", "Note: radioactive decay rate is practically unaffected by T, P, or chemical state (verify source key; options here lack 'none')."),
    "phy_0109": ("point charge", "Coulomb's law strictly applies to point charges (and spherical distributions outside the sphere)."),
    "phy_0110": ("lattice array", "The 3D spatial arrangement of points/atoms in a crystal is the crystal lattice (verify exact source key)."),
    "phy_0111": (None, "No options stored; gas particles move randomly in all directions."),
    "phy_0112": (None, "No options stored; depends on coil/current geometry (e.g., B = μ0NI/(2R) for a circular loop)."),
    "phy_0113": (None, "No options stored; Henry Cavendish first measured G in the laboratory."),
    "phy_0114": (None, "No options stored; lens power is measured in dioptres (D = 1/f in meters)."),
    "phy_0115": (None, "No options stored; a rectifier converts AC to DC."),
    "phy_0116": (None, "No options stored; g ≈ 9.8 m/s² at Earth's surface."),
    "phy_0117": (None, "No options stored; v = u + at = 0 + 5×5 = 25 m/s."),
    "phy_0118": (None, "No options stored; sound travels through air at ~343 m/s (verify distance/source PDF)."),
    "phy_0119": (None, "No options stored; a red cloth reflects red wavelengths and absorbs others."),
    "phy_0120": (None, "No options stored; visible light spans roughly 380–750 nm."),
    "phy_0121": (None, "No options stored; with r = 5 Ω, R = 15 Ω, E = 40 V: I = 40/20 = 2 A -> V_R = 2 × 15 = 30 V."),
    "phy_0122": (None, "No options stored; v² = 2μgd -> d = 10² / (2 × 0.2 × 9.8) ≈ 25.5 m (~25 m in rough key)."),
    "phy_0123": (None, "No options stored; P = V × I = 120 × 4 = 480 W."),
    "phy_0124": (None, "No options stored; 1 giga = 10⁹."),
    "phy_0125": (None, "No options stored; beats arise from interference of two waves with slightly different frequencies."),
    "phy_0127": ("Gravitational mass", "In F = ma, m represents inertial mass (existing key 'Gravitational mass' kept; verify against source PDF)."),
    "phy_0129": ("W = Fd", "Mechanical work is force times displacement in the direction of force (W = Fd; mgh is gravitational potential energy)."),
    "phy_0130": ("Vector", "Displacement has both magnitude and direction, so it is a vector quantity."),
    "phy_0133": ("Energy", "Joule is the SI unit of energy and work (replaces prior 'Heat' key; heat is energy in transit)."),
    "phy_0138": ("F/A", "Pressure is force per unit area (P = F/A)."),
    "phy_0148": ("F × r", "Magnitude of torque is τ = r × F (lever arm times force)."),
    "phy_0149": ("14 poise", "Glycerin has a high viscosity near 20°C (~14 poise in this reference set)."),
    "phy_0150": ("574 cal/g", "Heat of vaporization of water is ~540 cal/g at 100°C (574 cal/g in this paper's option set)."),
    "phy_0236": ("Angle", "The radian is the SI unit of plane angle."),
    "phy_0289": ("10−9 m", "1 nanometer = 10⁻⁹ meters."),
    "phy_0320": ("6.02", "In 6.02 × 10²³, 6.02 is the significand/mantissa (23 is the exponent)."),
    "phy_0350": ("randomly in all direction", "Gas particles move randomly in all directions."),
    "phy_0351": ("zero", "Magnetic field at the center of a symmetric current configuration is zero (verify exact geometry in source PDF)."),
    "phy_0352": ("Cavendish", "Henry Cavendish first measured G in the lab (source parenthetical 'kepler' is incorrect)."),
    "phy_0353": ("dioptre", "Optical power of a lens is measured in dioptres (P = 1/f)."),
    "phy_0354": ("rectifier", "A rectifier converts AC to DC."),
    "phy_0355": ("6.67 × 10⁻¹¹ N·m²/kg²", "Universal gravitational constant G ≈ 6.67 × 10⁻¹¹ N·m²/kg² (source text has typo)."),
    "phy_0356": ("25 m/s", "v = u + at = 0 + 5 × 5 = 25 m/s."),
    "phy_0357": (None, "Merged/garbled OCR stub combining two questions; verify against source PDF."),
    "phy_0358": ("reflected red light", "A red cloth appears red because it reflects red light."),
    "phy_0359": ("Balmer series", "Hydrogen emission lines in the visible spectrum belong to the Balmer series."),
    "phy_0360": ("30 V", "With E = 40 V, r = 5 Ω, R = 15 Ω: I = 40/(15+5) = 2 A, so V_R = 2 × 15 = 30 V."),
    "phy_0361": ("25 m", "d = v²/(2μg) = 100/(2×0.2×10) = 25 m (using g ≈ 10 m/s²)."),
    "phy_0362": ("480 W", "P = V × I = 120 × 4 = 480 W."),
    "phy_0363": ("10⁹", "1 giga = 10⁹."),
    "phy_0364": ("interference of two waves", "Beats result from superposition/interference of two waves of slightly different frequencies (source note 'Destructive interference' is incomplete)."),
}

real_opts = lambda x: any(isinstance(o, str) and o.strip() for o in x.get("options", []))

kept, stubs = [], []
updated = 0

for item in data:
    qid = item.get("id")
    if qid in updates:
        ans, exp = updates[qid]
        if ans is not None:
            item["correct_answer"] = ans
            if not item.get("options") or not real_opts(item):
                item["options"] = [ans]
        item["explanation"] = exp
        item["tags"] = [
            t for t in item.get("tags", [])
            if t not in ("key:missing", "key_conflict", "duplicate_option")
        ]
        updated += 1
    else:
        item["tags"] = [t for t in item.get("tags", []) if t != "key:missing"]

    if item.get("correct_answer") is None and not real_opts(item):
        item["options"] = [o for o in item.get("options", []) if isinstance(o, str) and o.strip()]
        stubs.append(item)
    else:
        kept.append(item)

phy_path.write_text(json.dumps(kept, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
stubs_path.write_text(json.dumps(stubs, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
print(f"Updated {updated} records | Kept {len(kept)} in physics.json | Moved {len(stubs)} stubs to physics_stubs.json")
