#!/usr/bin/env python3
"""Read-only, offline, no network/credentials. Prints offers as JSON."""
import argparse, json
from pathlib import Path
DATA = Path(__file__).with_name('catalog.json')
def load_catalog():
    return json.loads(DATA.read_text(encoding="utf-8"))
def select(catalog, use="all", country="FR", payment="all", party="customer", show_research=False):
    if party not in ("customer","partner"):
        raise ValueError("Invalid party")
    if payment not in ("all","fiat","stablecoin","credits","free_tier","unknown"):
        raise ValueError("Invalid payment")
    if country != "all" and (len(country)!=2 or not country.isascii() or not country.isalpha()):
        raise ValueError("Country must be ISO two-letter code or all")
    use = use.lower(); country = country.upper() if country != "all" else "all"
    out=[]
    for o in catalog["offers"]:
        if use != "all" and use not in o["tags"]:
            continue
        eligibility = "not_filtered" if country == "all" else o["countries"].get(country, o["countries"].get("other","unknown"))
        # Default: do not display unverified/held offers as recommendations, even if payout type matches.
        eligible = o["recommendation"]=="fit_only" and (country=="all" or eligibility=="supported_payout_conditional_program")
        if not show_research and not eligible:
            continue
        benefit = o["customer_benefit"] if party=="customer" else o["partner_commission"]
        if payment != "all" and benefit["payment_kind"] != payment:
            continue
        out.append({**o,"country_filter_status":eligibility,"is_conditional_fit":eligible})
    return sorted(out, key=lambda x:x["name"].casefold())
if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--use", default="all")
    p.add_argument("--country", default="FR")
    p.add_argument("--payment",choices=["all","fiat","stablecoin","credits","free_tier","unknown"],default="all")
    p.add_argument("--party",choices=["customer","partner"],default="customer")
    p.add_argument("--research",action="store_true",help="Include held or unverified offers, clearly flagged")
    a=p.parse_args(); cat=load_catalog()
    print(json.dumps({"as_of":cat["as_of"],"policy":cat["policy"],"matches":select(cat,a.use,a.country,a.payment,a.party,a.research)},ensure_ascii=False,indent=2))
