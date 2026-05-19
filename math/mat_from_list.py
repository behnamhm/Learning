import maya.cmds as mc

import maya.api.OpenMaya as om
origin = om.MVector(mc.xform('pSphere5', q=True, t=True))
firstVec = om.MVector(mc.xform('pSphere1', q=True, t=True))
secondVec = om.MVector(mc.xform('pSphere2', q=True, t=True))
thirdVec = om.MVector(mc.xform('pSphere3', q=True, t=True))
forthMat = om.MMatrix(mc.xform('pSphere4', q=True, m=True))
firstone =  firstVec - origin
print(list(firstone))
secondone = secondVec - origin
thirdone = thirdVec  - origin


final_mat = list(firstone) + [0] + list(secondone) + [0] + list(thirdone) + [0, 0, 0, 0, 1]
final_mat = om.MMatrix(final_mat)

mc.xform('pSphere4', m=final_mat )