"""Bundle arithmetic: lot price and the split of a sold bundle."""

import pytest

import balik
import bazos


def test_lot_price_is_80_percent_floored_to_50():
    assert balik.lot_price([300, 200]) == 400       # 500 * 0.8 = 400
    assert balik.lot_price([90, 120, 150]) == 250   # 360 * 0.8 = 288 -> 250
    assert balik.lot_price([199, 199]) == 300       # 318.4 -> 300


def test_lot_price_has_no_float_error():
    # 0.8 has no exact binary form; the integer path floors 1105 * 4 // 5 = 884
    assert balik.lot_price([555, 550]) == 850       # 884 -> 850


def test_split_proportional_and_sums_to_total():
    assert balik.split(400, [300, 200]) == [240, 160]
    shares = balik.split(250, [90, 120, 150])
    assert sum(shares) == 250
    assert shares == [63, 83, 104]                  # 62.5 63; 83.3 83; 104.2 104


def test_split_remainder_goes_on_largest_share():
    # thirds: 33.33 each -> 33,33,33 = 99; the missing 1 Kč goes on the first largest
    assert balik.split(100, [10, 10, 10]) == [34, 33, 33]
    # 2/3 rounds up on both small items: 67+67+67 = 201 -> largest takes -1
    assert balik.split(200, [100, 100, 100]) == [66, 67, 67]


def test_split_refuses_bad_input():
    with pytest.raises(ValueError):
        balik.split(0, [100, 100])
    with pytest.raises(ValueError):
        balik.split(100, [100])
    with pytest.raises(ValueError):
        balik.split(100, [100, 0])


def _folder(tmp_path, name, cena):
    d = tmp_path / name
    d.mkdir()
    (d / "inzerat.md").write_text(
        f"# Inzerát: {name}\n\n- **Nadpis:** {name}\n- **Cena:** {cena} Kč\n\nPopis.\n",
        encoding="utf-8")
    return str(d)


def test_report_reads_folder_prices_and_splits(tmp_path):
    a = _folder(tmp_path, "a", 300)
    b = _folder(tmp_path, "b", 200)
    out = balik.report([a, b], cena=350)
    assert out["sum"] == 500 and out["lot"] == 400
    assert [i["cena"] for i in out["items"]] == [300, 200]
    assert [s["share"] for s in out["split"]] == [210, 140]
    assert "split" not in balik.report([a, b])


def test_report_refuses_folder_without_cena(tmp_path):
    a = _folder(tmp_path, "a", 300)
    d = tmp_path / "b"
    d.mkdir()
    (d / "inzerat.md").write_text("# Inzerát: b\n\n- **Nadpis:** b\n\nPopis.\n",
                                  encoding="utf-8")
    with pytest.raises(ValueError):
        balik.report([a, str(d)])


def test_cli_balik(tmp_path, capsys):
    a = _folder(tmp_path, "a", 300)
    b = _folder(tmp_path, "b", 200)
    assert bazos.main(["balik", a, b, "--cena", "400"]) == 0
    assert '"share": 240' in capsys.readouterr().out
    assert bazos.main(["balik", a]) == 1
