import { useEffect, useRef } from 'react'

export function LanderArtwork() {
  const canvas = useRef(null)

  useEffect(() => {
    const context = canvas.current.getContext('2d')
    if (!context) return

    const path = (points, fill, stroke = '#abcfff', width = 1.6) => {
      context.beginPath()
      points.forEach(([x, y], index) => index ? context.lineTo(x, y) : context.moveTo(x, y))
      if (fill) {
        context.closePath()
        context.fillStyle = fill
        context.fill()
      }
      context.strokeStyle = stroke
      context.lineWidth = width
      context.stroke()
    }

    context.clearRect(0, 0, 640, 490)
    context.lineJoin = 'round'
    context.lineCap = 'round'

    // The lander is an original illustration. The project cards use recorded simulation frames.
    const hull = context.createLinearGradient(208, 150, 419, 305)
    hull.addColorStop(0, '#5f9dee')
    hull.addColorStop(0.4, '#254e90')
    hull.addColorStop(1, '#101d43')

    const cabin = context.createLinearGradient(285, 141, 365, 217)
    cabin.addColorStop(0, '#e1f5ff')
    cabin.addColorStop(0.36, '#78bbff')
    cabin.addColorStop(1, '#2b588e')

    context.shadowColor = '#519cff'
    context.shadowBlur = 15
    path([[240, 245], [207, 315], [181, 328], [177, 338], [219, 338], [237, 323], [270, 269]], '#152b59')
    path([[377, 245], [419, 311], [448, 325], [455, 335], [415, 338], [392, 326], [353, 269]], '#192e57')
    path([[256, 246], [277, 283], [358, 292], [390, 258]], '#1b376b')
    path([[240, 214], [270, 183], [298, 184], [326, 205], [367, 191], [397, 217], [408, 242], [380, 268], [326, 282], [272, 268], [225, 249]], hull, '#c2e3ff', 2)
    path([[225, 249], [274, 244], [326, 258], [378, 246], [408, 242]], null, '#8fc3ff')
    path([[272, 268], [274, 244], [284, 215], [298, 184]], null, '#78a8e3')
    path([[326, 282], [326, 258], [326, 205]], null, '#78a8e3')
    path([[380, 268], [378, 246], [366, 222], [367, 191]], null, '#78a8e3')
    path([[284, 215], [296, 180], [317, 167], [343, 174], [362, 193], [366, 222], [327, 235]], '#244a80', '#c2e3ff', 2)
    path([[303, 187], [318, 178], [340, 184], [350, 196], [350, 211], [326, 219], [301, 211]], cabin, '#d4f0ff', 1.8)
    path([[318, 178], [321, 211], [326, 219]], null, '#d4f0ff')
    path([[324, 168], [324, 140], [338, 125]], null, '#b7ddff', 2)
    path([[362, 185], [375, 164], [390, 171], [386, 182]], '#557eb8')
    path([[266, 220], [242, 215], [230, 229], [253, 234]], '#345583')
    path([[382, 226], [397, 220], [408, 232], [391, 239]], '#426a9d')
    path([[294, 284], [299, 302], [349, 305], [358, 292]], '#1b376b')
    path([[301, 302], [289, 317], [356, 319], [349, 305]], '#17284d')
    context.fillStyle = '#ddf6ff'
    context.beginPath()
    context.arc(338, 125, 3, 0, Math.PI * 2)
    context.fill()
    context.shadowBlur = 0
  }, [])

  return (
    <div className="mission-art" aria-hidden="true">
      <div className="mission-grid" />
      <div className="mission-orbit" />
      <div className="landing-target" />
      <canvas ref={canvas} width="640" height="490" className="mission-lander" />
    </div>
  )
}
