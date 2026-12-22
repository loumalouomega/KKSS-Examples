"""Supply the initial temperature history required by the low-Mach pressure integral."""
import KratosMultiphysics as KM
from KratosMultiphysics.FluidDynamicsApplication.fluid_dynamics_analysis import FluidDynamicsAnalysis


class CavityAnalysis(FluidDynamicsAnalysis):
    def ModifyAfterSolverInitialize(self):
        super().ModifyAfterSolverInitialize()
        regions = [('FluidModelPart.FluidParts_Fluid', 600.0)]
        conditions = self.project_parameters['processes']['boundary_conditions_process_list']
        for i in range(conditions.size()):
            entry = conditions[i]
            params = entry['Parameters']
            if params.Has('variable_name') and params['variable_name'].GetString() == 'TEMPERATURE':
                regions.append((params['model_part_name'].GetString(), params['value'].GetDouble()))
        for name, value in regions:
            part = self.model[name]
            for node in part.Nodes:
                for step in range(part.GetBufferSize()):
                    node.SetSolutionStepValue(KM.TEMPERATURE, step, value)
