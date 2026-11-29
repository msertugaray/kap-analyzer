import sys
from pathlib import Path

# Testlerin src/ altındaki paketi bulabilmesi için
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
