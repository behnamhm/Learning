import maya.cmds as mc
import maya.OpenMaya as om
from decimal import Decimal
sel = om.MSelectionList()
sel.add('pCube1')
dag = om.MDagPath()
sel.getDagPath(0, dag)

meshVertIterator = om.MItMeshVertex(dag)
meshEdgeIterator = om.MItMeshEdge (dag)

edge_Indices = om.MIntArray()
avgUtil = om.MScriptUtil()
avgUtil.createFromInt(0)
edegeItems = avgUtil.asIntPtr()

edge_lengthes = []
while not meshVertIterator.isDone():
    meshVertIterator.getConnectedEdges(edge_Indices)
    lengthUtil = om.MScriptUtil()
    doublePtr = lengthUtil.asDoublePtr()
    sumLength = 0
    for i in edge_Indices:
        meshEdgeIterator.setIndex(i, edegeItems)
        meshEdgeIterator.getLength(doublePtr)
        length = om.MScriptUtil.getDouble(doublePtr)
        sumLength += length
    edge_lengthes.append(sumLength)   
    
    meshVertIterator.next()
    
print(edge_lengthes)
    