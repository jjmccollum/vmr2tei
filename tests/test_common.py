from vmr2tei.common import normalize_versional_sigla


def test_syriac_ph_is_distinct_from_p():
    assert normalize_versional_sigla("S:P") == "S:P"
    assert normalize_versional_sigla("S:Ph") == "S:Ph"
    assert normalize_versional_sigla("S:Phmss") == "S:Phmss"
    assert normalize_versional_sigla("S:PhH") == "S:Ph S:H"


def test_syriac_h_with_ms_suffix_is_distinct_from_hm():
    assert normalize_versional_sigla("S:HM") == "S:HM"
    assert normalize_versional_sigla("S:HMMss") == "S:HMMss"
    assert normalize_versional_sigla("S:HMs") == "S:HMs"
    assert normalize_versional_sigla("S:HMss") == "S:HMss"
    assert normalize_versional_sigla("S:HMsP") == "S:HMs S:P"
