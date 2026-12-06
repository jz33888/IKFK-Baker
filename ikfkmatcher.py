
import maya.cmds as cmds
from PySide6 import QtWidgets, QtCore

#variables
ik_shoulder = None
ik_elbow = None
ik_wrist = None
ik_pole_vector = None

fk_shoulder = None
fk_elbow = None
fk_wrist = None

shoulder_offset = None
ik_wrist_offset = None
fk_wrist_offset = None

joints = cmds.ls(type="joint")
curves = cmds.ls(type="nurbsCurve")

ik_joints = []
ik_controls = []
fk_controls = []
controls = []

#find ik joints
for joint in joints:
    if "ik" in joint.lower():
        ik_joints.append(joint)

#find ik and fk controls
for curve in curves:
    parent = cmds.listRelatives(curve, parent=True)

    if parent:
        control = parent[0]

        if control not in controls:
            controls.append(control)

        if "ik" in control.lower():
            if control not in ik_controls:
                ik_controls.append(control)

        if "fk" in control.lower():
            if control not in fk_controls:
                fk_controls.append(control)

#store ik shoulder
def ik_shoulder_find():
    global ik_shoulder
    ik_shoulder = ik_shoulder_dropdown.currentText()


#store ik elbow
def ik_elbow_find():
    global ik_elbow
    ik_elbow = ik_elbow_dropdown.currentText()

#store ik wrist
def ik_wrist_find():
    global ik_wrist
    ik_wrist = ik_wrist_dropdown.currentText()

#store ik pole vector
def ik_pole_vector_find():
    global ik_pole_vector
    ik_pole_vector = ik_pole_vector_dropdown.currentText()

#store fk shoulder
def fk_shoulder_find():
    global fk_shoulder
    fk_shoulder = fk_shoulder_dropdown.currentText()

#store fk elbow
def fk_elbow_find():
    global fk_elbow
    fk_elbow = fk_elbow_dropdown.currentText()

#store fk wrist
def fk_wrist_find():
    global fk_wrist
    fk_wrist = fk_wrist_dropdown.currentText()

#calculate offset
def calculate_offset():
    global shoulder_offset
    global ik_wrist_offset
    global fk_wrist_offset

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

    #ik wrist offset
    constraint = cmds.orientConstraint(
        ik_wrist,
        fk_wrist,
        maintainOffset=True
    )[0]

    ik_wrist_offset = cmds.getAttr(
        constraint + ".offset"
    )[0]

    cmds.delete(constraint)

    #fk wrist offset
    constraint = cmds.orientConstraint(
        fk_wrist,
        ik_wrist,
        maintainOffset=True
    )[0]

    fk_wrist_offset = cmds.getAttr(
        constraint + ".offset"
    )[0]

    cmds.delete(constraint)

#match ik to fk
def match_ik_to_fk():

    #match shoulder
    shoulder_constraint = cmds.orientConstraint(
        ik_shoulder,
        fk_shoulder,
        maintainOffset=False,
        offset=shoulder_offset
    )

    shoulder_rotation = cmds.getAttr(
        fk_shoulder + ".rotate"
    )[0]

    cmds.delete(shoulder_constraint)

    cmds.setAttr(
        fk_shoulder + ".rotate",
        *shoulder_rotation
    )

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
        offset=ik_wrist_offset
    )

    wrist_rotation = cmds.getAttr(
        fk_wrist + ".rotate"
    )[0]

    cmds.delete(wrist_constraint)

    cmds.setAttr(
        fk_wrist + ".rotate",
        *wrist_rotation
    )

#match fk to ik
def match_fk_to_ik():

    #match wrist translation
    wrist_position = cmds.xform(
        fk_wrist,
        query=True,
        worldSpace=True,
        translation=True
    )

    cmds.xform(
        ik_wrist,
        worldSpace=True,
        translation=wrist_position
    )

    #match wrist rotation
    wrist_constraint = cmds.orientConstraint(
        fk_wrist,
        ik_wrist,
        maintainOffset=False,
        offset=fk_wrist_offset
    )

    wrist_rotation = cmds.getAttr(
        ik_wrist + ".rotate"
    )[0]

    cmds.delete(wrist_constraint)

    cmds.setAttr(
        ik_wrist + ".rotate",
        *wrist_rotation
    )

    #match pole vector
    elbow_position = cmds.xform(
        fk_elbow,
        query=True,
        worldSpace=True,
        translation=True
    )

    cmds.xform(
        ik_pole_vector,
        worldSpace=True,
        translation=elbow_position
    )

#search dropdown
def search_dropdown(items, placeholder):

    dropdown = QtWidgets.QComboBox()
    dropdown.addItems(items)
    dropdown.setEditable(True)
    dropdown.setCurrentIndex(-1)
    dropdown.lineEdit().setPlaceholderText(placeholder)
    dropdown.setInsertPolicy(QtWidgets.QComboBox.NoInsert)

    completer = QtWidgets.QCompleter(items, dropdown)
    completer.setCaseSensitivity(QtCore.Qt.CaseInsensitive)
    completer.setFilterMode(QtCore.Qt.MatchContains)

    dropdown.setCompleter(completer)

    return dropdown

#GUI
window = QtWidgets.QDialog()
window.setWindowTitle("IK to FK Tool")
window.setMinimumWidth(300)

#dropdowns
ik_shoulder_dropdown = search_dropdown(
    ik_joints, "Find IK Shoulder"
)

ik_elbow_dropdown = search_dropdown(
    ik_joints, "Find IK Elbow"
)

ik_wrist_dropdown = search_dropdown(
    ik_controls, "Find IK Wrist"
)

ik_pole_vector_dropdown = search_dropdown(
    controls, "Find IK Pole Vector"
)

fk_shoulder_dropdown = search_dropdown(
    fk_controls, "Find FK Shoulder"
)

fk_elbow_dropdown = search_dropdown(
    fk_controls, "Find FK Elbow"
)

fk_wrist_dropdown = search_dropdown(
    fk_controls, "Find FK Wrist"
)

#buttons
offset_btn = QtWidgets.QPushButton("Add Offset")
match_btn = QtWidgets.QPushButton("Match IK to FK")
match_fk_btn = QtWidgets.QPushButton("Match FK to IK")

#dropdown connectors
ik_shoulder_dropdown.currentTextChanged.connect(ik_shoulder_find)
ik_elbow_dropdown.currentTextChanged.connect(ik_elbow_find)
ik_wrist_dropdown.currentTextChanged.connect(ik_wrist_find)
ik_pole_vector_dropdown.currentTextChanged.connect(ik_pole_vector_find)

fk_shoulder_dropdown.currentTextChanged.connect(fk_shoulder_find)
fk_elbow_dropdown.currentTextChanged.connect(fk_elbow_find)
fk_wrist_dropdown.currentTextChanged.connect(fk_wrist_find)

#button connectors
offset_btn.clicked.connect(calculate_offset)
match_btn.clicked.connect(match_ik_to_fk)
match_fk_btn.clicked.connect(match_fk_to_ik)

#layout
layout = QtWidgets.QVBoxLayout()

layout.addWidget(ik_shoulder_dropdown)
layout.addWidget(ik_elbow_dropdown)
layout.addWidget(ik_wrist_dropdown)
layout.addWidget(ik_pole_vector_dropdown)

layout.addWidget(fk_shoulder_dropdown)
layout.addWidget(fk_elbow_dropdown)
layout.addWidget(fk_wrist_dropdown)

layout.addWidget(offset_btn)
layout.addWidget(match_btn)
layout.addWidget(match_fk_btn)

window.setLayout(layout)
window.show()
