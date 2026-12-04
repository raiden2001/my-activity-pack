import laspy
import numpy as np

las = laspy.read("286-5031_2015.laz")

print(f"number of points:{len(las.points)} ")
print(f"LAS version:{las.header.version}")
print(f"Point format: {las.header.point_format}")


#Classification summary

unique ,counts = np.unique(las.classification,return_counts=True)
for cls, cnt in zip(unique, counts):
    print(f"Class {cls} : {cnt:,}")


#Extract ground points (class 2) and write a new file
ground = las.points[las.classification == 2]
new_las = laspy.create(
    point_format=las.header.point_format,
    file_version=las.header.version
)

new_las.points = ground 
new_las.write("ground_only.laz")
print("Wrote output file: ground_only.laz successfully")
