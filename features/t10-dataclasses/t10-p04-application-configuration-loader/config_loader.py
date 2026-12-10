# Problem 10.4 - Application Configuration Loader (Intermediate)
#
# What we have to do:
#     A service loads JSON configuration from a config server. Extra
#     unknown keys sometimes appear after upgrades and must be ignored
#     with a warning instead of crashing the service.
#
#     Create dataclass Config(host='localhost', port=8080, debug=False, tags=[]):
#         - Config.from_dict(raw) ignores unknown keys and logs a warning
#         - to_json() serializes Config using dataclasses.asdict
#         - demonstrate making an updated copy with dataclasses.replace
#
#     Sample Input :
#         text = '{"host": "prod.db", "port": 5432, "extra": 1}'
#         cfg = Config.from_dict(json.loads(text))
#         print(cfg)
#         print(replace(cfg, debug=True).debug)
#     Sample Output:
#         WARNING: ignoring unknown config keys: extra
#         Config(host='prod.db', port=5432, debug=False, tags=[])
#         True
#
# Hint:
#     - dataclasses.fields(cls) returns all declared field objects so you
#       can separate known keys from unknown keys automatically.

import json
from dataclasses import asdict, dataclass, field, fields, replace


@dataclass
class Config:
    host: str = "localhost"
    port: int = 8080
    debug: bool = False
    tags: list[str] = field(default_factory=list)

    @classmethod
    def from_dict(cls, raw: dict[str, object]) -> "Config":
        # Collect the names of all fields defined on Config
        valid_names = {f.name for f in fields(cls)}

        unknown_keys: list[str] = []
        for key in raw:
            if key not in valid_names:
                unknown_keys.append(key)

        if len(unknown_keys) > 0:
            joined = ", ".join(sorted(unknown_keys))
            print(f"WARNING: ignoring unknown config keys: {joined}")

        # Pull each known key safely with its default fallback
        host = raw.get("host", "localhost")
        port = raw.get("port", 8080)
        debug = raw.get("debug", False)
        tags_raw = raw.get("tags", [])

        tags: list[str] = []
        if isinstance(tags_raw, list):
            for tag in tags_raw:
                tags.append(str(tag))

        return cls(
            host=str(host),
            port=int(port) if isinstance(port, (int, str)) else 8080,
            debug=bool(debug),
            tags=tags,
        )

    def to_json(self) -> str:
        # Convert the dataclass to a plain dict, then to a JSON string
        return json.dumps(asdict(self))


# Sample run from the problem statement
if __name__ == "__main__":
    text = '{"host": "prod.db", "port": 5432, "extra": 1}'
    cfg = Config.from_dict(json.loads(text))
    print(cfg)
    print(replace(cfg, debug=True).debug)
