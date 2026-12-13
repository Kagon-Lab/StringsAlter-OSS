# Reference model

For a fixed-ended ideal string, mode n starts with a coefficient proportional to sin(pi*n*p)/(n*n), where p is the fractional pluck position. This is the Fourier shape of a triangular initial displacement up to a common scale. The observation is weighted by sin(pi*n*q), where q is the fractional observation position. Initial modal velocity is zero in the undamped idealization.

The reference frequency is f_n = n*f_1*sqrt((1+B*n*n)/(1+B)), with dimensionless stiffness B >= 0. This normalization fixes the fundamental at f_1. Each mode uses exponential amplitude decay exp(-t*(loss + high_loss*n*n)). Only modes below 0.45 times the sample rate are retained. Output is a scaled, deterministic sum, with no automatic peak normalization. The PCM writer clips to its representable range.

Limitations: prescribed damping envelope (not a complete damped PDE solution), no pick contact solver, tension nonlinearity, bridge coupling, electromagnetic pickup, soundboard, calibrated radiation, stereo or production real-time guarantees. The baseline does not implement QIRE. Cross-platform floating-point last-bit equality is not guaranteed; repeated calls in the same environment are tested.
