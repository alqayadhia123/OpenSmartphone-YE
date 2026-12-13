"""CLI for local checks, simulation, modem inspection and source downloads."""
import argparse
import json

from .doctor import report
from .modem import SCENARIOS, scenario
from .modem_manager import inspect_modem, list_modems
from .resources import download_resource, list_resources
from .telemetry import record_modem_observation


def main(argv=None):
    parser = argparse.ArgumentParser(prog="osye", description="OpenSmartphone-YE tools")
    sub = parser.add_subparsers(dest="command", required=True)

    sim = sub.add_parser("modem-sim", help="print deterministic mock modem state")
    sim.add_argument("scenario", choices=sorted(SCENARIOS))
    sub.add_parser("doctor", help="inspect host tools without modifying the system")
    sub.add_parser("modem-probe", help="read-only ModemManager discovery using mmcli -L")

    inspect = sub.add_parser("modem-inspect", help="read-only JSON snapshot from one ModemManager modem")
    inspect.add_argument("index")

    record = sub.add_parser("modem-record", help="read modem status and append a privacy-minimized SQLite observation")
    record.add_argument("index")
    record.add_argument("--db", default="artifacts/modem-observations.sqlite3")

    hub = sub.add_parser("hub-ui", help="run the local Open Source Hub phone interface")
    hub.add_argument("--host", default="127.0.0.1")
    hub.add_argument("--port", type=int, default=8765)

    sub.add_parser("resource-list", help="list curated upstream open-source resources")
    download = sub.add_parser("resource-download", help="clone an upstream source repository; does not install it")
    download.add_argument("resource_id")

    args = parser.parse_args(argv)

    if args.command == "hub-ui":
        from .hub_server import serve
        serve(args.host, args.port)
        return 0
    elif args.command == "resource-list":
        output = list_resources()
    elif args.command == "resource-download":
        output = download_resource(args.resource_id)
    elif args.command == "modem-sim":
        output = scenario(args.scenario).to_dict()
    elif args.command == "doctor":
        output = report()
    elif args.command == "modem-inspect":
        output = inspect_modem(args.index)
    elif args.command == "modem-record":
        output = inspect_modem(args.index)
        if output.get("status") == "ok":
            output["stored"] = record_modem_observation(args.db, output)
    else:
        output = list_modems()

    print(json.dumps(output, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
