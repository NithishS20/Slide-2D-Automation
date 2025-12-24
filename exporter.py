import os
import pandas as pd
from datetime import datetime

def export_uniform_bench_to_csv(points, file_name=None):
    """
    Saves uniform bench coordinates as CSV (X, Y)
    """

    project_root = os.path.abspath(
        os.path.join(os.path.dirname(__file__), "..", "..")
    )

    output_dir = os.path.join(project_root, "Backend", "output", "uniform_bench")
    os.makedirs(output_dir, exist_ok=True)

    # Clean filename
    if file_name:
        safe_name = file_name.replace(" ", "_")
    else:
        safe_name = f"uniform_bench_{datetime.now().strftime('%Y%m%d_%H%M%S')}"

    file_path = os.path.join(output_dir, f"{safe_name}.csv")

    df = pd.DataFrame(points, columns=["X", "Y"])
    df.to_csv(file_path, index=False)

    return file_path
