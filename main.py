#!/usr/bin/env python3
"""Estimate runtime from nominal battery energy and explicit derating factors."""
import argparse,json

def estimate(volts,amp_hours,load_w,efficiency=0.8,usable=0.7):
    if volts<=0 or amp_hours<=0 or load_w<=0: raise ValueError("voltage, amp-hours and load must be positive")
    if not 0<efficiency<=1 or not 0<usable<=1: raise ValueError("efficiency and usable fraction must be in (0, 1]")
    nominal=volts*amp_hours
    usable_wh=nominal*efficiency*usable
    minutes=usable_wh/load_w*60
    return {"nominal_wh":round(nominal,2),"estimated_usable_wh":round(usable_wh,2),
            "runtime_minutes":round(minutes,2),"assumptions":{"efficiency":efficiency,"usable_fraction":usable,"load_w":load_w}}

def main():
    p=argparse.ArgumentParser(description="Approximate UPS runtime from battery ratings.")
    p.add_argument("--volts",type=float,required=True); p.add_argument("--ah",type=float,required=True)
    p.add_argument("--load-w",type=float,required=True); p.add_argument("--efficiency",type=float,default=.8)
    p.add_argument("--usable",type=float,default=.7); p.add_argument("--json",action="store_true")
    a=p.parse_args()
    try: r=estimate(a.volts,a.ah,a.load_w,a.efficiency,a.usable)
    except ValueError as e: p.error(str(e))
    if a.json: print(json.dumps(r,indent=2))
    else:
        print(f"Nominal energy: {r['nominal_wh']} Wh")
        print(f"Estimated usable energy: {r['estimated_usable_wh']} Wh")
        print(f"Estimated runtime: {r['runtime_minutes']} minutes")
        print(f"Assumptions: efficiency={a.efficiency:.0%}, usable={a.usable:.0%}, load={a.load_w:g} W")
if __name__=="__main__": main()
