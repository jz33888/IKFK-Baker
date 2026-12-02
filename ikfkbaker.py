import maya.cmds as cmds

#Needs:
#i need to grab the position of the ik wrist control and transfer that in the fk position

#stored both controls
ik_ctrl = None
fk_ctrl = None

#store ik control
def load_ik():
    global ik_ctrl

    ik_ctrl = cmds.ls(selection=True)[0]
    print("IK control:", ik_ctrl)

#store fk control
def load_fk():
    global fk_ctrl

    fk_ctrl = cmds.ls(selection=True)[0]
    print("FK control:", fk_ctrl)

#match both controls

def match_controls():

    #register checker
    if ik_ctrl is None or fk_ctrl is None:
        cmds.warning("Error: Both controls are not registered")
        return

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

    #transfer towards fk controls
    cmds.xform(
        fk_ctrl,
        worldSpace=True,
        matrix=pos
    )