from extract import (
    COX,
    L,
    W,
    extract_contact,
    extract_saturation,
    on_off_ratio,
    synth_linear,
    synth_saturation,
)


def test_mobility_and_vth_recovery():
    vgs, ids = synth_saturation()
    mu, vth = extract_saturation(vgs, ids)
    assert abs(mu - 20.0) / 20.0 < 0.02
    assert abs(vth - 0.7) < 0.02


def test_contact_resistance_recovery():
    vgs, ids = synth_saturation()
    _, vth = extract_saturation(vgs, ids)
    rc, slope = extract_contact(synth_linear(), vth)
    assert abs(rc - 2e5) / 2e5 < 0.10
    expected_slope = L / (W * 20.0 * 1e-4 * COX)
    assert abs(slope - expected_slope) / expected_slope < 0.05


def test_on_off_ratio_matches_model():
    vgs, ids = synth_saturation()
    ratio = on_off_ratio(vgs, ids)
    ideal_hi = 0.5 * 20e-4 * COX * (W / L) * (3.0 - 0.7) ** 2 * 1.06
    assert abs(ratio - ideal_hi / 1e-12) / (ideal_hi / 1e-12) < 0.05


def test_noiseless_exact():
    vgs, ids = synth_saturation(noise=0.0)
    mu, vth = extract_saturation(vgs, ids)
    assert abs(mu - 20.0) / 20.0 < 1e-6
    assert abs(vth - 0.7) < 1e-6