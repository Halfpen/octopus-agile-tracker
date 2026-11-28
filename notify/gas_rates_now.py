"""Print the latest Flexible Octopus gas rates (including any already published for future dates)
and the current fixed gas offers for one region.

Usage: python3 notify/gas_rates_now.py [REGION]
"""
import sys

sys.path.insert(0, __import__("os").path.dirname(__file__))
from agile_notify import API, get_json  # noqa: E402

region = sys.argv[1] if len(sys.argv) > 1 else "G"
for kind in ("standard-unit-rates", "standing-charges"):
    page = get_json(f"{API}/products/VAR-22-11-01/gas-tariffs/G-1R-VAR-22-11-01-{region}/{kind}/?page_size=6")
    for r in page["results"]:
        print("Flexible", kind, r["valid_from"], "->", r["valid_to"], r.get("payment_method"), "inc VAT", r["value_inc_vat"])
products = get_json(f"{API}/products/?brand=OCTOPUS_ENERGY&is_business=false&page_size=100")["results"]
for p in products:
    if p["code"].startswith("OE-FIX"):
        d = get_json(f"{API}/products/{p['code']}/")
        t = d.get("single_register_gas_tariffs", {}).get(f"_{region}", {}).get("direct_debit_monthly")
        if t:
            print("Fixed", p["code"], "unit inc VAT", t["standard_unit_rate_inc_vat"], "standing", t["standing_charge_inc_vat"])
