// Run from KKSS-Examples after npm run build:tests in the sibling mesh checkout and building KKSS.
import fs from 'node:fs';
import path from 'node:path';
import { pathToFileURL } from 'node:url';
const kkss = path.resolve(process.env.KKSS_ROOT ?? '../KKSS');
const load = (p) => import(pathToFileURL(path.join(kkss, p)));
const { servers } = await load('tools/tutorials/mcp.mjs');
const { profile, combine, rectangle } = await load('mesh/out/problemtype/sections/profile.js');
const ipe = profile('I', 100, 200, 5.6, 8.5, 'IPE 200');
const bar = profile('Rectangle', 100, 200);
const box = combine(profile('Rectangle', 160, 250), rectangle(130, 210), 0, 'cut');
const cases = [
  ['cantilever', bar, 2, 2, 'Compare the tip displacement with bending plus shear compliance.'],
  ['supported', ipe, 2, 6, 'Inspect the midspan bending peak and the shear reversal under a centre load.'],
  ['deep', profile('Rectangle', 200, 500), 2, 1, 'Compare the shear contribution with the slender cantilever.'],
  ['shaft', profile('Circle', 100, 100), 3, 2, 'Compare end rotation with TL/GJ under a pure 1 kN·m torque.'],
  ['portal', ipe, 2, 8, 'Follow axial force through the two columns and compare knee moments.'],
  [
    'reinforced',
    profile('RC rectangle', 300, 500),
    2,
    4,
    'Inspect steel and concrete stresses for an uncracked, perfectly bonded section.',
  ],
  ['box', box, 3, 3, 'Inspect combined axial stress and bending in a hollow custom section.'],
  [
    'large_rotation',
    bar,
    2,
    4,
    'Requires a recent Kratos with NonLinearTimoshenkoBeamElement2D2N. Inspect tip rotation over load steps.',
  ],
];
const mcp = await servers();
try {
  for (const [key, section, d, L, note] of cases) {
    const dir = path.resolve(key === 'large_rotation' ? 'experimental' : 'native', 'timoshenko_' + key);
    fs.mkdirSync(dir, { recursive: true });
    const meshPath = path.join(dir, 'mesh.mdpa'),
      workspaceDirs = [dir];
    const nodes = Array.from({ length: 17 }, (_, i) =>
      key === 'portal'
        ? [Math.max(0, Math.min(4, (i - 4) / 2)), Math.min(i, 4, 16 - i) / 2, 0]
        : [(L * i) / 16, 0, d === 3 ? 1 : 0],
    );
    const supported = key === 'supported',
      portal = key === 'portal',
      shaft = key === 'shaft',
      nl = key === 'large_rotation';
    const block = (name, rows) => 'Begin ' + name + '\n' + rows.join('\n') + '\nEnd ' + name.split(' ')[0] + '\n';
    const smp = (name, ids, parts = false) =>
      block('SubModelPart ' + name, [
        block('SubModelPartNodes', ids),
        ...(parts ? [block('SubModelPartElements', ids.slice(0, -1))] : []),
      ]);
    fs.writeFileSync(
      meshPath,
      block('Properties 0', []) +
        block(
          'Nodes',
          nodes.map((p, i) => [i + 1, ...p].join(' ')),
        ) +
        block(
          'Elements Element' + d + 'D2N',
          nodes.slice(1).map((_, i) => [i + 1, 0, i + 1, i + 2].join(' ')),
        ) +
        smp(
          'Beam',
          nodes.map((_, i) => i + 1),
          true,
        ) +
        smp('Support', supported || portal ? [1, 17] : [1]) +
        smp('Load', supported || portal ? [9] : [17]),
    );
    const { defaultState: state } = await mcp.call('mesh__problemtype_describe', {
      problemtype: 'structural',
      workspaceDirs,
    });
    Object.assign(state.values.problem, {
      elementBase: (nl ? 'NonLinear' : 'Linear') + 'TimoshenkoBeamElement',
      analysisType: nl ? 'non_linear' : 'linear',
      loadSteps: nl ? 20 : 0,
      timeStep: nl ? 0.05 : 1,
    });
    Object.assign(state.output, {
      interval: 1,
      controlType: 'step',
      format: 'ascii',
      nodalVariables: ['DISPLACEMENT', 'ROTATION', 'REACTION'],
    });
    state.assignments = ['parts', 'displacement', ...(supported ? [] : ['rotation'])].map((conditionId) => ({
      conditionId,
      smpPath: conditionId === 'parts' ? 'Beam' : 'Support',
      values: conditionId === 'parts' ? {} : { value: [0, 0, 0], constrained: true },
    }));
    state.assignments.push({
      conditionId: shaft ? 'pointMoment' : 'pointLoad',
      smpPath: 'Load',
      values: {
        modulus: nl ? 600000 : 1000,
        direction: shaft ? [1, 0, 0] : key === 'box' ? [0.6, -0.8, 0] : [0, -1, 0],
      },
    });
    const { values } = await mcp.call('mesh__beam_section', { section });
    state.materials = [{ smpPath: 'Beam', lawId: 'beam_' + d + 'd', values }];
    fs.writeFileSync(path.join(dir, 'mesh.kratoscase.json'), JSON.stringify(state, null, 2) + '\n');
    fs.writeFileSync(
      path.join(dir, 'README.md'),
      '# Timoshenko ' +
        key.replaceAll('_', ' ') +
        '\n\n' +
        note +
        '\n\nOpen mesh.mdpa in KKSS. Edit Beam in Structural materials with Section Designer, regenerate the case and run MainKratos.py. Open beam-results.jsonl in the designer to inspect local diagrams and stresses. Model units are m, N and Pa. The section sketch uses mm and MPa.\n',
    );
    const result = await mcp.call('mesh__case_validate', { meshPath, workspaceDirs });
    if (!result.ok) throw Error(JSON.stringify(result.issues));
    await mcp.call('mesh__case_generate', { meshPath, workspaceDirs });
    console.log(key);
  }
} finally {
  await mcp.close();
}
