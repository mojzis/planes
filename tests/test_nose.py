import pytest

from planes.models import arrow
from planes.nose import nose


def test_arrow_nose_is_a_22_5_degree_wedge_of_24_layers():
    m = arrow(beak=False)["m"]
    n = nose(m.steps[-1]["before"])
    assert n.angle == pytest.approx(22.5, abs=0.1)
    assert n.layers == 24
    assert n.thickness == pytest.approx(2.4)
