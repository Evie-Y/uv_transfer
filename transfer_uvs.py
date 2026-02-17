#!/usr/bin/env python
#SETMODE 777

#----------------------------------------------------------------------------------------#
#------------------------------------------------------------------------------ HEADER --#

"""
:author:
    Evie

:synopsis:
    Allow rigging to add surfacing's UVs to their rigs
"""

#----------------------------------------------------------------------------------------#
#----------------------------------------------------------------------------- IMPORTS --#

# Built-In

# Third Party
import maya.cmds as cmds

# Internal

# External

#----------------------------------------------------------------------------------------#
#--------------------------------------------------------------------------- FUNCTIONS --#


#----------------------------------------------------------------------------------------#
#----------------------------------------------------------------------------- CLASSES --#

def add_skins():
    # select UVed skin then rigged ski nto trasfer UVs
    selection = cmds.ls(selection=True)
    count = len(selection)
    if count == 2:
        uv_skin = selection[0]
        rig_skin = selection[1]
        return uv_skin, rig_skin
    else:
        print("# Error: Make sure you select the skin with the UVs, then the rigged skin.")
        

def tsnfr_uv():
    # transfers UV attribute
    uv_skin, rig_skin = add_skins()
    cmds.transferAttributes(uv_skin, rig_skin, transferUVs=2, sampleSpace=4)

#----------------------------------------------------------------------------------------#
#-------------------------------------------------------------------------------- MAIN --#

def main():
    tsnfr_uv()

#----------------------------------------------------------------------------------------#
#----------------------------------------------------------------------- DEFAULT START --#

if __name__ == '__main__':
    main()

