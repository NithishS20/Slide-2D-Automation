import math

def calculate_uniform_bench_coordinates(
    bench_height: float,
    bench_width: float,
    angle_deg: float,
    number_of_benches: int,
    transient_length: float = 50.0
):
    """
    Generates a CLOSED polyline (X,Y) for uniform benches
    including transient stress and proper left-side closure.
    """

    angle_rad = math.radians(angle_deg)
    delta_x = bench_height / math.tan(angle_rad)

    points = []

    # ---- Base start ----
    points.append({"X": 0.0, "Y": 0.0})

    # ---- Base transient extension ----
    points.append({"X": transient_length, "Y": 0.0})

    # ---- First bench (top bench) ----
    y_top = bench_height * number_of_benches
    x_start = transient_length
    x_end = x_start + bench_width

    points.append({"X": x_start, "Y": y_top})
    points.append({"X": x_end, "Y": y_top})

    # ---- Remaining benches ----
    y = y_top
    for _ in range(1, number_of_benches):
        x_start = x_end + delta_x
        y -= bench_height
        x_end = x_start + bench_width

        points.append({"X": x_start, "Y": y})
        points.append({"X": x_end, "Y": y})

    # ---- Right side down to base ----
    points.append({"X": x_end, "Y": 0.0})

    # ---- Close base back to origin ----
    points.append({"X": 0.0, "Y": 0.0})

    return points
