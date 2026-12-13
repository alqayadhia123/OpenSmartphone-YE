"""CLI for local checks and simulated modem states."""
import argparse
import json
from .doctor import report
from .modem import SCENARIOS, scenario
from .modem_manager import list_modems

def main(argv=None):
    parser = argparse.ArgumentParser(prog="osye", description="OpenSmartphone-YE tools (no RF transmission)")
    sub = parser.add_subparsers(dest="command", required=True)
    sim = sub.add_parser("modem-sim", help="print a deterministic mock modem state")
    sim.add_argument("scenario", choices=sorted(SCENARIOS))
    sub.add_parser("doctor", help="inspect host tools without modifying the system")
    sub.add_parser("modem-probe", help="read-only ModemManager discovery using mmcli -L")
    args = parser.parse_args(argv)
    if args.command == "modem-sim":
        print(json.dumps(scenario(args.scenario).to_dict(), indent=2))
    elif args.command == "doctor":
        print(json.dumps(report(), indent=2))
    else:
        print(json.dumps(list_modems(), indent=2))
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
