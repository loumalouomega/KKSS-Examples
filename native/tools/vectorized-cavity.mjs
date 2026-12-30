// Run from KKSS-Examples after staging Problemtypes and building mesh-host tests.
import assert from 'node:assert/strict';
import { createHash } from 'node:crypto';
import { readFileSync, writeFileSync } from 'node:fs';
import { createRequire } from 'node:module';
import path from 'node:path';

const load = createRequire(path.resolve(process.env.KKSS_ROOT ?? '../KKSS', 'mesh-host/out/index.js'));
const { fluid } = load('./problemtype/builtins/fluid.js');
const { parseMdpa } = load('./parser/mdpaParser.js');
const { generateCase } = load('./problemtype/generate.js');
const { defaultCaseState } = load('./problemtype/api.js');
const { serializeCase, parseCaseJson } = load('./problemtype/caseFile.js');

let baseline;
for (const backend of ['gpu', 'OpenMP']) {
  const id = 'vectorized_cavity_' + backend.toLowerCase();
  const dir = 'native/' + id + '/';
  const state = defaultCaseState(fluid.decl);
  Object.assign(state.values.problem, {
    strategy: 'vectorized', cfdBackend: backend, cfdPrecision: 'float32',
    timeStep: 0.1, endTime: 5, maxCfl: 0.75, maxFourier: 0.75,
    cfdIterations: 500, cfdTolerance: 0.001,
  });
  state.materials = [{
    smpPath: 'Fluid', lawId: 'newtonian_2d', values: { DENSITY: 1, DYNAMIC_VISCOSITY: 0.01 },
  }];
  // Apply the lid last so its velocity wins at the two shared corners.
  state.assignments = [
    ['parts', 'Fluid'], ['noSlip', 'Left'], ['noSlip', 'Right'], ['noSlip', 'Bottom'],
    ['velocityConstraints', 'Top', { value: [1, 0, 0], constrained: true }],
    ['pressureConstraints', 'TopRightCorner', { value: 0, constrained: true }],
  ].map(([conditionId, smpPath, values = {}]) => ({ conditionId, smpPath, values }));

  const mesh = readFileSync(dir + 'mesh.mdpa', 'utf8');
  const sidecar = serializeCase(state);
  const reopened = parseCaseJson(sidecar);
  assert.deepEqual(reopened.warnings, []);
  const g = await generateCase(fluid, parseMdpa(mesh), reopened.state, 'mesh');
  assert.deepEqual(g.warnings, []);
  const params = JSON.parse(g.projectParameters);
  assert.equal(params.problem_data.parallel_type, backend);
  assert.equal(params.modelers[0].parameters.input_filename, 'mesh');
  delete params.problem_data.parallel_type;
  const inputs = { mesh, params, materials: g.materials, driver: g.mainScript };
  if (baseline) assert.deepEqual(inputs, baseline);
  baseline = inputs;

  const files = {};
  for (const [name, data] of Object.entries({
    'mesh.mdpa': mesh, 'README.md': readFileSync(dir + 'README.md'),
    "model.step": readFileSync(dir + "model.step"),
    "model.step.parts.json": readFileSync(dir + "model.step.parts.json"),
    'mesh.kratoscase.json': sidecar, 'ProjectParameters.json': g.projectParameters,
    [g.materialsFileName]: g.materials, 'MainKratos.py': g.mainScript,
  })) {
    if (name !== 'mesh.mdpa' && name !== 'README.md') writeFileSync(dir + name, data);
    files[name] = createHash('sha256').update(data).digest('hex');
  }
  writeFileSync(dir + 'verification.json', JSON.stringify({
    case: id, title: 'Vectorized CFD · Lid-driven cavity (' + (backend === 'gpu' ? 'GPU' : backend) + ')',
    family: 'Fluid dynamics', scope: 'Case round trip and matched backend inputs only. No local vectorized solve.',
    files,
  }, null, 2) + '\n');
}
