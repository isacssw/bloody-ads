// What the ad declared holds, whatever the script did: these are part of the hash its frames are known by.
const r = C.scene.render;
if (!C.scene.camera) throw new Error('the scene has no camera; make one and say C.scene.camera = cam');
r.engine = params.engine;
if (params.engine === 'CYCLES') {
  C.scene.cycles.samples = params.samples;
  C.scene.cycles.seed = 0;
} else C.scene.eevee.taa_render_samples = params.samples;
r.resolution_x = params.scene.w;
r.resolution_y = params.scene.h;
r.resolution_percentage = 100;
r.fps = params.scene.fps;
r.fps_base = 1;
C.scene.frame_start = 1;
C.scene.frame_end = params.scene.frames;
r.image_settings.file_format = 'PNG';
r.image_settings.color_depth = '8';
r.image_settings.color_mode = r.film_transparent ? 'RGBA' : 'RGB';
// Dates and render times in the files would make the same picture another file.
for (const k of ['date', 'time', 'render_time', 'frame', 'frame_range', 'memory', 'hostname', 'camera', 'lens', 'scene', 'marker', 'filename', 'sequencer_strip', 'note']) r[`use_stamp_${k}`] = false;
// A file from elsewhere is not in the hash, so a change to it would go unseen.
const from = [...Array.from(D.images).filter(i => i.source !== 'GENERATED' && i.source !== 'VIEWER' && !i.packed_file), ...Array.from(D.libraries)];
for (const f of from) {
  const path = bpy.path.abspath(f.filepath);
  if (path && !path.startsWith(params.job + '/')) throw new Error(`the scene reads ${path}; name it in the plate's \`uses\` and open it as params.dir + "/<that name>"`);
}
