import maya.cmds as mc
import maya.OpenMaya as om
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


not_deformed = [3.0, 3.0, 3.0, 3.0, 3.0, 3.0, 3.0, 3.0]
subs = []

deformed = []
mesh_fn = om.MFnMesh(dag)
num_vert = mesh_fn.numVertices()
colors = om.MColorArray()
vertex_idx_list = om.MIntArray()
colors.setLength(num_vert)
vertex_idx_list.setLength(num_vert)
print(not_deformed)
while not meshVertIterator.isDone():
    i = meshVertIterator.index()
    mesh_normal = om.MVectorArray()
    meshVertIterator.getNormals(mesh_normal)
    meshVertIterator.getConnectedEdges(edge_Indices)
    lengthUtil = om.MScriptUtil()
    doublePtr = lengthUtil.asDoublePtr()
    sumLength = 0
    for j in edge_Indices:
        meshEdgeIterator.setIndex(j, edegeItems)
        meshEdgeIterator.getLength(doublePtr)
        length = om.MScriptUtil.getDouble(doublePtr)
        sumLength += length
    deformed.append(sumLength)
    sub = (not_deformed[i] - deformed[i]) / not_deformed[i]
    squash = sub if sub > 0 else 0
    stretch =  sub * -1 if sub < 0 else 0
    my_color = [squash, 0, stretch]
    subs.append(sub)
    colors.set(om.MColor(my_color[0], my_color[1], my_color[2]), i)
    vertex_idx_list[i] = i    
    
    meshVertIterator.next()
    

print(deformed)
 
print(subs)








    
mesh_fn.setVertexColors(colors, vertex_idx_list)    
 
    
    
    
    
    