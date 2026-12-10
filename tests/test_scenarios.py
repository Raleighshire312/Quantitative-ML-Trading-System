from quant_portfolio.scenarios import run_scenarios


def test_scripted_scenarios_reconcile():
    report = run_scenarios()
    cases = report["cases"]
    assert cases[0]["approved"] and cases[0]["fill"]["side"] == "BUY"
    assert all(not case["approved"] and case["fill"] is None for case in cases[1:])
    account = report["accounting_fixture"]
    assert account["terminal_holding"] == 0
    assert account["terminal_cash"] == 101.938
    assert round(account["commission_cost"], 3) == 0.04
    assert round(account["slippage_cost"], 3) == 0.022
    assert round(account["total_execution_cost"], 3) == 0.062
