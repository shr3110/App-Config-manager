from dataclasses import dataclass

@dataclass
class AppSettings:
    app_name: str
    debug: bool
    port: int
