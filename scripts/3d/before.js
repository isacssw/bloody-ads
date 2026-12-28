// What a scene starts from. Its script may change the look of it: world, view transform, denoiser, transparency.
const r = C.scene.render;
r.engine = params.engine;
// Meshes and textures that stay the same between frames are kept, which is most of the speed of a camera move.
r.use_persistent_data = true;
if (params.engine === 'CYCLES') C.scene.cycles.use_denoising = true;
r.resolution_x = params.scene.w;
r.resolution_y = params.scene.h;
r.fps = params.scene.fps;
C.scene.frame_start = 1;
C.scene.frame_end = params.scene.frames;
