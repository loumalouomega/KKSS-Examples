import path from 'node:path';
import fs from 'node:fs';
import { pathToFileURL } from 'node:url';
const kkss = path.resolve(process.env.KKSS_ROOT ?? '../KKSS');
const { servers } = await import(pathToFileURL(path.join(kkss, 'tools/tutorials/mcp.mjs')));
const mcp = await servers();
try {
  for (const id of fs.readdirSync('native')) {
    if (process.argv.length > 2 && !process.argv.slice(2).includes(id)) continue;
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
    if (id === 'pipe_flow') {
      add('Domain', 'volumes', model.solids[0].id);
      for (const face of faces) {
        const [, , z] = await inspect(face);
        add(near(z, 0) ? 'Inlet' : near(z, 60) ? 'Outlet' : 'Walls', 'surfaces', face);
      }
    } else if (id === 'cooling_wall' || id === 'flexible_wall') {
      const cooling = id === 'cooling_wall';
      for (const face of faces) {
        const [, y] = await inspect(face);
        add(cooling ? 'Domain' : near(y, 125) ? 'Structure' : 'Fluid', 'surfaces', face);
      }
      for (let i = 0; i < model.edgeCount; i++) {
        const edge = 'edge-' + i;
        const [x, y] = await inspect(edge);
        if (cooling) add(near(x, 20) ? 'ConvectiveEnd' : 'Insulated', 'lines', edge);
        else if (near(y, 0)) add(near(x, 500) ? 'Fixed' : 'Walls', 'lines', edge);
        else if (near(y, 500)) add('Slip', 'lines', edge);
        else add(near(x, 0) ? 'Inlet' : near(x, 1000) ? 'Outlet' : 'Interface', 'lines', edge);
      }
    } else if (id === 'shallow_ironing_3D') {
      for (const solid of model.solids) {
        const centers = await Promise.all(solid.faceIds.map(inspect));
        const base = centers.some(([, y]) => near(y, 0));
        add(base ? 'Block' : 'Indenter', 'volumes', solid.id);
        for (const [i, face] of solid.faceIds.entries()) {
          const [, y, z] = centers[i];
          if (near(z, 0)) add('Back', 'surfaces', face);
          else if (near(y, 0)) add('Support', 'surfaces', face);
          else if (near(y, 5.2)) add('Drive', 'surfaces', face);
          else if (base ? near(y, 4) : y < 4.3) add(base ? 'Track' : 'Nose', 'surfaces', face);
        }
      }
    } else if (id === 'double_arch' || id === 'hertz') {
      for (const solid of model.solids) {
        const centers = await Promise.all(solid.faceIds.map(inspect));
        const base = centers.some(([, y, z]) => id === 'double_arch' ? near(y, 0) : z < 0);
        const body = base ? 'Base' : id === 'hertz' ? 'Hemisphere'
          : centers.some(([, y]) => near(y, 97.5)) ? 'OuterArch' : 'InnerArch';
        add(body, 'volumes', solid.id);
        for (const [i, face] of solid.faceIds.entries()) {
          const [, y, z] = centers[i];
          let name;
          if (id === 'hertz') {
            if (base && near(z, 0)) name = 'Plane';
            if (!base) name = near(z, 61.2372) ? 'Loading' : 'Contact';
          } else if (base) {
            if (near(y, 0)) name = 'Support';
            if (near(y, 50)) name = 'ContactBase';
          } else if (near(z, 0) || near(z, 50)) name = 'Sides';
          else if (near(y, 145)) name = 'Loading';
          else if (near(y, 97.5)) name = 'ContactArch';
          if (name) add(name, 'surfaces', face);
        }
      }
    } else if (id === 'truss_snap_through') {
      add('Bar', 'lines', 'edge-0');
      for (const point of ['point-0', 'point-1']) {
        const [x] = await inspect(point);
        add(near(x, 0) ? 'Support' : 'Driven end', 'points', point);
      }
    } else if (id.startsWith('timoshenko_')) {
      const both = ['timoshenko_portal','timoshenko_supported'].includes(id);
      for (let i=0;i<model.edgeCount;i++) add('Beam','lines','edge-'+i);
      for (let i=0;i<=model.edgeCount;i++) {
        const point = 'point-'+i;
        const [x,y] = await inspect(point);
        if (near(y,0) && (near(x,0) || (both && i===16))) add('Support','points',point);
        if (i===(both?8:16)) add('Load','points',point);
      }
    } else if (id.startsWith('beam')) {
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
        if (id === 'fluid_pumping_2D') {
          if (near(y, 15000)) name = 'Drained top';
          else if (near(y, 0)) name = 'Base';
          else if (near(x, 0) || near(x, 30000)) name = 'Sides';
          else name = near(x, 500) ? 'Injection' : 'Fractures';
        } else if (id === 'backward_step') {
          name = near(x, 0) ? 'Inlet' : near(x, 10000) ? 'Outlet' : near(x, 5000) && near(y, 100) ? 'Step' : 'Walls';
        } else if (id === 'mac_donald_shock') {
          name = near(x, 0) ? 'Upstream' : near(x, 100000) ? 'Downstream' : 'Walls';
        } else if (id === 'compressible_sod_shock_tube') {
          name = near(x, 0) ? 'Left' : near(x, 1000) ? 'Right' : 'Slip walls';
        } else if (id.startsWith('naca')) name = Math.max(Math.abs(x), Math.abs(y)) > 49000 ? 'FarField' : 'Airfoil';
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
