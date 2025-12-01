from vtk import *
from PyQt5.QtWidgets import *

class CommandSliceSelect(object):
    
    # Constructor
    def __init__(self) -> None:
        super().__init__()
        self.imagePlaneWidgets = [vtkImagePlaneWidget(), vtkImagePlaneWidget(), vtkImagePlaneWidget()]
        self.resliceCursorWidgets = [vtkResliceCursorWidget(), vtkResliceCursorWidget(), vtkResliceCursorWidget()]
        self.sliders = [QSlider(), QSlider(), QSlider()]
        self.resliceCursor = None
        
    def __call__(self, caller, ev) -> None:
               
        # If the reslice cursor has changed, update it on the 3D widget and the slice sliders
        if isinstance(caller,vtkResliceCursorWidget):
            rcw = caller
        else:
            rcw = None
            
        if rcw:
            rep_x = rcw.GetRepresentation()
            if  isinstance(rep_x, vtkResliceCursorLineRepresentation):
                rep = vtkResliceCursorLineRepresentation.SafeDownCast(rep_x)
                rc = rep.GetResliceCursorActor().GetCursorAlgorithm().GetResliceCursor()
                # 确保 self.resliceCursor 被正确初始化
                if self.resliceCursor is None:
                    self.resliceCursor = rc
                for i in range(0,3):
                    # Update the image plane widget from the reslice cursor
                    poly_data_algo = self.imagePlaneWidgets[i].GetPolyDataAlgorithm()
                    poly_data_algo.SetNormal(rc.GetPlane(i).GetNormal())
                    poly_data_algo.SetCenter(rc.GetPlane(i).GetOrigin())
                    self.imagePlaneWidgets[i].UpdatePlacement() # This is necessary to update the image plane widget

                    # Update sliders
                    self.sliders[i].setValue(int(self.resliceCursor.GetCenter()[i]))
