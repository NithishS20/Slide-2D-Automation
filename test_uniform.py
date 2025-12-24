from calculator import calculate_uniform_bench_coordinates
from exporter import export_uniform_bench_to_excel

points = calculate_uniform_bench_coordinates(
    bench_height=6,
    bench_width=12,
    angle_deg=30,
    number_of_benches=4,
    transient_length=50
)

for p in points:
    print(p)

path = export_uniform_bench_to_excel(points)
print("Excel saved at:", path)
