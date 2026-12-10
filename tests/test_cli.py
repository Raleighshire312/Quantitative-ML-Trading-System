import pytest
from quant_portfolio.cli import main


def test_output_collision(tmp_path):
    out = tmp_path / "demo"
    main(["run", "--output", str(out)])
    with pytest.raises(SystemExit) as exc:
        main(["run", "--output", str(out)])
    assert exc.value.code == 2
