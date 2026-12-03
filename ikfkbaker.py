import maya.cmds as cmds
from PySide6 import QtWidgets

#variables
ik_shoulder = "R_uparm_IK_JNT"
shoulder_offset = None
wrist_offset = None

#store ik shoulder
def ik_shoulder_store():
    global ik_shoulder

    ik_shoulder = cmds.ls(selection=True)[0]
    print("IK shoulder:", ik_shoulder)

#calibrate controls
def setup_controls():
    global shoulder_offset
    global wrist_offset

    #setup shoulder
    constraint = cmds.orientConstraint(
        ik_shoulder,
        "R_uparm_FK_CTRL",
        maintainOffset=True
    )[0]

    shoulder_offset = cmds.getAttr(
        constraint + ".offset"
    )[0]

    cmds.delete(constraint)

    #setup wrist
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

    #match shoulder
    shoulder_constraint = cmds.orientConstraint(
        ik_shoulder,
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

#GUI
window = QtWidgets.QDialog()
window.setWindowTitle("IK to FK Tool")
window.setMinimumWidth(300)

#buttons
calibrate_btn = QtWidgets.QPushButton("Add Controls")
match_btn = QtWidgets.QPushButton("Match IK to FK")

#button connectors
calibrate_btn.clicked.connect(setup_controls)
match_btn.clicked.connect(match_controls)

#layout
layout = QtWidgets.QVBoxLayout()

layout.addWidget(calibrate_btn)
layout.addWidget(match_btn)

window.setLayout(layout)
window.show()