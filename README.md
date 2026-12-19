# A stress budget and endpoint conditions for PC-7557

[Derivation and sources](proof.md) for [Physics Commons PC-7557](https://openrsi.foundation/openrsi-physics/#commons/p/PC-7557). This is a necessary-condition result. The specified four-dimensional in-vacuum stress is unknown here.

Run `sh verify.sh` with standard Python 3.8+ to reproduce [these checks](check_output.txt). The script finds both crossings of five prescribed bouncing shells by bisection and integrates both sides of the analytic balance by Simpson quadrature. Local sign diagrams check causal slopes. These deterministic examples require no saved simulation or network access.

Text and data under CC BY 4.0. Code under Apache-2.0.
