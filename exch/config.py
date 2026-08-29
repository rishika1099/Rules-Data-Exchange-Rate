import hashlib, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RESULTS = os.path.join(ROOT, "results")
DASHBOARD = os.path.join(ROOT, "dashboard")

CATEGORIES = ["comp.graphics", "rec.autos", "sci.med", "sci.space"]
SEED_DOCS = 300                       # held out to write rules, never trained on
DATA_SIZES = [20, 40, 80, 160, 320, 640, 1280, 2000]
RULE_COUNTS = [0, 2, 5, 10, 20]       # per class
SEEDS = [0, 1, 2, 3, 4]

SEED_LABEL = "rules-data-exchange/v1"


def seed(label: str) -> int:
    return int(hashlib.md5(f"{SEED_LABEL}:{label}".encode()).hexdigest()[:8], 16)
