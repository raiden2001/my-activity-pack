import laspy

las = laspy.read("286-5031_2015.laz")
las = laspy.write("286-5031_2015.las")
print(f"conversion of {las} is complete")