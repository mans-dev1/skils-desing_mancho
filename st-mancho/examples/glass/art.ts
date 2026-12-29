export const palettes = [
  {value: "morning", label: "Утро", colors: ["#8dd5e0","#fff1ca","#fffce5","#267688","#7daca8","#f6fff0","#306672","#125362","#358b92","#092f43"]},
  {value: "sunset", label: "Закат", colors: ["#f8bb87","#ffe0ad","#fb522d","#864347","#d07a5d","#ffdda6","#743942","#333044","#507981","#142737"]},
  {value: "night", label: "Ночь", colors: ["#172349","#617aaa","#ffedcc","#37466b","#536493","#a6bfea","#2b385c","#1c2a48","#456383","#0e152c"]}
]

export function drawPoster(scene: typeof palettes[number]) {
  const [sky, haze, sun, shade, rock, snow, ridge, hill, lake, ink] = scene.colors
  const type = scene.value === "night" ? snow : ink
  let seed = 87
  const random = () => {
    seed = seed * 16807 % 2147483647
    return seed / 2147483647
  }
  let water = ""
  let stars = ""
  for (let i = 0; i < 420; i++) {
    const x = Math.floor(random() * 1440)
    const y = Math.floor(random() * 340) + 560
    const color = Math.abs(x - 1072) < random() * 200 ? sun : snow
    water += `<path stroke="` + color + `" opacity="` + (i % 6 + 1) / 13 + `" d="M` + x + " " + y + "h" + Math.ceil(random() * 68) + `"/>`
    if (i < 110 && scene.value === "night") {
      stars += `<circle fill="#fff" cx="` + x + `" cy="` + Math.floor(random() * 435) + `" r="` + (i % 3 + 1) / 2 + `"/>`
    }
  }
  return `<svg xmlns="http://www.w3.org/2000/svg" width="1440" height="900" viewBox="0 0 1440 900">
    <defs>
      <linearGradient id="sky" x2="0" y2="1"><stop stop-color="${sky}"/><stop offset="1" stop-color="${haze}"/></linearGradient>
      <linearGradient id="lake" x2="0" y2="1"><stop stop-color="${lake}"/><stop offset="1" stop-color="${ink}"/></linearGradient>
      <filter id="paper"><feTurbulence type="fractalNoise" baseFrequency=".55" numOctaves="3" stitchTiles="stitch"/></filter>
      <g id="mountains">
        <path fill="${rock}" d="M0 500 210 412 291 436 420 357 461 370 548 290 586 323 656 262 697 310 770 237 789 251 834 173 910 271 939 242 1000 316 1034 304 1081 334 1196 240 1290 319 1440 178V560H0Z"/>
        <path fill="${shade}" d="m834 173 76 98 29-29 61 74 34-12 47 30 115-94 94 79 150-141v382H450l124-78 86-112 22 32 76-87 7 24 47-66-28 74 63-79z"/>
        <path fill="${snow}" d="m548 290 38 33 70-61 41 48 73-73 19 14 45-78-22 100-47 66-7-24-76 87-22-32-86 112 67-142-63 45 9-34-94 53 46-58-49 15zm294-94 68 75 29-29 61 74 34-12 47 30-15 22-55-34-23 15-48-76-8 54-33-36 13 46-49-62zm354 44-68 109 41-33-11 53 68-74 64 24z"/>
        <path fill="${rock}" d="m699 309 71-72-56 93 7-33-55 64 18-45-55 58 27-112zM855 320l-44 109 55-68-13 38 27-14-93 107-26-19zm78 78 68 23-19-32 49 13-70-61 22 39-49-27z"/>
        <path fill="${ridge}" d="M0 280 80 328 114 319 192 379 256 385 319 417 362 399 458 430 488 412 552 439 600 437 656 477 734 499 857 515 930 503 1040 463 1110 404 1152 407 1210 366 1246 378 1357 288 1440 247V560H0Z"/>
        <path fill="${hill}" d="M0 372 154 444 229 457 281 480 349 482 418 495 541 504 690 526 790 544 863 545 957 529 1068 524 1197 478 1249 449 1334 418 1440 341V560H0Z"/>
      </g>
    </defs>
    <path fill="url(#sky)" d="M0 0h1440v560H0z"/>${stars}
    <circle cx="1072" cy="226" r="146" fill="${sun}"/>
    <g fill="${type}" font-family="Arial, sans-serif">
      <text x="76" y="101" font-size="20" font-weight="bold" letter-spacing="6">ТАДЖИКИСТАН</text>
      <text x="68" y="250" font-family="Georgia,serif" font-size="174" letter-spacing="-9">Сарез</text>
    </g>
    <path fill="${type}" d="M536 160q16-6 28 2 1-15 27-22-24 11-24 29-11-10-31-9zm64-44q10-5 20 2 3-11 20-14-15 7-18 20-11-8-22-8zm35 57q13-5 20 2 3-10 20-14-13 8-18 19-9-7-22-7z"/>
    <use href="#mountains"/>
    <path fill="url(#lake)" d="M0 560h1440v340H0z"/>
    <use href="#mountains" transform="translate(0 1120) scale(1 -1)" opacity=".3"/>
    <path fill="${haze}" d="M0 558h1440v3H0z"/>
    <g stroke-width="1.7">${water}</g>
    <path fill="${ink}" d="M0 398 68 471 132 513 179 524 341 551 419 578 560 601 322 622 193 638 127 681 0 690Zm1440-38-117 132-61 44-152 43-132 17 198 22 136 30 128 53Z"/>
    <g transform="translate(733 619)"><path d="M-37 1h74L25 10h-47z" fill="${ink}"/><path d="M-2-67-4-5h-27z" fill="#fff9e1"/><path d="M2-48 26-5H2z" fill="#ff793f"/><path d="m-24 16 46 1-38 3 29 4-25 1 11 15z" fill="#ffedd5" opacity=".5"/></g>
    <path fill="${ink}" d="M0 640 65 680 96 689 140 733 268 749 466 787 714 904H0zm1440 40-130 56-37 2-101 52-60 7-55 31-105 26-116 46h604z"/>
    <path filter="url(#paper)" d="M0 0h1440v900H0z" opacity=".14" style="mix-blend-mode:multiply"/>
  </svg>`
}
