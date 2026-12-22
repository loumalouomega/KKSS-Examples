import path from 'node:path';
import fs from 'node:fs';
import { pathToFileURL } from 'node:url';
const kkss = path.resolve(process.env.KKSS_ROOT ?? '../KKSS');
const { servers } = await import(pathToFileURL(path.join(kkss, 'tools/tutorials/mcp.mjs')));
const mcp = await servers();
try {
  for (const id of fs.readdirSync('native')) {
    const file = path.resolve('native', id, 'model.step');
    if (!fs.existsSync(file)) continue;
    const model = await mcp.call('cad__load_model', { path: file });
    const parts = {};
    function add(name, type, entity) {
      ((parts[name] ??= {})[type] ??= []).push(entity);
    }
    const inspect = async (entityId) => (await mcp.call('cad__inspect', { path: file, entityId })).center;
    const near = (a, b) => Math.abs(a - b) < 1e-4;
    const faces = model.solids.flatMap((s) => s.faceIds);
    if (!model.edgeCount) throw Error(id);
    if (id.startsWith('beam')) {
      add('Beam', 'lines', 'edge-0');
      for (const point of ['point-0', 'point-1']) {
        const [x] = await inspect(point);
        add(near(x, 0) ? 'Clamp' : 'Tip', 'points', point);
      }
    } else if (id === 'self_contact' || id === 'press_fit_3D') {
      for (const solid of model.solids) {
        const base = solid.faceIds.length === 8;
        add(id === 'self_contact' ? 'Strip' : base ? 'Base' : 'Slider', 'volumes', solid.id);
        for (const face of solid.faceIds) {
          const [x, y, z] = await inspect(face);
          let name;
          if (id === 'self_contact') {
            if (near(y, -2.5)) name = 'Support';
            if (near(y, 105)) name = 'Loading';
            if (near(y, 0) || near(y, 50)) name = 'LowerContact';
            if (near(y, 52.5) || near(y, 102.5)) name = 'UpperContact';
          } else if (near(z, 0) || near(z, 250)) name = 'Sides';
          else if (base) {
            if (near(y, 0)) name = 'Support';
            if (y >= 249.99) name = 'Master';
          } else name = near(y, 250) ? 'Slave' : near(y, 450) ? 'Loading' : near(x, 0) ? 'Drive' : undefined;
          if (name) add(name, 'surfaces', face);
        }
      }
    } else {
      for (const face of faces) {
        const [, y] = await inspect(face);
        add(id === 'press_fit_2D' ? (y < 250 ? 'Base' : 'Slider') : 'Domain', 'surfaces', face);
      }
      for (let i = 0; i < model.edgeCount; i++) {
        const edge = 'edge-' + i;
        const [x, y] = await inspect(edge);
        let name;
        if (id.startsWith('naca')) name = Math.max(Math.abs(x), Math.abs(y)) > 49000 ? 'FarField' : 'Airfoil';
        else if (id.startsWith('body_'))
          name = near(x, 0) ? 'Inlet' : near(x, 5000) ? 'Outlet' : near(y, 500) ? 'Cylinder' : 'Walls';
        else if (id === 'press_fit_2D') {
          if (near(y, 0)) name = 'Support';
          else if (near(y, 450)) name = 'Loading';
          else if (near(x, 0) && y > 250) name = 'Drive';
          else if (near(y, 250) && near(x, 225)) name = 'Slave';
          else if (y >= 249.99 && y <= 300.01) name = 'Master';
        } else
          name = near(x, 0)
            ? 'Left'
            : near(y, 0)
              ? 'Bottom'
              : near(x, id === 'solitary_wave' ? 200000 : 1000)
                ? 'Right'
                : 'Top';
        if (name) add(name, 'lines', edge);
      }
    }
    console.log(id, JSON.stringify(parts));
    for (const [name, selection] of Object.entries(parts)) {
      await mcp.call('cad__set_part', { path: file, name, ...selection });
    }
  }
} finally {
  await mcp.close();
}
