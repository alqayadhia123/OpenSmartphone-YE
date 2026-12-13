"""Pure-Python modem state model; no serial ports or RF transmission."""
from dataclasses import asdict, dataclass
from enum import Enum

class Registration(str, Enum):
    OFFLINE = "offline"
    SEARCHING = "searching"
    REGISTERED = "registered"
    ROAMING = "roaming"
    NO_SERVICE = "no_service"

@dataclass(frozen=True)
class ModemState:
    registration: Registration
    operator: str | None = None
    technology: str | None = None
    signal_percent: int = 0
    data_attached: bool = False
    voice_capable: bool = False

    def __post_init__(self):
        if not 0 <= self.signal_percent <= 100:
            raise ValueError("signal_percent must be between 0 and 100")
        if self.registration in (Registration.OFFLINE, Registration.SEARCHING, Registration.NO_SERVICE) and self.data_attached:
            raise ValueError("data cannot be attached without network registration")
        if self.registration == Registration.OFFLINE and self.signal_percent != 0:
            raise ValueError("offline modem must report zero signal")

    def to_dict(self):
        value = asdict(self)
        value["registration"] = self.registration.value
        return value

SCENARIOS = {
    "offline": ModemState(Registration.OFFLINE),
    "searching": ModemState(Registration.SEARCHING, signal_percent=8),
    "registered": ModemState(Registration.REGISTERED, "DemoNet", "LTE", 76, True, False),
    "roaming": ModemState(Registration.ROAMING, "PartnerNet", "LTE", 54, True, False),
    "weak-signal": ModemState(Registration.REGISTERED, "DemoNet", "LTE", 12, True, False),
    "no-service": ModemState(Registration.NO_SERVICE),
}

def scenario(name: str) -> ModemState:
    try:
        return SCENARIOS[name]
    except KeyError as exc:
        raise ValueError(f"unknown scenario {name!r}; choose from: {', '.join(SCENARIOS)}") from exc
