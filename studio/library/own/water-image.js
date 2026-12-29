// studio-effect: water-image | Studio original | free to use and change
/**
 * Pointer leaves real refraction rings on a photograph. The <img> stays for assistive tech and as fallback.
 * The image must be same-origin or CORS-enabled. Its parent becomes the positioned box.
 * const stop = waterImage(img, { strength: 0.03 })
 */
const COUNT = 10
const VERT = 'attribute vec2 p;varying vec2 u;void main(){u=p*.5+.5;gl_Position=vec4(p,0.,1.);}'
const FRAG = `precision highp float;varying vec2 u;uniform sampler2D i;uniform vec2 r,s;uniform float k;uniform vec3 d[${COUNT}];
void main(){vec2 o=vec2(0.);float l=0.;vec2 a=vec2(r.x/r.y,1.);
for(int n=0;n<${COUNT};n++){float e=d[n].z;if(e<0.||e>1.6)continue;
vec2 v=(u-d[n].xy)*a;float q=length(v);float w=sin((q-e*.55)*46.)*exp(-abs(q-e*.55)*15.)*(1.-e/1.6);
o+=normalize(v+1e-4)*w;l+=w;}
vec2 c=(u-.5)*s+.5+o*k;gl_FragColor=vec4(texture2D(i,c).rgb+l*.07,1.);}`

export function waterImage(img, { strength = 0.03, spacing = 0.05 } = {}) {
  if (matchMedia('(prefers-reduced-motion: reduce)').matches) return () => {}
  const host = img.parentElement
  const canvas = document.createElement('canvas')
  canvas.setAttribute('aria-hidden', 'true')
  canvas.style.cssText = 'position:absolute;inset:0;width:100%;height:100%;pointer-events:none;opacity:0'
  const gl = canvas.getContext('webgl', { antialias: false })
  if (!gl) return () => {}
  if (getComputedStyle(host).position === 'static') host.style.position = 'relative'
  const program = gl.createProgram()
  for (const [type, source] of [[gl.VERTEX_SHADER, VERT], [gl.FRAGMENT_SHADER, FRAG]]) {
    const shader = gl.createShader(type)
    gl.shaderSource(shader, source)
    gl.compileShader(shader)
    gl.attachShader(program, shader)
  }
  gl.linkProgram(program)
  if (!gl.getProgramParameter(program, gl.LINK_STATUS)) return () => {}
  gl.useProgram(program)
  gl.bindBuffer(gl.ARRAY_BUFFER, gl.createBuffer())
  gl.bufferData(gl.ARRAY_BUFFER, new Float32Array([-1, -1, 3, -1, -1, 3]), gl.STATIC_DRAW)
  const p = gl.getAttribLocation(program, 'p')
  gl.enableVertexAttribArray(p)
  gl.vertexAttribPointer(p, 2, gl.FLOAT, false, 0, 0)
  const at = (n) => gl.getUniformLocation(program, n)
  const drops = Array.from({ length: COUNT }, () => [0, 0, -1])
  let next = 0, last = null, frame = 0, then = 0, ready = false, ended = false

  const draw = () => {
    gl.uniform3fv(at('d'), drops.flat())
    gl.drawArrays(gl.TRIANGLES, 0, 3)
  }
  const tick = (now) => {
    const dt = Math.min(Math.max(now - then, 0), 50) / 1000
    then = now
    let alive = false
    for (const d of drops) if (d[2] >= 0) { d[2] += dt; d[2] > 1.6 ? (d[2] = -1) : (alive = true) }
    draw()
    frame = alive ? requestAnimationFrame(tick) : 0
  }
  const drop = (e) => {
    if (!ready) return
    const b = host.getBoundingClientRect()
    const x = (e.clientX - b.left) / b.width, y = 1 - (e.clientY - b.top) / b.height
    if (e.type === 'pointermove' && last && Math.hypot(x - last[0], y - last[1]) < spacing) return
    last = [x, y]
    drops[next++ % COUNT] = [x, y, 0]
    if (!frame) { then = performance.now(); frame = requestAnimationFrame(tick) }
  }
  const resize = new ResizeObserver(() => {
    if (!ready) return
    const ratio = Math.min(devicePixelRatio, 1.5), w = host.clientWidth, h = host.clientHeight
    canvas.width = Math.max(1, w * ratio)
    canvas.height = Math.max(1, h * ratio)
    gl.viewport(0, 0, canvas.width, canvas.height)
    const box = w / h, pic = img.naturalWidth / img.naturalHeight // object-fit: cover
    gl.uniform2f(at('r'), w, h)
    gl.uniform2f(at('s'), Math.min(1, box / pic), Math.min(1, pic / box))
    draw()
  })
  img.decode().then(() => {
    if (ended) return
    gl.bindTexture(gl.TEXTURE_2D, gl.createTexture())
    gl.pixelStorei(gl.UNPACK_FLIP_Y_WEBGL, true)
    gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGB, gl.RGB, gl.UNSIGNED_BYTE, img)
    for (const [k, v] of [[gl.TEXTURE_WRAP_S, gl.CLAMP_TO_EDGE], [gl.TEXTURE_WRAP_T, gl.CLAMP_TO_EDGE], [gl.TEXTURE_MIN_FILTER, gl.LINEAR]]) gl.texParameteri(gl.TEXTURE_2D, k, v)
    gl.uniform1f(at('k'), strength)
    ready = true
    img.after(canvas)
    canvas.style.opacity = 1
    resize.observe(host)
  }).catch(() => {}) // A blocked or broken image keeps the plain <img>.
  host.addEventListener('pointermove', drop, { passive: true })
  host.addEventListener('pointerdown', drop, { passive: true })
  return () => {
    ended = true
    cancelAnimationFrame(frame)
    resize.disconnect()
    host.removeEventListener('pointermove', drop)
    host.removeEventListener('pointerdown', drop)
    gl.getExtension('WEBGL_lose_context')?.loseContext()
    canvas.remove()
  }
}
