import React, {useState, useEffect} from "react"

const sizes = [
  {grams:50, price:620, available:true},
  {grams:100, price:1100, available:true},
  {grams:250, price:2450, available:false}
]

export default function Tea({failed}: {failed:boolean}) {
  const [size, setSize] = useState(sizes[0])
  const [cart, setCart] = useState<number[]>([])
  const [saving, setSaving] = useState(false)
  const [error, setError] = useState("")
  const [failNext, setFailNext] = useState(failed)
  let total = 0
  for (const el of cart) total += el
  const handleAdd = () => {
    setError("")
    setSaving(true)
  }
  useEffect(() => {
    if (!saving) return
    const timer = setTimeout(() => {
      if (failNext) {
        setError("Не удалось добавить чай. Попробуйте ещё раз.")
        setFailNext(false)
      } else {
        setCart([...cart, size.price])
      }
      setSaving(false)
    }, 550)
    return () => clearTimeout(timer)
  }, [saving, cart, size, failNext])

  return <>
    <header>
      <strong><svg width="30" height="28" viewBox="0 0 30 28" fill="currentColor" aria-hidden="true"><path d="M15 27Q12 5 30 0Q28 20 15 27M13 27Q0 26 0 9Q13 11 13 27"/></svg>лист</strong>
      <span aria-live="polite">Корзина · {cart.length}</span>
    </header>
    <article>
      <figure data-size={size.grams}><img src="tin.svg" alt={"Улун в зелёной банке, " + size.grams + " г"} /></figure>
      <section>
        <small>Тайвань　 /　 Алишань</small>
        <h1>Горный улун</h1>
        <p>Мягкий чай с нотами белого персика, весенних цветов и сливок.</p>
        <fieldset><legend>Вес</legend>
          {sizes.map(el => <button key={el.grams} disabled={saving || !el.available} data-available={el.available} aria-pressed={el.grams === size.grams} onClick={() => setSize(el)}>{el.grams} г</button>)}
        </fieldset>
        <button className="buy" onClick={handleAdd} disabled={saving}>
          <span>{saving ? "Добавляем…" : "В корзину"}</span><span>{size.price} ₽</span>
        </button>
        {error && <p role="alert">{error}</p>}
        {!error && total > 0 && <p role="status">В корзине на {total} ₽. <button onClick={() => setCart([])} disabled={saving}>Очистить</button></p>}
      </section>
    </article>
  </>
}
