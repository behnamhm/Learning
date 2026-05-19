import maya.cmds as mc
import maya.OpenMaya as om

sel = om.MSelectionList()
sel.add('pCube1')
dag = om.MDagPath()
sel.getDagPath(0, dag)

meshIterator = om.MItMeshVertex(dag)

vertItems = om.MIntArray()
while not meshIterator.isDone():
    meshIterator.getConnectedEdges(vertItems)
    print(vertItems)
    meshIterator.next()