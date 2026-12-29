// studio-effect: flow-field | Studio original | free to use and change
/**
 * Living color field painted by the GPU. The host needs a size, its own CSS background is the fallback.
 * const stop = flowField(host, { colors: ['#0c1512', '#1d5a49', '#d9a441', '#f3ead7'] })
 * React: useEffect(() => flowField(ref.current, options), [])
 */
const VERT = 'attribute vec2 p;void main(){gl_Position=vec4(p,0.,1.);}'
const FRAG = `precision highp float;
uniform vec2 r,m;uniform float t,g;uniform vec3 c0,c1,c2,c3;
float h(vec2 p){p=fract(p*vec2(123.34,456.21));p+=dot(p,p+45.32);return fract(p.x*p.y);}
float n(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);
return mix(mix(h(i),h(i+vec2(1,0)),f.x),mix(h(i+vec2(0,1)),h(i+vec2(1,1)),f.x),f.y);}
float f(vec2 p){float v=0.,a=.5;for(int i=0;i<4;i++){v+=a*n(p);p=mat2(1.6,1.2,-1.2,1.6)*p;a*=.5;}return v;}
void main(){vec2 u=gl_FragCoord.xy/r;vec2 p=(u-.5)*vec2(r.x/r.y,1.)*1.7;
p+=(m-.5)*.35*exp(-3.*length(u-m));
vec2 q=vec2(f(p+t),f(p+vec2(5.2,1.3)-t*.7));
vec2 s=vec2(f(p+2.6*q+vec2(1.7,9.2)+t*.4),f(p+2.6*q+vec2(8.3,2.8)));
float v=f(p+2.4*s);
vec3 c=mix(c0,c1,smoothstep(.18,.62,v));
c=mix(c,c2,smoothstep(.42,.95,length(q))*.85);
c=mix(c,c3,pow(smoothstep(.45,.95,s.y),2.)*.9);
c+=(h(gl_FragCoord.xy+fract(t)*91.)-.5)*g;
gl_FragColor=vec4(c,1.);}`

const rgb = (hex) => [1, 3, 5].map((i) => parseInt(hex.slice(i, i + 2), 16) / 255)

export function flowField(host, { colors = ['#0c1512', '#1d5a49', '#d9a441', '#f3ead7'], speed = 0.05, grain = 0.05, pointer = true, maxRatio = 1.5 } = {}) {
  const canvas = document.createElement('canvas')
  canvas.setAttribute('aria-hidden', 'true')
  canvas.style.cssText = 'position:absolute;inset:0;width:100%;height:100%;pointer-events:none;z-index:-1'
  const gl = canvas.getContext('webgl', { antialias: false, powerPreference: 'low-power' })
  if (!gl) return () => {}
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
  const corner = gl.getAttribLocation(program, 'p')
  gl.enableVertexAttribArray(corner)
  gl.vertexAttribPointer(corner, 2, gl.FLOAT, false, 0, 0)
  const at = (name) => gl.getUniformLocation(program, name)
  const [size, mouse, time] = [at('r'), at('m'), at('t')]
  gl.uniform1f(at('g'), grain)
  colors.slice(0, 4).forEach((hex, i) => gl.uniform3f(at('c' + i), ...rgb(hex)))

  const box = getComputedStyle(host)
  if (box.position === 'static') host.style.position = 'relative'
  if (box.isolation !== 'isolate') host.style.isolation = 'isolate'
  host.prepend(canvas)

  const still = matchMedia('(prefers-reduced-motion: reduce)')
  const target = [0.5, 0.5], eased = [0.5, 0.5]
  let clock = 3, last = 0, frame = 0, seen = true
  const draw = () => {
    for (const i of [0, 1]) eased[i] += (target[i] - eased[i]) * 0.05
    gl.uniform2f(size, canvas.width, canvas.height)
    gl.uniform2f(mouse, ...eased)
    gl.uniform1f(time, clock)
    gl.drawArrays(gl.TRIANGLES, 0, 3)
  }
  const tick = (now) => {
    clock += Math.min(Math.max(now - last, 0), 50) / 1000 * speed
    last = now
    draw()
    frame = requestAnimationFrame(tick)
  }
  const update = () => {
    cancelAnimationFrame(frame)
    if (still.matches || !seen || document.hidden) return draw()
    last = performance.now()
    frame = requestAnimationFrame(tick)
  }
  const resize = new ResizeObserver(() => {
    const ratio = Math.min(devicePixelRatio, maxRatio)
    canvas.width = Math.max(1, host.clientWidth * ratio)
    canvas.height = Math.max(1, host.clientHeight * ratio)
    gl.viewport(0, 0, canvas.width, canvas.height)
    draw()
  })
  const sight = new IntersectionObserver(([entry]) => { seen = entry.isIntersecting; update() })
  const move = (e) => {
    const b = host.getBoundingClientRect()
    target[0] = (e.clientX - b.left) / b.width
    target[1] = 1 - (e.clientY - b.top) / b.height
  }
  const lost = (e) => { e.preventDefault(); cancelAnimationFrame(frame); canvas.remove() }
  resize.observe(host)
  sight.observe(host)
  still.addEventListener('change', update)
  document.addEventListener('visibilitychange', update)
  canvas.addEventListener('webglcontextlost', lost)
  if (pointer) host.addEventListener('pointermove', move, { passive: true })
  update()
  return () => {
    cancelAnimationFrame(frame)
    resize.disconnect()
    sight.disconnect()
    still.removeEventListener('change', update)
    document.removeEventListener('visibilitychange', update)
    canvas.removeEventListener('webglcontextlost', lost)
    host.removeEventListener('pointermove', move)
    gl.getExtension('WEBGL_lose_context')?.loseContext()
    canvas.remove()
  }
}
