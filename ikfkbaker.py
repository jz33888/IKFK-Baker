import maya.cmds as cmds

#Needs:
#i need to grab the position of the ik wrist control and transfer that in the fk position

#get selected ik control
ik_ctrl = cmds.ls(selection=True)[0]

#Create cube
ik_cube = cmds.polyCube(
    name="ik_cube",
    width=3,
    height=3,
    depth=3
)[0]

#Make cube follow IK control
constraint = cmds.parentConstraint(
    ik_ctrl,
    ik_cube,
    maintainOffset=False
)

#grab cube transformation
pos = cmds.xform(
    cube,
    query=True,
    worldSpace=True,
    matrix=True
)

#remove parent contraint
cmds.delete(constraint)

#cube transformation

cmds.xform(
    ik_cube,
    worldSpace=True,
    matrix=pos
)