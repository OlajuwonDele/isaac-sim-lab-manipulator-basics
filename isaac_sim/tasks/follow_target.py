from typing import Optional

import isaacsim.core.api.tasks as tasks
import numpy as np
from isaacsim.core.utils.stage import add_reference_to_stage
from isaacsim.robot.manipulators.grippers import ParallelGripper
from isaacsim.robot.manipulators.manipulators import SingleManipulator
from isaacsim.storage.native import get_assets_root_path


# Inheriting from the base class Follow Target
class FollowTarget(tasks.FollowTarget):
    def __init__(
        self,
        name: str = "ar4_follow_target",
        target_prim_path: Optional[str] = None,
        target_name: Optional[str] = None,
        target_position: Optional[np.ndarray] = None,
        target_orientation: Optional[np.ndarray] = None,
        offset: Optional[np.ndarray] = None,
    ) -> None:
        tasks.FollowTarget.__init__(
            self,
            name=name,
            target_prim_path=target_prim_path,
            target_name=target_name,
            target_position=target_position,
            target_orientation=target_orientation,
            offset=offset,
        )
        return

    def set_robot(self) -> SingleManipulator:

        assets_root_path = get_assets_root_path()
        if assets_root_path is None:
            raise Exception("Could not find Isaac Sim assets folder")
        asset_path = ("C:/Users/juwon/Documents/Robotics/TCD Research/Annin package/AR4 URDF JUWON DH2/AR4 Main DH.SLDASM/urdf/AR4 Main DH.SLDASM/AR4 Main DH.SLDASM.usd")
        add_reference_to_stage(usd_path=asset_path, prim_path="/AR4_Main_DH_SLDASM")

        # define the manipulator
        manipulator = SingleManipulator(
            prim_path="/AR4_Main_DH_SLDASM",
            name="AR4_Main_DH_SLDASM",
            end_effector_prim_path="/AR4_Main_DH_SLDASM/end_effector",
        )
        return manipulator