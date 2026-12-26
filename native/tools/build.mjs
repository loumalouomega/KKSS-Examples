// Adapt upstream Kratos inputs to project-local KKSS problemtypes and saved cases.
// Run from KKSS-Examples with KKSS_TUTORIAL_PYTHON pointing at the Kratos interpreter.
import fs from 'node:fs';
import { execFileSync } from 'node:child_process';
import path from 'node:path';
import { pathToFileURL } from 'node:url';

const root = path.resolve('native');
const imports = path.resolve('examples/kratos-upstream');
const kkss = path.resolve(process.env.KKSS_ROOT ?? '../KKSS');
const { servers } = await import(pathToFileURL(path.join(kkss, 'tools/tutorials/mcp.mjs')));
const input = (file) =>
  fs
    .readFileSync(file, 'utf8')
    .replaceAll('LineNormalFluidFlux', 'LineNormalLiquidFlux')
    .replaceAll('UPw', 'UPl')
    .replaceAll('U_Pw', 'U_Pl')
    .replaceAll('WATER_PRESSURE', 'LIQUID_PRESSURE')
    .replaceAll('NORMAL_FLUID_FLUX', 'NORMAL_LIQUID_FLUX');
const read = (file) => JSON.parse(input(file).replace(/\/\/[^\n]*/g, ''));
const write = (file, data) => fs.writeFileSync(file, JSON.stringify(data, null, 2) + '\n');
const field = (id, value) => ({ id, label: id.replaceAll('_', ' '), type: typeof value === 'boolean' ? 'bool' : typeof value, default: value });
const stages = {
  structure: 'StructuralMechanicsApplication.structural_mechanics_analysis',
  soil: 'PoromechanicsApplication.poromechanics_analysis',
  water: 'ShallowWaterApplication.shallow_water_analysis',
  fluid: 'FluidDynamicsApplication.fluid_dynamics_analysis',
  airfoil: 'CompressiblePotentialFlowApplication.potential_flow_analysis',
};
const structuralBenchmarks = [
  ['beam_nonlinear_cantilever3D_bathe', 'structure', 3, ['DISPLACEMENT', 'ROTATION', 'REACTION']],
  ['truss_snap_through', 'structure', 10, ['DISPLACEMENT', 'REACTION']],
];
const flowSources = {
  mac_donald_shock: 'shallow_water/validation',
  backward_step: 'shallow_water/validation',
  compressible_sod_shock_tube: 'fluid_dynamics/validation',
  fluid_pumping_2D: 'poromechanics/use_cases',
};
const jobs = [
  ['mac_donald_shock', 'water', 100, ['HEIGHT', 'FREE_SURFACE_ELEVATION', 'VELOCITY', 'TOPOGRAPHY']],
  ['backward_step', 'water', 20, ['FREE_SURFACE_ELEVATION', 'HEIGHT', 'VELOCITY']],
  ['compressible_sod_shock_tube', 'fluid', 2, ['DENSITY', 'PRESSURE', 'MOMENTUM', 'TOTAL_ENERGY']],
  ['fluid_pumping_2D', 'soil', 5, ['LIQUID_PRESSURE', 'DISPLACEMENT']],
  ...structuralBenchmarks,
  ['beam_eigenvalue_analysis', 'structure', 1, ['DISPLACEMENT']],
  ['beam_nonlinear_cantilever', 'structure', 100, ['DISPLACEMENT', 'ROTATION']],
  ['beam_roll_up', 'structure', 25, ['DISPLACEMENT', 'ROTATION']],
  ['body_fitted_cylinder_100Re', 'fluid', 15, ['VELOCITY', 'PRESSURE']],
  ['low_mach_thermally_driven_cavity', 'fluid', 10, ['TEMPERATURE', 'VELOCITY', 'PRESSURE']],
  [
    'naca0012_potential_incompressible_flow',
    'airfoil',
    1,
    ['VELOCITY_POTENTIAL', 'AUXILIARY_VELOCITY_POTENTIAL'],
  ],
  ['naca0012_transonic_scheme', 'airfoil', 1, ['VELOCITY_POTENTIAL', 'AUXILIARY_VELOCITY_POTENTIAL']],
  ['consolidation_2D', 'soil', 5, ['DISPLACEMENT', 'LIQUID_PRESSURE']],
  ['undrained_soil_column_2D', 'soil', 5, ['DISPLACEMENT', 'LIQUID_PRESSURE']],
  ['press_fit', 'structure', 50, ['DISPLACEMENT', 'REACTION', 'WEIGHTED_GAP'], '2D'],
  ['press_fit', 'structure', 10, ['DISPLACEMENT', 'REACTION', 'WEIGHTED_GAP'], '3D'],
  ['double_arch', 'structure', 1, ['DISPLACEMENT', 'REACTION', 'WEIGHTED_GAP']],
  ['shallow_ironing_3D', 'structure', 1, ['DISPLACEMENT', 'REACTION', 'WEIGHTED_GAP']],
  ['hertz', 'structure', 1, ['DISPLACEMENT', 'REACTION', 'WEIGHTED_GAP']],
  ['self_contact', 'structure', 1, ['DISPLACEMENT', 'REACTION', 'WEIGHTED_GAP']],
  ['solitary_wave', 'water', 50, ['FREE_SURFACE_ELEVATION', 'VELOCITY', 'TOPOGRAPHY']],
];

// These functions are serialized into the KKSS authoring sandbox. They have no filesystem access.
function register(spec) {
  const copy = (v) => JSON.parse(JSON.stringify(v));
  defineProblemtype(spec.decl, {
    solverSettings(values, ctx) {
      const solver = copy(spec.solver);
      if (solver.model_import_settings?.input_type === 'mdpa')
        solver.model_import_settings.input_filename = ctx.mdpaStem;
      if (values.timeStep !== undefined) (solver.time_stepping ?? solver).time_step = values.timeStep;
      if (values.courant_number !== undefined) solver.time_stepping.courant_number = values.courant_number;
      if (values.stabilization_factor !== undefined) solver.stabilization_factor = values.stabilization_factor;
      if (solver.eigensolver_settings) solver.eigensolver_settings.number_of_eigenvalues = values.modes;
      if (spec.friction && values.frictional) {
        solver.contact_settings = copy(spec.friction.settings);
        solver.convergence_criterion = spec.friction.criterion;
      }
      return solver;
    },
    materialsDocument(ctx) {
      return {
        properties: ctx.materials.map((a) => {
          const prop = copy(spec.properties[a.lawId]);
          prop.model_part_name = ctx.modelPartName + '.' + a.smpPath.replaceAll('/', '.');
          Object.assign(prop.Material.Variables, a.values);
          return prop;
        }),
      };
    },
    postProcess(doc, ctx) {
      if (spec.soil) doc.problem_data.fracture_utility = false;
      if (spec.cavity) doc.analysis_stage = 'cavity_analysis';
      const processes = {};
      for (const [list, entries] of Object.entries(spec.layout)) {
        const assigned = [...(doc.processes[list] ?? [])];
        processes[list] = entries
          .map((fixed) => fixed ?? assigned.shift())
          .filter(Boolean)
          .concat(assigned);
      }
      doc.processes = processes;
      for (const { index, key, id } of spec.initialFields ?? [])
        processes.initial_conditions_process_list[index].Parameters[key] = ctx.values[id];
      if (spec.modelers) {
        doc.modelers = copy(spec.modelers);
        for (const m of doc.modelers) (m.parameters ?? m.Parameters).input_filename = ctx.mdpaStem;
      }
      if (spec.airfoil)
        doc.output_processes.vtk_output[0].Parameters.nodal_data_value_variables = [
          'PRESSURE_COEFFICIENT',
          'VELOCITY',
        ];
      if (spec.contact) {
        const vtk = doc.output_processes.vtk_output[0].Parameters;
        vtk.nodal_data_value_variables = ['AUGMENTED_NORMAL_CONTACT_PRESSURE'];
        vtk.nodal_flags = ['ACTIVE', 'MASTER', 'SLAVE'];
        const contact = doc.solver_settings.contact_settings;
        if (spec.friction && contact.mortar_type === 'ALMContactFrictional') {
          const process = copy(spec.friction.process);
          process.Parameters.friction_coefficients = { 0: ctx.values.friction_coefficient };
          doc.processes.contact_process_list = [process];
          vtk.nodal_flags.push('SLIP');
          vtk.nodal_solution_step_data_variables.push('WEIGHTED_SLIP');
        }
      }
      if (spec.eigen) doc.output_processes = {};
      return doc;
    },
  });
}

function adaptRollUp(data, materials) {
  // Kratos 5.2 used a handwritten time loop to apply POINT_MOMENT_Z = 25000*t.
  const solver = data.solver_settings;
  Object.assign(solver, { model_part_name: 'Structure', domain_size: 3, time_stepping: { time_step: 1 } });
  delete solver.linear_solver_settings;
  delete solver.problem_domain_sub_model_part_list;
  delete solver.processes_sub_model_part_list;
  for (const { Parameters: p } of data.constraints_process_list)
    p.model_part_name = 'Structure.' + p.model_part_name;
  data.processes = {
    constraints_process_list: data.constraints_process_list,
    loads_process_list: [
      {
        python_module: 'assign_vector_variable_process',
        kratos_module: 'KratosMultiphysics',
        process_name: 'AssignVectorVariableProcess',
        Parameters: {
          model_part_name: 'Structure.PointLoad3D_neumann',
          variable_name: 'POINT_MOMENT',
          constrained: false,
          value: [0, 0, '25000*t'],
        },
      },
    ],
  };
  const prop = materials.properties[0];
  prop.model_part_name = 'Structure.Parts_structure';
  prop.Material.Variables = Object.fromEntries(
    Object.entries(prop.Material.Variables).map(([k, v]) => [k.split('.').at(-1), v]),
  );
}

async function build(mcp, [source, family, interval, nodalDefaults, variant = '']) {
  const id = source + (variant ? '_' + variant : '');
  const dir = path.join(root, id);
  const contact = ['double_arch', 'hertz', 'shallow_ironing_3D'].includes(source);
  const structural = structuralBenchmarks.some(([name]) => name === source);
  const external = flowSources[source] ?? (contact ? 'contact_structural_mechanics/validation'
    : structural ? 'structural_mechanics/validation' : null);
  const src = external
    ? path.resolve(process.env.KRATOS_EXAMPLES ?? '../Examples', external, source, 'source')
    : path.join(imports, source, 'source', variant);
  // Displacement control follows the unstable branch through both limit points.
  const parameters = source === 'truss_snap_through' ? 'ProjectParametersDisplacementControl.json' : 'ProjectParameters.json';
  const data = read(path.join(src, parameters));
  const solver = data.solver_settings;
  if (structural) solver.compute_reactions = true;
  // Adding 0.005 repeatedly falls just short of 2.2 and causes a 441st increment.
  if (source === 'truss_snap_through') solver.time_stepping.time_step = 0.005000000000001;
  if (source === 'mac_donald_shock') {
    solver.maximum_iterations = 35;
    solver.time_stepping.courant_number = 0.9;
  }
  if (source === 'compressible_sod_shock_tube') solver.time_stepping.CFL_number = 0.35;
  const stem =
    solver.model_import_settings?.input_filename ?? data.modelers?.[0]?.parameters?.input_filename ?? data.modelers?.[0]?.Parameters?.input_filename ?? source;
  const materialsFileName = solver.material_import_settings?.materials_filename ?? 'Materials.json';
  const materials = solver.material_import_settings
    ? read(path.join(src, materialsFileName))
    : { properties: [] };
  if (id === 'beam_roll_up') adaptRollUp(data, materials);
  // Keep EI and mass per length fixed while suppressing rotary inertia in the Euler-Bernoulli benchmark.
  if (solver.eigensolver_settings) {
    const v = materials.properties[0].Material.Variables;
    v.YOUNG_MODULUS *= 1e8;
    for (const key of ['I22', 'I33', 'TORSIONAL_INERTIA']) v[key] /= 1e8;
  }
  if (family === 'soil') {
    for (const {
      Material: { Variables: v },
    } of materials.properties) {
      for (const [old, key] of Object.entries({
        BULK_MODULUS_FLUID: 'BULK_MODULUS_LIQUID',
        DENSITY_WATER: 'DENSITY_LIQUID',
        DYNAMIC_VISCOSITY: 'DYNAMIC_VISCOSITY_LIQUID',
      })) {
        v[key] = v[old];
        delete v[old];
      }
    }
    solver.newmark_theta_u = solver.newmark_theta_p = solver.newmark_theta;
    delete solver.newmark_theta;
  }
  if (source === 'fluid_pumping_2D') {
    // Pre-existing fractures only. Retain the initial tangent of the original
    // bilinear law without activating its damage branch on the coarser mesh.
    for (const { Material: material } of materials.properties) {
      if (material.constitutive_law.name !== 'BilinearCohesive2DLaw') continue;
      const v = material.Variables;
      const stiffness = v.YIELD_STRESS / (v.CRITICAL_DISPLACEMENT * v.DAMAGE_THRESHOLD);
      material.constitutive_law.name = 'ElasticCohesive2DLaw';
      Object.assign(v, { NORMAL_STIFFNESS: stiffness, SHEAR_STIFFNESS: stiffness, PENALTY_STIFFNESS: 1 });
      for (const key of ['DAMAGE_THRESHOLD', 'CRITICAL_DISPLACEMENT', 'YIELD_STRESS', 'FRICTION_COEFFICIENT',
        'FRACTURE_ENERGY', 'SHEAR_FRACTURE_ENERGY', 'STATE_VARIABLE', 'TAU', 'CURVE_FITTING_ETA']) delete v[key];
    }
  }
  if (source === 'self_contact') {
    solver.time_stepping = { time_step: 0.54 };
    solver.max_iteration = 30;
    const p = data.processes.contact_process_list[0].Parameters;
    p.assume_master_slave = { 0: p.contact_model_part[1] };
    p.contact_model_part = { 0: Object.values(p.contact_model_part).flat() };
  }
  if (source === 'body_fitted_cylinder_100Re') {
    const drag = Object.values(data.processes)
      .flat()
      .find((p) => p.python_module.includes('drag'));
    drag.python_module = 'compute_body_fitted_flow_forces_and_moments_process';
    drag.process_name = 'ComputeBodyFittedFlowForcesAndMomentsProcess';
    drag.Parameters.write_forces_output_file = drag.Parameters.write_drag_output_file;
    drag.Parameters.print_to_screen = drag.Parameters.print_drag_to_screen;
    delete drag.Parameters.write_drag_output_file;
    delete drag.Parameters.print_drag_to_screen;
  }
  if (source === 'press_fit' || source === 'self_contact' || source.startsWith('low_mach')) {
    solver.linear_solver_settings = { solver_type: 'LinearSolversApplication.sparse_lu' };
    if (source === 'press_fit') solver.max_iteration = 40;
  }
  if (solver.linear_solver_settings?.solver_type.endsWith('pardiso_lu'))
    solver.linear_solver_settings.solver_type = 'LinearSolversApplication.sparse_lu';
  solver.echo_level = 0;
  const modelPartName = solver.model_part_name;
  // Stop before steps with loss of contact convergence on Kratos 10.4.3.
  if (source === 'press_fit') data.problem_data.end_time = variant === '2D' ? 0.38 : 0.35;
  if (contact) {
    solver.linear_solver_settings = { solver_type: 'LinearSolversApplication.sparse_lu' };
    solver.residual_relative_tolerance = 1e-10;
    if (source === 'double_arch') {
      data.problem_data.end_time = 0.0015;
      for (const prop of materials.properties) delete prop.Material.Variables.FRICTION_COEFFICIENT;
    } else if (source === 'shallow_ironing_3D') {
      // Preserve the original rates, switching from indentation to sliding at 0.025.
      const [, press, slide] = data.processes.constraints_process_list;
      press.Parameters.interval[1] = slide.Parameters.interval[0] = 0.025;
      slide.Parameters.value = ['t-0.025', -0.025, 0];
      data.problem_data.end_time = 0.075;
    } else {
      solver.max_iteration = 30;
      solver.time_stepping.time_step = 1;
    }
  }
  const fields = [field('endTime', data.problem_data.end_time)];
  if (source === 'double_arch') fields.push(field('frictional', false), field('friction_coefficient', 0.5));
  const dt = (solver.time_stepping ?? solver).time_step;
  if (dt && !(flowSources[source] && solver.time_stepping?.automatic_time_step)) fields.push(field('timeStep', dt));
  if (solver.eigensolver_settings)
    fields.push(field('modes', solver.eigensolver_settings.number_of_eigenvalues));
  const decl = {
    id: 'example_' + id,
    name: id.replaceAll('_', ' '),
    modelPartName,
    materialsFileName,
    analysisStage: 'KratosMultiphysics.' + stages[family],
    domainSizes: [solver.domain_size],
    sections: [{ id: 'problem', label: 'Analysis', fields }],
    conditions: [],
    materialLaws: [],
    output: { nodalDefaults },
  };
  const spec = {
    decl,
    solver,
    modelers: data.modelers,
    layout: {},
    properties: {},
    airfoil: family === 'airfoil',
    eigen: !!solver.eigensolver_settings,
  };
  if (flowSources[source] && family === 'water') {
    fields.push(field('courant_number', solver.time_stepping.courant_number));
    if (solver.stabilization_factor !== undefined) fields.push(field('stabilization_factor', solver.stabilization_factor));
  }
  if (source === 'backward_step' || source === 'compressible_sod_shock_tube') {
    spec.initialFields = data.processes.initial_conditions_process_list.map(({ Parameters: p }, index) => {
      const key = source === 'backward_step' ? 'maximum_perturbation_value' : 'value';
      const id = key === 'value' ? 'initial_' + p.variable_name.toLowerCase() : key;
      fields.push(field(id, p[key]));
      return { index, key, id };
    });
  }
  if (contact) spec.contact = true;
  if (source === 'double_arch') {
    const friction = read(path.join(src, 'ProjectParameters_frictional.json'));
    spec.friction = {
      settings: friction.solver_settings.contact_settings,
      criterion: friction.solver_settings.convergence_criterion,
      process: friction.processes.contact_process_list[0],
    };
  }
  spec.soil = family === 'soil';
  spec.cavity = source.startsWith('low_mach');
  const assignments = [],
    assignedMaterials = [];
  for (const [list, processes] of Object.entries(data.processes)) {
    spec.layout[list] = processes.map((process) => {
      const p = process.Parameters;
      if (p) delete p.mesh_id;
      if (!p?.model_part_name?.startsWith(modelPartName + '.')) return process;
      const smpPath = p.model_part_name.slice(modelPartName.length + 1).replaceAll('.', '/');
      p.model_part_name = '$path';
      const conditionId = 'bc' + assignments.length;
      const values = {};
      for (const key of ['value', 'modulus', 'angle_of_attack', 'mach_infinity', 'free_stream_density']) {
        if (key === 'value' && Array.isArray(p.value)) {
          p.value = p.value.map((v, i) => {
            if (!['number', 'string'].includes(typeof v)) return v;
            const component = 'value_' + 'xyz'[i];
            values[component] = v;
            return '$field:' + component;
          });
          continue;
        }
        if (!['number', 'string'].includes(typeof p[key])) continue;
        values[key] = p[key];
        p[key] = '$field:' + key;
      }
      decl.conditions.push({
        id: conditionId,
        label: (p.variable_name ?? process.python_module) + ' · ' + smpPath,
        list,
        target: 'any',
        fields: Object.entries(values).map(([k, v]) => field(k, v)),
        processTemplate: process,
      });
      assignments.push({ conditionId, smpPath, values });
      return null;
    });
  }
  for (const prop of materials.properties) {
    if (!prop.Material) continue;
    const lawId = 'material' + prop.properties_id;
    const smpPath = prop.model_part_name.slice(modelPartName.length + 1);
    const values = Object.fromEntries(
      Object.entries(prop.Material.Variables).filter(([, v]) => typeof v === 'number'),
    );
    decl.materialLaws.push({
      id: lawId,
      name: prop.Material.constitutive_law?.name ?? '',
      variables: Object.entries(values).map(([k, v]) => field(k, v)),
    });
    spec.properties[lawId] = prop;
    assignedMaterials.push({ lawId, smpPath, values });
  }
  const ptDir = path.join(dir, '.kratos/problemtypes');
  fs.mkdirSync(ptDir, { recursive: true });
  fs.writeFileSync(
    path.join(ptDir, 'example.js'),
    '// Generated by native/tools/build.mjs from Kratos Examples. See ../NOTICE.md.\n' +
      register.toString() +
      '\nregister(' +
      JSON.stringify(spec, null, 2) +
      ');\n',
  );
  const meshPath = path.join(dir, 'mesh.mdpa');
  const sourceMesh = path.join(src, stem + '.mdpa');
  const compact = flowSources[source] && source !== 'mac_donald_shock';
  const raw = compact
    ? execFileSync(process.env.KKSS_TUTORIAL_PYTHON ?? 'python3', [path.join(root, 'tools', 'flow_mesh.py'), source], { encoding: 'utf8' })
    : contact && source !== 'double_arch'
    ? execFileSync(process.env.KKSS_TUTORIAL_PYTHON ?? 'python3', [path.join(root, 'tools', source === 'hertz' ? 'hertz.py' : 'ironing.py'), sourceMesh], { encoding: 'utf8' })
    : input(sourceMesh);
  let mesh = raw
    .replace(/\/\/[^\n]*/g, '')
    .replace(/[ \t]+$/gm, '')
    .replaceAll('\r', '');
  // The old poromechanics MDPA duplicated the JSON material with obsolete keys.
  if (family === 'soil' && !compact)
    mesh = mesh.replace(/Begin Properties 1[^]*?End Properties/, 'Begin Properties 1\nEnd Properties');
  fs.writeFileSync(meshPath, mesh.trimEnd() + '\n');
  const workspaceDirs = [dir];
  const { defaultState: state } = await mcp.call('mesh__problemtype_describe', {
    problemtype: decl.id,
    workspaceDirs,
  });
  Object.assign(state, { assignments, materials: assignedMaterials });
  Object.assign(state.output, { interval, controlType: 'step', format: 'ascii' });
  write(path.join(dir, 'mesh.kratoscase.json'), state);
  const result = await mcp.call('mesh__case_validate', { meshPath, workspaceDirs });
  if (!result.ok) throw new Error(JSON.stringify(result.issues));
  console.log(id, result.ok, result.issues?.slice(0, 3));
  await mcp.call('mesh__case_generate', { meshPath, workspaceDirs });
}
for (const name of process.argv.slice(2)) {
  if (!jobs.some(([source]) => name === source)) throw Error('Unknown source: ' + name);
}
const mcp = await servers();
try {
  for (const job of jobs) {
    if (process.argv.length > 2 && !process.argv.slice(2).includes(job[0])) continue;
    // A normal archive rebuild needs no external source checkout.
    if (process.argv.length === 2 && !process.env.KRATOS_EXAMPLES && !fs.existsSync(path.join(imports, job[0]))) continue;
    try {
      await build(mcp, job);
    } catch (e) {
      console.error(job[0], e.message.slice(0, 400));
      process.exitCode = 1;
    }
  }
} finally {
  await mcp.close();
}
