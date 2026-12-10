/**
 * Jumex fleet scene — "machine-room-live"
 * A living WebGL machine room: grid floor in fog, two node monoliths
 * (DAM / NEST), five orbiting agent beacons, packets on the backbone.
 * Self-contained: vendored three.js only, no runtime assets.
 */
import * as THREE from '../vendor/three.module.min.js';

const INK = 0x0a0a0f;
const CYAN = new THREE.Color(0x00d9ff);
const GREEN = new THREE.Color(0x00ff88);

const AGENTS = [
  { name: 'BEE', role: 'Customer & community care', hue: 0.0 },
  { name: 'SWAN', role: 'Culture & communications', hue: 0.14 },
  { name: 'WASP', role: 'Deep research & security', hue: 0.28 },
  { name: 'HORNET', role: 'Compliance & health', hue: 0.42 },
  { name: 'WORKERBEE', role: 'Builds & automation', hue: 0.55 },
  { name: 'SENSITIVE', role: 'Private records, local-only', hue: 0.68 },
  { name: 'ROBIN', role: 'Orchestration & engineering', hue: 0.8 },
  { name: 'HERMES', role: 'Field research, on nest', hue: 0.92 },
];

function glowTexture() {
  const c = document.createElement('canvas');
  c.width = c.height = 128;
  const g = c.getContext('2d');
  const r = g.createRadialGradient(64, 64, 0, 64, 64, 64);
  r.addColorStop(0, 'rgba(255,255,255,1)');
  r.addColorStop(0.18, 'rgba(255,255,255,.55)');
  r.addColorStop(0.45, 'rgba(255,255,255,.16)');
  r.addColorStop(1, 'rgba(255,255,255,0)');
  g.fillStyle = r;
  g.fillRect(0, 0, 128, 128);
  return new THREE.CanvasTexture(c);
}

function gridFloor() {
  const mat = new THREE.ShaderMaterial({
    transparent: true,
    depthWrite: false,
    uniforms: {
      uTime: { value: 0 },
      uA: { value: CYAN.clone() },
      uB: { value: GREEN.clone() },
    },
    vertexShader: /* glsl */ `
      varying vec3 vW;
      void main() {
        vec4 w = modelMatrix * vec4(position, 1.0);
        vW = w.xyz;
        gl_Position = projectionMatrix * viewMatrix * w;
      }`,
    fragmentShader: /* glsl */ `
      uniform float uTime;
      uniform vec3 uA;
      uniform vec3 uB;
      varying vec3 vW;
      void main() {
        vec2 coord = vW.xz;
        vec2 grid = abs(fract(coord - 0.5) - 0.5) / fwidth(coord);
        float line = 1.0 - min(min(grid.x, grid.y), 1.0);
        float dist = length(coord - vec2(2.0, -1.0));
        float fade = 1.0 - smoothstep(7.0, 46.0, dist);
        float ring = smoothstep(0.42, 0.0, abs(dist - mod(uTime * 2.1, 52.0)) * 0.16);
        vec3 col = mix(uA, uB, clamp(dist * 0.022, 0.0, 1.0));
        float alpha = line * fade * 0.30 + ring * fade * 0.12 + fade * 0.012;
        gl_FragColor = vec4(col, alpha);
      }`,
  });
  const mesh = new THREE.Mesh(new THREE.PlaneGeometry(170, 170), mat);
  mesh.rotation.x = -Math.PI / 2;
  mesh.position.y = -0.02;
  return { mesh, mat };
}

function monolith(x, z, accent, tag) {
  const group = new THREE.Group();
  group.position.set(x, 0, z);

  const body = new THREE.Mesh(
    new THREE.BoxGeometry(2.5, 5.6, 1.75),
    new THREE.MeshStandardMaterial({ color: 0x12121a, metalness: 0.72, roughness: 0.42 })
  );
  body.position.y = 2.95;
  group.add(body);

  const edges = new THREE.LineSegments(
    new THREE.EdgesGeometry(body.geometry),
    new THREE.LineBasicMaterial({ color: accent, transparent: true, opacity: 0.45 })
  );
  edges.position.copy(body.position);
  group.add(edges);

  const base = new THREE.Mesh(
    new THREE.BoxGeometry(3.3, 0.16, 2.55),
    new THREE.MeshStandardMaterial({ color: 0x0e0e15, metalness: 0.6, roughness: 0.6 })
  );
  base.position.y = 0.08;
  group.add(base);
  const baseEdge = new THREE.LineSegments(
    new THREE.EdgesGeometry(base.geometry),
    new THREE.LineBasicMaterial({ color: accent, transparent: true, opacity: 0.22 })
  );
  baseEdge.position.copy(base.position);
  group.add(baseEdge);

  // vent slats + status strips on the front face
  const slatMat = new THREE.MeshBasicMaterial({ color: 0x1c1c28 });
  for (let i = 0; i < 5; i++) {
    const slat = new THREE.Mesh(new THREE.BoxGeometry(1.9, 0.1, 0.03), slatMat);
    slat.position.set(0, 1.2 + i * 0.72, 0.895);
    group.add(slat);
  }
  const strips = [];
  const stripGeo = new THREE.BoxGeometry(0.075, 1.15, 0.03);
  for (let i = 0; i < 3; i++) {
    const col = i === 1 ? GREEN : CYAN;
    const strip = new THREE.Mesh(
      stripGeo,
      new THREE.MeshBasicMaterial({ color: col, transparent: true, opacity: 0.85 })
    );
    strip.position.set(-0.72 + i * 0.72, 5.35, 0.895);
    group.add(strip);
    strips.push(strip);
  }

  const cap = new THREE.Mesh(
    new THREE.SphereGeometry(0.11, 16, 16),
    new THREE.MeshBasicMaterial({ color: accent })
  );
  cap.position.y = 5.86;
  group.add(cap);
  const halo = new THREE.Sprite(
    new THREE.SpriteMaterial({
      map: glowTexture(),
      color: accent,
      blending: THREE.AdditiveBlending,
      transparent: true,
      opacity: 0.8,
      depthWrite: false,
    })
  );
  halo.scale.setScalar(1.7);
  halo.position.copy(cap.position);
  group.add(halo);

  const light = new THREE.PointLight(accent, 26, 16, 2);
  light.position.set(0, 6.6, 1.6);
  group.add(light);

  return { group, strips, halo, tag, anchor: new THREE.Vector3(x, 6.6, z) };
}

function backbone(scene) {
  const beamMat = new THREE.ShaderMaterial({
    transparent: true,
    depthWrite: false,
    blending: THREE.AdditiveBlending,
    uniforms: { uTime: { value: 0 }, uA: { value: CYAN.clone() }, uB: { value: GREEN.clone() } },
    vertexShader: /* glsl */ `
      varying vec2 vUv;
      void main() {
        vUv = uv;
        gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.0);
      }`,
    fragmentShader: /* glsl */ `
      uniform float uTime;
      uniform vec3 uA;
      uniform vec3 uB;
      varying vec2 vUv;
      void main() {
        float endFade = smoothstep(0.0, 0.08, vUv.x) * smoothstep(1.0, 0.92, vUv.x);
        float core = 1.0 - smoothstep(0.0, 0.5, abs(vUv.y - 0.5));
        float flow = 0.72 + 0.28 * sin(vUv.x * 26.0 - uTime * 2.4);
        vec3 col = mix(uA, uB, vUv.x);
        gl_FragColor = vec4(col, core * endFade * flow * 0.85);
      }`,
  });
  const beam = new THREE.Mesh(new THREE.PlaneGeometry(34, 0.16), beamMat);
  beam.position.set(0, 0.62, -2.6);
  scene.add(beam);

  const glow = new THREE.Mesh(
    new THREE.PlaneGeometry(34, 1.9),
    new THREE.MeshBasicMaterial({
      color: 0x0aa8cc,
      transparent: true,
      opacity: 0.075,
      blending: THREE.AdditiveBlending,
      depthWrite: false,
    })
  );
  glow.position.set(0, 0.62, -2.62);
  scene.add(glow);

  // packets ride the beam (movement lives in the vertex shader)
  const N = 88;
  const seeds = new Float32Array(N);
  const pos = new Float32Array(N * 3);
  for (let i = 0; i < N; i++) {
    seeds[i] = Math.random();
    pos[i * 3 + 1] = 0.62 + (Math.random() - 0.5) * 0.22;
    pos[i * 3 + 2] = -2.6 + (Math.random() - 0.5) * 0.35;
  }
  const geo = new THREE.BufferGeometry();
  geo.setAttribute('position', new THREE.BufferAttribute(pos, 3));
  geo.setAttribute('aSeed', new THREE.BufferAttribute(seeds, 1));
  const packetMat = new THREE.ShaderMaterial({
    transparent: true,
    depthWrite: false,
    blending: THREE.AdditiveBlending,
    uniforms: { uTime: { value: 0 }, uA: { value: CYAN.clone() }, uB: { value: GREEN.clone() }, uPx: { value: 1 } },
    vertexShader: /* glsl */ `
      attribute float aSeed;
      uniform float uTime;
      uniform float uPx;
      varying float vSeed;
      void main() {
        vSeed = aSeed;
        vec3 p = position;
        float speed = 2.2 + aSeed * 3.4;
        float span = 34.0;
        p.x = mod(aSeed * span + uTime * speed, span) - span * 0.5;
        vec4 mv = modelViewMatrix * vec4(p, 1.0);
        gl_PointSize = (2.2 + aSeed * 4.2) * uPx * (18.0 / -mv.z);
        gl_Position = projectionMatrix * mv;
      }`,
    fragmentShader: /* glsl */ `
      uniform vec3 uA;
      uniform vec3 uB;
      varying float vSeed;
      void main() {
        float d = length(gl_PointCoord - 0.5);
        float a = smoothstep(0.5, 0.0, d);
        gl_FragColor = vec4(mix(uA, uB, vSeed), a * 0.9);
      }`,
  });
  const packets = new THREE.Points(geo, packetMat);
  scene.add(packets);
  return { beamMat, packetMat, packets };
}

function dustField(count) {
  const pos = new Float32Array(count * 3);
  for (let i = 0; i < count; i++) {
    pos[i * 3] = (Math.random() - 0.5) * 34;
    pos[i * 3 + 1] = Math.random() * 10;
    pos[i * 3 + 2] = -14 + Math.random() * 24;
  }
  const geo = new THREE.BufferGeometry();
  geo.setAttribute('position', new THREE.BufferAttribute(pos, 3));
  const mat = new THREE.PointsMaterial({
    color: 0x8fd8e8,
    size: 0.05,
    transparent: true,
    opacity: 0.3,
    depthWrite: false,
    blending: THREE.AdditiveBlending,
    sizeAttenuation: true,
  });
  return new THREE.Points(geo, mat);
}

function beacon(agent, index, glow) {
  const group = new THREE.Group();
  const color = CYAN.clone().lerp(GREEN, agent.hue);

  const core = new THREE.Mesh(
    new THREE.SphereGeometry(0.085, 16, 16),
    new THREE.MeshBasicMaterial({ color: 0xffffff })
  );
  group.add(core);

  const halo = new THREE.Sprite(
    new THREE.SpriteMaterial({
      map: glow,
      color,
      blending: THREE.AdditiveBlending,
      transparent: true,
      opacity: 0.9,
      depthWrite: false,
    })
  );
  halo.scale.setScalar(1.9);
  group.add(halo);

  // faint orbit ring
  const pts = [];
  const rA = 3.4 + index * 0.5;
  const rB = 2.4 + index * 0.3;
  const tilt = (index - 2) * 0.12;
  for (let i = 0; i <= 72; i++) {
    const t = (i / 72) * Math.PI * 2;
    pts.push(new THREE.Vector3(Math.cos(t) * rA, Math.sin(t * 2) * 0.55 + tilt * Math.cos(t) * 2.2, Math.sin(t) * rB));
  }
  const ring = new THREE.Line(
    new THREE.BufferGeometry().setFromPoints(pts),
    new THREE.LineBasicMaterial({ color, transparent: true, opacity: 0.075 })
  );
  group.add(ring);

  return {
    group,
    halo,
    core,
    color,
    orbit: {
      rA,
      rB,
      tilt,
      speed: 0.055 + index * 0.017,
      phase: index * 1.35 + 0.6,
    },
    baseHalo: 1.9,
    name: agent.name,
    role: agent.role,
  };
}

export function initFleetScene(canvas, labelLayer, opts = {}) {
  const reduced =
    opts.reducedMotion ??
    window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  let renderer;
  try {
    renderer = new THREE.WebGLRenderer({ canvas, antialias: true, alpha: false, powerPreference: 'high-performance' });
  } catch (err) {
    console.warn('fleet-scene: WebGL unavailable', err);
    return null;
  }

  const coarse = window.matchMedia('(pointer:coarse)').matches;
  const small = window.innerWidth < 720;
  const lowPower = coarse || small;

  renderer.setClearColor(INK, 1);
  renderer.setPixelRatio(Math.min(window.devicePixelRatio || 1, lowPower ? 1.5 : 2));

  const scene = new THREE.Scene();
  scene.fog = new THREE.FogExp2(INK, 0.026);

  const camera = new THREE.PerspectiveCamera(52, 1, 0.1, 220);
  camera.position.set(0, 3.15, 11.6);

  scene.add(new THREE.AmbientLight(0x26262f, 1.35));
  const key = new THREE.DirectionalLight(0x9fb4c8, 0.85);
  key.position.set(7, 12, 9);
  scene.add(key);

  const world = new THREE.Group();
  world.position.x = small ? 0 : 3.0; // room sits right of the hero copy on desktop
  scene.add(world);

  const { mesh: floor, mat: floorMat } = gridFloor();
  world.add(floor);

  const dam = monolith(0.5, -6.5, 0x00d9ff, 'DAM · GPU FACTORY');
  const nest = monolith(5.85, -3.8, 0x00ff88, 'NEST · SERVICES');
  world.add(dam.group, nest.group);

  const { beamMat, packetMat } = backbone(world);
  const dust = dustField(lowPower ? 260 : 720);
  world.add(dust);

  const glow = glowTexture();
  const beacons = AGENTS.map((a, i) => beacon(a, i, glow));
  beacons.forEach((b) => world.add(b.group));

  // --- HTML labels projected from world space ---------------------------
  const nodeLabels = [dam, nest].map((n) => {
    const el = document.createElement('div');
    el.className = 'scene-label scene-label--node';
    el.textContent = n.tag;
    labelLayer.appendChild(el);
    return { el, anchor: n.anchor.clone() };
  });
  const beaconLabels = beacons.map((b) => {
    const el = document.createElement('div');
    el.className = 'scene-label scene-label--agent';
    el.innerHTML = `<span>${b.name}</span>${b.role}`;
    labelLayer.appendChild(el);
    return { el, beacon: b };
  });

  // --- pointer / hover -------------------------------------------------
  const pointer = new THREE.Vector2(-2, -2);
  const parallax = new THREE.Vector2(0, 0);
  const parallaxTarget = new THREE.Vector2(0, 0);
  const raycaster = new THREE.Raycaster();
  const scratch = new THREE.Vector3();
  let hovered = null;
  let hoverables = beacons.map((b) => b.halo);
  let labelFade = 1;

  function onPointerMove(e) {
    const x = (e.clientX / window.innerWidth) * 2 - 1;
    const y = -(e.clientY / window.innerHeight) * 2 + 1;
    pointer.set(x, y);
    parallaxTarget.set(x, y);
    if (reduced || lowPower) return;
    raycaster.setFromCamera(pointer, camera);
    const hit = raycaster.intersectObjects(hoverables, false)[0];
    const next = hit ? beacons.find((b) => b.halo === hit.object) : null;
    if (next !== hovered) {
      hovered = next;
      canvas.style.cursor = hovered ? 'pointer' : '';
    }
  }

  function onPointerLeave() {
    hovered = null;
    parallaxTarget.set(0, 0);
    canvas.style.cursor = '';
  }

  window.addEventListener('pointermove', onPointerMove, { passive: true });
  window.addEventListener('pointerleave', onPointerLeave);

  // --- sizing ----------------------------------------------------------
  function resize() {
    const w = window.innerWidth;
    const h = window.innerHeight;
    renderer.setSize(w, h, false);
    camera.aspect = w / h;
    camera.updateProjectionMatrix();
    packetMat.uniforms.uPx.value = renderer.getPixelRatio();
  }
  resize();
  window.addEventListener('resize', resize);

  // --- frame loop ------------------------------------------------------
  const clock = new THREE.Clock();
  const proj = new THREE.Vector3();
  let raf = 0;
  let running = false;

  function placeLabels(scrollP) {
    const w = window.innerWidth;
    const h = window.innerHeight;
    labelFade = THREE.MathUtils.clamp(1 - scrollP * 1.45, 0, 1);
    labelLayer.style.opacity = String(labelFade);
    if (labelFade <= 0.01) return;

    for (const n of nodeLabels) {
      proj.copy(n.anchor).add(world.position).project(camera);
      const x = (proj.x * 0.5 + 0.5) * w;
      const y = (-proj.y * 0.5 + 0.5) * h;
      n.el.style.transform = `translate(-50%,-50%) translate(${x.toFixed(1)}px,${y.toFixed(1)}px)`;
    }
    for (const l of beaconLabels) {
      const b = l.beacon;
      proj.copy(b.group.position).add(world.position).project(camera);
      const x = (proj.x * 0.5 + 0.5) * w;
      const y = (-proj.y * 0.5 + 0.5) * h;
      l.el.style.transform = `translate(-50%,-50%) translate(${x.toFixed(1)}px,${(y - 26).toFixed(1)}px)`;
      l.el.classList.toggle('is-hot', b === hovered);
    }
  }

  function updateLabelFade() {
    const scrollP = THREE.MathUtils.clamp(window.scrollY / window.innerHeight, 0, 1.35);
    labelFade = THREE.MathUtils.clamp(1 - scrollP * 1.45, 0, 1);
    labelLayer.style.opacity = String(labelFade);
  }

  function frame() {
    const t = clock.getElapsedTime();
    const scrollP = THREE.MathUtils.clamp(window.scrollY / window.innerHeight, 0, 1.35);

    floorMat.uniforms.uTime.value = t;
    beamMat.uniforms.uTime.value = t;
    packetMat.uniforms.uTime.value = t;

    // monolith light strips breathe
    const breathe = 0.62 + 0.38 * Math.sin(t * 1.15);
    for (const m of [dam, nest]) {
      m.strips.forEach((s, i) => {
        s.material.opacity = 0.45 + 0.5 * (0.5 + 0.5 * Math.sin(t * 1.15 + i * 1.2));
      });
      m.halo.material.opacity = 0.55 + 0.35 * breathe;
    }

    // beacons orbit; hovered one wakes up
    for (const b of beacons) {
      const o = b.orbit;
      const a = t * o.speed + o.phase;
      b.group.position.set(
        Math.cos(a) * o.rA,
        2.35 + Math.sin(a * 0.7) * 0.85 + o.tilt * Math.cos(a) * 1.6,
        Math.sin(a) * o.rB
      );
      const hot = b === hovered;
      const target = hot ? b.baseHalo * 1.75 : b.baseHalo;
      b.halo.scale.lerp(scratch.set(target, target, target), 0.12);
      b.halo.material.opacity = THREE.MathUtils.lerp(b.halo.material.opacity, hot ? 1 : 0.9, 0.12);
    }

    dust.rotation.y = t * 0.012;

    // camera: idle drift + damped parallax + scroll dolly
    parallax.lerp(parallaxTarget, 0.045);
    const px = reduced ? 0 : parallax.x;
    const py = reduced ? 0 : parallax.y;
    camera.position.x = THREE.MathUtils.lerp(camera.position.x, px * 1.15, 0.08);
    camera.position.y = THREE.MathUtils.lerp(camera.position.y, 3.15 + py * 0.55 + scrollP * 1.9, 0.08);
    camera.position.z = THREE.MathUtils.lerp(camera.position.z, 11.6 + scrollP * 3.4, 0.08);
    camera.lookAt(0, 2.15 + scrollP * 1.1, -1.5);

    placeLabels(scrollP);
    renderer.render(scene, camera);
  }

  function start() {
    if (running || reduced) return;
    running = true;
    clock.start();
    raf = requestAnimationFrame(function loop() {
      frame();
      raf = requestAnimationFrame(loop);
    });
  }
  function stop() {
    running = false;
    cancelAnimationFrame(raf);
    clock.stop();
  }

  document.addEventListener('visibilitychange', () => {
    if (document.hidden) stop();
    else start();
  });

  if (reduced) {
    // one still frame — the room at rest; labels still fade with scroll
    frame();
    updateLabelFade();
    window.addEventListener('scroll', updateLabelFade, { passive: true });
  } else {
    start();
  }

  return {
    reduced,
    destroy() {
      stop();
      window.removeEventListener('pointermove', onPointerMove);
      window.removeEventListener('pointerleave', onPointerLeave);
      window.removeEventListener('resize', resize);
      window.removeEventListener('scroll', updateLabelFade);
      renderer.dispose();
    },
  };
}
