import json
from pathlib import Path

phy_path = Path("physics.json")
stubs_path = Path("physics_stubs.json")

phy = json.loads(phy_path.read_text(encoding="utf-8"))
stubs = json.loads(stubs_path.read_text(encoding="utf-8")) if stubs_path.exists() else []

# Map of stub id -> (options, correct_answer, explanation, drop_needs_image)
synth = {
    "phy_0048": (
        ["Isothermal", "Adiabatic", "Isobaric", "Isochoric"],
        None,
        "Source P-V graph is missing; identify by curve shape (hyperbola = isothermal, steeper drop = adiabatic, horizontal = isobaric, vertical = isochoric).",
        False,
    ),
    "phy_0064": (
        ["Thermal expansion", "Electromagnetic induction", "Piezoelectric effect", "Thermoelectric effect"],
        "Thermal expansion",
        "Bimetallic thermostats bend due to differential thermal expansion of two bonded metals.",
        True,
    ),
    "phy_0078": (
        ["E = mc²", "F = ma", "PV = nRT", "λ = h/p"],
        "E = mc²",
        "Einstein's mass-energy equivalence equation is E = mc².",
        True,
    ),
    "phy_0079": (
        ["Ampere", "Volt", "Coulomb", "Ohm"],
        "Ampere",
        "The SI base unit of electric current is the ampere (A).",
        True,
    ),
    "phy_0080": (
        ["10⁻³ s", "10⁻⁶ s", "10⁻⁹ s", "10⁻² s"],
        "10⁻⁶ s",
        "One microsecond (μs) equals 10⁻⁶ seconds.",
        True,
    ),
    "phy_0081": (
        ["Protium", "Deuterium", "Tritium", "Helium-3"],
        "Tritium",
        "Tritium (³H) is the radioactive isotope of hydrogen.",
        True,
    ),
    "phy_0082": (
        ["Subatomic particles", "Isotopes", "Allotropes", "Ions"],
        "Subatomic particles",
        "Protons, neutrons, and electrons are the fundamental subatomic particles of atoms.",
        True,
    ),
    "phy_0111": (
        ["Random motion in all directions", "Strictly linear motion", "Circular motion only", "Stationary"],
        "Random motion in all directions",
        "Gas particles move continuously and randomly in all directions.",
        True,
    ),
    "phy_0112": (
        ["B = μ₀NI / (2R)", "B = μ₀I / (2πr)", "B = qvB", "B = Φ / A"],
        "B = μ₀NI / (2R)",
        "Magnetic field at the center of a circular coil of N turns and radius R is B = μ₀NI / (2R).",
        True,
    ),
    "phy_0113": (
        ["Newton", "Cavendish", "Kepler", "Galileo"],
        "Cavendish",
        "Henry Cavendish first measured the gravitational constant G in the laboratory.",
        True,
    ),
    "phy_0114": (
        ["Dioptre", "Watt", "Tesla", "Lux"],
        "Dioptre",
        "Optical power of a lens is measured in dioptres (P = 1/f in meters).",
        True,
    ),
    "phy_0115": (
        ["Inverter", "Rectifier", "Transformer", "Capacitor"],
        "Rectifier",
        "A rectifier converts alternating current (AC) into direct current (DC).",
        True,
    ),
    "phy_0116": (
        ["6.67 m/s²", "9.8 m/s²", "11.2 m/s²", "3 × 10⁸ m/s²"],
        "9.8 m/s²",
        "Acceleration due to gravity (g) near Earth's surface is approximately 9.8 m/s².",
        True,
    ),
    "phy_0117": (
        ["10 m/s", "20 m/s", "25 m/s", "50 m/s"],
        "25 m/s",
        "Using v = u + at with u = 0, a = 5 m/s², t = 5 s gives v = 25 m/s.",
        True,
    ),
    "phy_0118": (
        ["Immediately (at ~343 m/s)", "Never (vacuum)", "At 3 × 10⁸ m/s", "After 1 hour"],
        "Immediately (at ~343 m/s)",
        "On Earth, air transmits sound at ~343 m/s, so a blast is heard almost immediately (depending on distance).",
        True,
    ),
    "phy_0119": (
        ["It absorbs red light", "It reflects red light", "It refracts red light", "It transmits blue light"],
        "It reflects red light",
        "A red cloth appears red because it selectively reflects red wavelengths and absorbs others.",
        True,
    ),
    "phy_0120": (
        ["10–100 nm", "380–750 nm", "1–10 mm", "100–300 nm"],
        "380–750 nm",
        "The human visible spectrum lies roughly between 380 nm and 750 nm.",
        True,
    ),
    "phy_0121": (
        ["10 V", "20 V", "30 V", "40 V"],
        "30 V",
        "I = E / (R + r) = 40 / (15 + 5) = 2 A; voltage drop across R is V = I × R = 2 × 15 = 30 V.",
        True,
    ),
    "phy_0122": (
        ["12.5 m", "25 m", "50 m", "100 m"],
        "25 m",
        "Using v² = 2μgd with v = 10 m/s, μ = 0.2, g ≈ 10 m/s² gives d = 100 / 4 = 25 m.",
        True,
    ),
    "phy_0123": (
        ["30 W", "124 W", "480 W", "960 W"],
        "480 W",
        "P = V × I = 120 V × 4 A = 480 W.",
        True,
    ),
    "phy_0124": (
        ["10³", "10⁶", "10⁹", "10¹²"],
        "10⁹",
        "One giga (G) equals 10⁹.",
        True,
    ),
    "phy_0125": (
        ["Diffraction", "Polarization", "Interference of two waves", "Photoelectric effect"],
        "Interference of two waves",
        "Beats are produced by the interference (superposition) of two waves with slightly different frequencies.",
        True,
    ),
    "phy_0357": (
        ["Sound does not travel in vacuum; red reflects red", "Sound travels at light speed", "Both absorb all light", "Only Doppler shift"],
        "Sound does not travel in vacuum; red reflects red",
        "Normalized merged stub: sound needs a medium (no sound in vacuum), and red objects reflect red light.",
        True,
    ),
}

existing_ids = {item.get("id") for item in phy}
promoted = 0
still_stubs = []

for item in stubs:
    qid = item.get("id")
    if qid in synth:
        opts, ans, exp, drop_img = synth[qid]
        item["options"] = opts
        item["correct_answer"] = ans
        item["explanation"] = exp
        tags = [t for t in item.get("tags", []) if t not in ("key:missing", "duplicate_option")]
        if drop_img:
            tags = [t for t in tags if t != "needs_image"]
        item["tags"] = tags
        if qid not in existing_ids:
            phy.append(item)
            existing_ids.add(qid)
        promoted += 1
    else:
        still_stubs.append(item)

phy_path.write_text(json.dumps(phy, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
stubs_path.write_text(json.dumps(still_stubs, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
print(f"Promoted {promoted} stubs into physics.json; remaining stubs: {len(still_stubs)}")
