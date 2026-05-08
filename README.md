# Tzi-ditindi (Apache Bullroarer) 3D Printing Project

<div align="center">
  <hr width="50%">
  <h3>Support This Project</h3>
  <table style="border: none; border-collapse: collapse;">
    <tr style="border: none;">
      <td align="center" style="border: none; vertical-align: middle; padding: 20px;">
        <h4>Stripe</h4>
        <img src="qr-stripe-donation.png" alt="Scan to donate" width="180"/>
        <p><a href="https://raw.githubusercontent.com/nbiish/license-for-all-works/8e9b73b269add9161dc04bbdd79f818c40fca14e/qr-stripe-donation.png">Donate via Stripe</a></p>
      </td>
      <td align="center" style="border: none; vertical-align: middle; padding: 20px;">
        <a href="https://www.buymeacoffee.com/nbiish">
          <img src="buy-me-a-coffee.svg" alt="Buy me a coffee" />
        </a>
      </td>
    </tr>
  </table>
  <hr width="50%">
</div>

This project generates a catalog of 3D-printed bullroarers (known in the Apache tradition as the *tzi-ditindi* or "sounding wood") designed to resonate at specific frequency multiples. The models use modern aeroacoustic physics to ensure optimal autorotation and sound generation.

## The Physics of the Sound (Aeroacoustics)

A bullroarer generates sound through a fluid dynamics principle called **autorotation**:
- **The Spin:** As you swing the board, aerodynamic forces (lift and drag) cause the flat piece to spin rapidly along its own longitudinal axis.
- **The Acoustic Dipole:** As it spins, it acts as an oscillating acoustic dipole. The frequency (pitch) of the sound is equal to the frequency at which the board spins.
- **The Pulsation:** The string twists up as the board spins until it reaches maximum tension, stops, and spins in the opposite direction. This creates a characteristic rhythmic "pulsing" or "growling" vibrato.

### The Frequency Formula

The fundamental frequency ($f$) in Hertz is roughly governed by:

$$ f \approx C \times \frac{L \cdot F}{W} $$

- **$f$** = Sound frequency (Hz)
- **$L$** = Length of the cord (meters)
- **$F$** = Your arm swinging frequency (revolutions per second, usually 1.5 to 2.5 Hz)
- **$W$** = Width of the board (meters)
- **$C$** = An aerodynamic constant (typically between 2.4 and 3.0, depending on the edge profile).

**The Golden Rules:**
- **Wider boards** spin slower = Lower pitch (Bass)
- **Narrower boards** spin faster = Higher pitch (Treble)
- **Longer cords** increase air velocity = Higher pitch (assuming same swing RPM)

## Design Parameters

The 3D models in this catalog are parameterized to isolate variables for testing:
- **Length:** Kept constant at 8 inches.
- **Shapes:** 
  - **Straight:** A classic rectangle with constant width.
  - **Diamond (Rhombus):** Wide in the middle, tapering to a point at both ends. Traditional for many indigenous cultures.
  - **Tapered (Teardrop):** Wide at the bottom, tapering towards the string hole.
- **Serrations:** Scalloped "teeth" along the edges. While straight edges produce a clearer tone, serrated edges (like an owl's wing) alter the vortex shedding, making the tone breathier, raspier, and historically mimicking the sound of roaring wind or thunder.
- **Widths:** A series of widths (1.5", 2.0", 2.5") to create frequency multiples.
- **Cross-Section:** A sharp double-convex (lenticular) airfoil to ensure clean vortex shedding and a stable spin.
- **The Hole:** Placed 0.75" from the top, featuring spherical chamfers to prevent the plastic from shearing the string during high-speed friction.

## Getting Started

### 1. Generate the Models

You can generate the OpenSCAD (`.scad`) models and compile them into `.stl` files for 3D printing.

**Requirements:**
- Python 3
- [OpenSCAD](https://openscad.org/) (optional, but required for automated STL generation)

**Commands:**
```bash
# Generate SCAD and STL files
make
```

If you don't have OpenSCAD installed via CLI, you can simply run `python3 generate_catalog.py` and open the generated `.scad` files in the OpenSCAD desktop app to export them manually.

### 2. 3D Printing Recommendations

- **Material:** PETG or ABS for durability, or PLA.
- **Infill:** 60-100% infill. The board needs enough mass to maintain outward centrifugal force and keep the string taut. If it's too light, air resistance will cause it to trail and it won't spin properly.
- **Serrations:** While the base models have straight edges, you can modify the SCAD files or manually file jagged edges to alter the vortex shedding, making the tone breathier or raspier.

### 3. Executing Your Testing Catalog

To build your database of frequencies, follow these steps to isolate your variables:

1. **Standardize your swing:** Try to swing at a consistent, comfortable rhythm (e.g., exactly 2 revolutions per second).
2. **Test Cord Lengths:** Cut strong paracord or braided nylon string into three lengths: 24", 36", and 48".
3. **Record the Data:** Take your printed geometries outside. Swing each board on each cord length. Use a smartphone spectrum analyzer or tuner app (like Spectroid for Android or Spectrum View for iOS) to record the peak frequency in Hertz.
4. **Map the Multiples:** Use the baseline data and the formula above to interpolate the exact width and cord length needed to hit specific musical notes.

### ⚠️ Safety Warning

A 100% infill plastic board swinging on a 4-foot cord at 2 revolutions per second is traveling at nearly 50 mph. 
**Ensure your string knot is incredibly secure and ALWAYS test in an open field away from people, pets, or windows.**

## Citation

```bibtex
@misc{tzi-ditindi2026,
  author/creator/steward = {ᑭᐢᑕ ᐘᒸᑭᒥᐦᑎᐣ-ᑭᓇᐘᐸᑭᓯ (Nbiish Waabanimikii-Kinawaabakizi), also known legally as JUSTIN PAUL KENWABIKISE, professionally documented as Nbiish-Justin Paul Kenwabikise, Anishinaabek Dodem (Anishinaabe Clan): Animikii (Thunder), descendant of Chief ᑭᓇᐘᐸᑭᓯ (Kinwaabakizi) of the Beaver Island Band and enrolled member of the sovereign Grand Traverse Band of Ottawa and Chippewa Indians},
  title/description = {tzi-ditindi},
  type_of_work = {Indigenous digital creation/software incorporating traditional knowledge and cultural expressions},
  year = {2026},
  publisher/source/event = {GitHub repository under tribal sovereignty protections},
  howpublished = {\url{https://github.com/nbiish/tzi-ditindi}},
  note = {Authored and stewarded by ᑭᐢᑕ ᐘᒸᑭᒥᐦᑎᐣ-ᑭᓇᐘᐸᑭᓯ (Nbiish Waabanimikii-Kinawaabakizi), also known legally as JUSTIN PAUL KENWABIKISE, professionally documented as Nbiish-Justin Paul Kenwabikise, Anishinaabek Dodem (Anishinaabe Clan): Animikii (Thunder), descendant of Chief ᑭᓇᐘᐸᑭᓯ (Kinwaabakizi) of the Beaver Island Band and enrolled member of the sovereign Grand Traverse Band of Ottawa and Chippewa Indians. This work embodies Indigenous intellectual property, traditional knowledge systems (TK), traditional cultural expressions (TCEs), and associated data protected under tribal law, federal Indian law, treaty rights, Indigenous Data Sovereignty principles, and international indigenous rights frameworks including UNDRIP. All usage, benefit-sharing, and data governance are governed by the COMPREHENSIVE RESTRICTED USE LICENSE FOR INDIGENOUS CREATIONS WITH TRIBAL SOVEREIGNTY, DATA SOVEREIGNTY, AND WEALTH RECLAMATION PROTECTIONS.}
}
```

## Copyright

Copyright © 2026 ᑭᐢᑕ ᐘᒸᑭᒥᐦᑎᐣ-ᑭᓇᐘᐸᑭᓯ (Nbiish Waabanimikii-Kinawaabakizi), also known legally as JUSTIN PAUL KENWABIKISE, professionally documented as Nbiish-Justin Paul Kenwabikise, Anishinaabek Dodem (Anishinaabe Clan): Animikii (Thunder), a descendant of Chief ᑭᓇᐘᐸᑭᓯ (Kinwaabakizi) of the Beaver Island Band, and an enrolled member of the sovereign Grand Traverse Band of Ottawa and Chippewa Indians. This work embodies Traditional Knowledge and Traditional Cultural Expressions. All rights reserved.
