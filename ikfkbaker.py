import maya.cmds as cmds

#stored rotation offsets
shoulder_offset = None
wrist_offset = None

#calibrate controls
def calibrate_controls():
    global shoulder_offset
    global wrist_offset

    #calibrate shoulder
    constraint = cmds.orientConstraint(
        "R_uparm_IK_JNT",
        "R_uparm_FK_CTRL",
        maintainOffset=True
    )[0]

    shoulder_offset = cmds.getAttr(
        constraint + ".offset"
    )[0]

    cmds.delete(constraint)

    #calibrate wrist
    constraint = cmds.orientConstraint(
        "R_hand_IK_CTRL",
        "R_hand_FK_CTRL",
        maintainOffset=True
    )[0]

    wrist_offset = cmds.getAttr(
        constraint + ".offset"
    )[0]

    cmds.delete(constraint)

    print("Shoulder offset:", shoulder_offset)
    print("Wrist offset:", wrist_offset)


#match entire arm
def match_controls():

    #calibration checker
    if shoulder_offset is None or wrist_offset is None:
        cmds.warning("Error: Controls are not calibrated")
        return

    #match shoulder
    shoulder_constraint = cmds.orientConstraint(
        "R_uparm_IK_JNT",
        "R_uparm_FK_CTRL",
        maintainOffset=False,
        offset=shoulder_offset
    )

    cmds.delete(shoulder_constraint)

    #match elbow
    elbow_rotation = cmds.getAttr(
        "R_lowarm_IK_JNT.rotateY"
    )

    cmds.setAttr(
        "R_lowarm_FK_CTRL.rotateY",
        elbow_rotation
    )

    #match wrist
    wrist_constraint = cmds.orientConstraint(
        "R_hand_IK_CTRL",
        "R_hand_FK_CTRL",
        maintainOffset=False,
        offset=wrist_offset
    )

    cmds.delete(wrist_constraint)

    print("Arm matched successfully")

    