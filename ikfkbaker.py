import maya.cmds as cmds
from PySide6 import QtWidgets

#variables
ik_shoulder = None
ik_elbow = None
ik_wrist = None

fk_shoulder = None
fk_elbow = None
fk_wrist = None

shoulder_offset = None
wrist_offset = None


#store ik shoulder
def ik_shoulder_store():
    global ik_shoulder

    selection = cmds.ls(selection=True, long=True)

    if selection:
        ik_shoulder = selection[0]


#store ik elbow
def ik_elbow_store():
    global ik_elbow

    selection = cmds.ls(selection=True, long=True)

    if selection:
        ik_elbow = selection[0]


#store ik wrist
def ik_wrist_store():
    global ik_wrist

    selection = cmds.ls(selection=True, long=True)

    if selection:
        ik_wrist = selection[0]


#store fk shoulder
def fk_shoulder_store():
    global fk_shoulder

    selection = cmds.ls(selection=True, long=True)

    if selection:
        fk_shoulder = selection[0]


#store fk elbow
def fk_elbow_store():
    global fk_elbow

    selection = cmds.ls(selection=True, long=True)

    if selection:
        fk_elbow = selection[0]


#store fk wrist
def fk_wrist_store():
    global fk_wrist

    selection = cmds.ls(selection=True, long=True)

    if selection:
        fk_wrist = selection[0]


#calibrate controls
def setup_controls():
    global shoulder_offset
    global wrist_offset

    #shoulder offset
    constraint = cmds.orientConstraint(
        ik_shoulder,
        fk_shoulder,
        maintainOffset=True
    )[0]

    shoulder_offset = cmds.getAttr(
        constraint + ".offset"
    )[0]

    cmds.delete(constraint)

    #wrist offset
    constraint = cmds.orientConstraint(
        ik_wrist,
        fk_wrist,
        maintainOffset=True
    )[0]

    wrist_offset = cmds.getAttr(
        constraint + ".offset"
    )[0]

    cmds.delete(constraint)


#match ik to fk
def match_controls():

    #match shoulder
    shoulder_constraint = cmds.orientConstraint(
        ik_shoulder,
        fk_shoulder,
        maintainOffset=False,
        offset=shoulder_offset
    )

    cmds.delete(shoulder_constraint)

    #match elbow
    elbow_rotation = cmds.getAttr(
        ik_elbow + ".rotateY"
    )

    cmds.setAttr(
        fk_elbow + ".rotateY",
        elbow_rotation
    )

    #match wrist
    wrist_constraint = cmds.orientConstraint(
        ik_wrist,
        fk_wrist,
        maintainOffset=False,
        offset=wrist_offset
    )

    cmds.delete(wrist_constraint)


#GUI
window = QtWidgets.QDialog()
window.setWindowTitle("IK to FK Tool")
window.setMinimumWidth(300)


#buttons
ik_shoulder_btn = QtWidgets.QPushButton("Add IK Shoulder")
ik_elbow_btn = QtWidgets.QPushButton("Add IK Elbow")
ik_wrist_btn = QtWidgets.QPushButton("Add IK Wrist")

fk_shoulder_btn = QtWidgets.QPushButton("Add FK Shoulder")
fk_elbow_btn = QtWidgets.QPushButton("Add FK Elbow")
fk_wrist_btn = QtWidgets.QPushButton("Add FK Wrist")

calibrate_btn = QtWidgets.QPushButton("Add Offset")
match_btn = QtWidgets.QPushButton("Match IK to FK")


#button connectors
ik_shoulder_btn.clicked.connect(ik_shoulder_store)
ik_elbow_btn.clicked.connect(ik_elbow_store)
ik_wrist_btn.clicked.connect(ik_wrist_store)

fk_shoulder_btn.clicked.connect(fk_shoulder_store)
fk_elbow_btn.clicked.connect(fk_elbow_store)
fk_wrist_btn.clicked.connect(fk_wrist_store)

calibrate_btn.clicked.connect(setup_controls)
match_btn.clicked.connect(match_controls)


#layout
layout = QtWidgets.QVBoxLayout()

layout.addWidget(ik_shoulder_btn)
layout.addWidget(ik_elbow_btn)
layout.addWidget(ik_wrist_btn)

layout.addWidget(fk_shoulder_btn)
layout.addWidget(fk_elbow_btn)
layout.addWidget(fk_wrist_btn)

layout.addWidget(calibrate_btn)
layout.addWidget(match_btn)

window.setLayout(layout)
window.show()