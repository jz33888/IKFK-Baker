import maya.cmds as cmds


curve = cmds.ls(selection=True)[0]

# Get curve midpoint
min_value = cmds.getAttr(curve + ".minValue")
max_value = cmds.getAttr(curve + ".maxValue")
midpoint = (min_value + max_value) / 2

# Get midpoint
position = cmds.pointOnCurve(
    curve,
    parameter=midpoint,
    position=True
)

# Create cube
cube = cmds.polyCube(name="cube_on_curve")[0]

# Move cube to curve
cmds.xform(cube, worldSpace=True, translation=position)
