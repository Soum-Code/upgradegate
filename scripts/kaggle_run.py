"""Push collect.py with a job file to Kaggle as a private GPU notebook: python scripts/kaggle_run.py scripts/jobs/pilot.json"""

import json
import re
import subprocess
import sys
import tempfile
from pathlib import Path


def main() -> None:
    job_path = Path(sys.argv[1])
    job = json.loads(job_path.read_text())
    listing = subprocess.run(["kaggle", "config", "view"], capture_output=True, text=True, check=True).stdout
    user = re.search(r"username: (\S+)", listing).group(1)
    slug = f"upgradegate-{job_path.stem}"
    source = (Path(__file__).parent / "collect.py").read_text(encoding="utf-8")
    marker = "JOB = None  # replaced by kaggle_run.py"
    assert source.count(marker) == 1
    with tempfile.TemporaryDirectory() as tmp:
        Path(tmp, "main.py").write_text(
            source.replace(marker, f"JOB = json.loads({json.dumps(json.dumps(job))})"), encoding="utf-8"
        )
        meta = {
            "id": f"{user}/{slug}",
            "title": slug,
            "code_file": "main.py",
            "language": "python",
            "kernel_type": "script",
            "is_private": True,
            "enable_gpu": True,
            "enable_internet": True,
            "dataset_sources": [],
            "competition_sources": [],
            "kernel_sources": [],
            "model_sources": [],
        }
        Path(tmp, "kernel-metadata.json").write_text(json.dumps(meta))
        subprocess.run(
            ["kaggle", "kernels", "push", "-p", tmp, "--accelerator", "NvidiaTeslaT4", "-t", str(job["timeout_s"])],
            check=True,
        )


if __name__ == "__main__":
    main()
