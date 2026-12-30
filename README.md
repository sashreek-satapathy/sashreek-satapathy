<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
  <img src="assets/banner-light.svg" width="100%" alt="Sashreek Satapathy. Quantum optimal control, built for the worst case.">
</picture>

I'm an independent researcher in Vadodara, India. I design the pulses that drive superconducting qubits, so that gates still work when the hardware drifts, leaks and decoheres. Most of my work asks what happens in the worst cases, not on average.

<p>
  <a href="https://github.com/sashreek-satapathy/CVaRControl/blob/main/paper/main.pdf"><b>Read the latest paper</b></a> &nbsp;·&nbsp;
  <a href="https://doi.org/10.5281/zenodo.22494425">Zenodo</a> &nbsp;·&nbsp;
  <a href="https://orcid.org/0009-0000-1276-7952">ORCID</a>
</p>

## Quantum control

<table>
<tr>
<td width="50%" valign="top">
<a href="https://github.com/sashreek-satapathy/CVaRControl"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/cvar-dark.svg"><img src="assets/cvar-light.svg" width="100%" alt="Chart: the gain from tail-risk optimization is near zero at low noise and rises past a boundary"></picture></a>
<h3><a href="https://github.com/sashreek-satapathy/CVaRControl">When does tail-risk optimization change a quantum gate?</a></h3>
<p>Fault tolerance is limited by rare bad gates, yet most robust control minimizes the average error. I prove that under linear Gaussian noise the two goals select the same pulse, then map where that stops being true. Past the boundary, tail optimization cuts the worst 5% of simulated errors by up to 37%.</p>
<p><a href="https://github.com/sashreek-satapathy/CVaRControl/blob/main/paper/main.pdf">Paper</a> · <a href="https://github.com/sashreek-satapathy/CVaRControl/blob/main/paper/supplement.pdf">Supplement</a> · <a href="https://github.com/sashreek-satapathy/CVaRControl">Code</a></p>
</td>
<td width="50%" valign="top">
<a href="https://github.com/sashreek-satapathy/FADE-RIPE"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/fade-ripe-dark.svg"><img src="assets/fade-ripe-light.svg" width="100%" alt="Bloch sphere showing the path of a qubit under the FADE-RIPE pulse"></picture></a>
<h3><a href="https://github.com/sashreek-satapathy/FADE-RIPE">FADE-RIPE</a></h3>
<p>A pulse optimizer for a four-level transmon that builds leakage, decoherence, control-line filtering and 1/f noise into the optimization itself. Its gradients are analytic and checked against finite differences before every run. Benchmarked against GRAPE and CRAB.</p>
<p><a href="https://github.com/sashreek-satapathy/FADE-RIPE">Code</a> · <a href="https://doi.org/10.5281/zenodo.22494425">Archive</a></p>
</td>
</tr>
</table>

**Open source:** [an open pull request to QuTiP](https://github.com/qutip/qutip-qtrl/pull/67) that adds a vectorized timeslot computer and multi-start optimization to `qutip-qtrl`.

## Team projects

<table>
<tr>
<td width="50%" valign="top">
<a href="https://github.com/sashreek-satapathy/bl4s-2027-burst"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/burst-dark.svg"><img src="assets/burst-light.svg" width="100%" alt="Chart: simulated and CERN-measured memory upset rates at six chip positions"></picture></a>
<h3><a href="https://github.com/sashreek-satapathy/bl4s-2027-burst">BURST</a></h3>
<p>Do radiation-induced memory errors arrive independently or in bursts? We are preparing a CERN Beamline for Schools 2027 proposal to find out at the CLEAR accelerator. There is no beam data of our own yet, but our simulation matches CERN's published upset rates for the same chip to within 26% at all six positions.</p>
</td>
<td width="50%" valign="top">
<a href="https://github.com/sashreek-satapathy/ionosphere-blindspot"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/ionosphere-dark.svg"><img src="assets/ionosphere-light.svg" width="100%" alt="Map: five suggested GNSS receiver sites around India"></picture></a>
<h3><a href="https://github.com/sashreek-satapathy/ionosphere-blindspot">Ionosphere Blindspot</a></h3>
<p>Where should the next GNSS receiver go? Using real data from the May 2024 geomagnetic storm, we remove receivers, let different placement rules add new ones, and score each rule on data it never saw. Built by a team of four in 24 hours for Blind Spot Hackathon 2026.</p>
</td>
</tr>
</table>

<sub>Python · NumPy · SciPy · QuTiP · Geant4 · LaTeX. Every graphic here is drawn from the data in these repositories by <a href="scripts/make_assets.py">this script</a>.</sub>
