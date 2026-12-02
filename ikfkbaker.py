import maya.cmds as cmds

curve = cmds.ls(selection=True)[0]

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

#Make cube follow control curve
cmds.parentConstraint(curve, cube, maintainOffset=False)

#Grab the timeline range
start = cmds.playbackOptions(query=True, minTime=True)
end = cmds.playbackOptions(query=True, maxTime=True)

#Bake animation
cmds.bakeResults(
    cube,
    time=(start, end),
    simulation=True
)