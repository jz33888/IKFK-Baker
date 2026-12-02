import maya.cmds as cmds

#Needs:
#i need to grab the position of the ik wrist control and transfer that in the fk position
ik_ctrl = cmds.ls(selection=True)[0]

#Get control curve transformation
pos = cmds.xform(curve, query=True, worldSpace=True, matrix=True)

#Create cube
cube = cmds.polyCube(
    name="cube",
    width=3,
    height=3,
    depth=3
)[0]

#Apply transformation to cube
cmds.xform(cube, worldSpace=True, matrix=pos)

# Make cube follow IK control
cmds.parentConstraint(
    ik_ctrl,
    cube,
    maintainOffset=False
)