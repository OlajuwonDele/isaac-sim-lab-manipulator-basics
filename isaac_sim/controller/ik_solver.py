import os
from typing import Optional

from isaacsim.core.prims import Articulation
from isaacsim.robot_motion.motion_generation import ArticulationKinematicsSolver, LulaKinematicsSolver


class KinematicsSolver(ArticulationKinematicsSolver):
    def __init__(self, robot_articulation: Articulation, end_effector_frame_name: Optional[str] = None) -> None:
        self._kinematics = LulaKinematicsSolver(
            robot_description_path="C:/Users/juwon/Documents/Robotics/TCD Research/Annin package/AR4 URDF JUWON DH2/AR4 Main DH.SLDASM/urdf/AR4 Main DH.SLDASM/robot_description.yaml",
            urdf_path="C:/Users/juwon/Documents/Robotics/TCD Research/Annin package/AR4 URDF JUWON DH2/AR4 Main DH.SLDASM/urdf/AR4 Main DH.SLDASM/AR4_usd_to_urdf.urdf",
        )
        
        print("Valid frame names at which to compute kinematics:", self._kinematics.get_all_frame_names())
        if end_effector_frame_name is None:
            end_effector_frame_name = "end_effector"
        ArticulationKinematicsSolver.__init__(self, robot_articulation, self._kinematics, end_effector_frame_name)
        return