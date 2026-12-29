import React, { useState, useEffect } from "react"

const flights = [
  ["РД 210", "10:15", "Казань", "B12", "Посадка"],
  ["РД 723", "10:25", "Тбилиси", "D04", "Посадка"],
  ["РД 402", "10:35", "Санкт-Петербург", "B09", "Задержан"],
  ["РД 516", "10:40", "Минск", "C17", "Посадка"],
  ["РД 390", "10:50", "Калининград", "B01", "По плану"],
  ["РД 219", "11:05", "Душанбе", "D03", "По плану"],
  ["РД 107", "11:10", "Новосибирск", "B18", "Задержан"],
  ["РД 644", "11:20", "Екатеринбург", "A05", "По плану"],
  ["РД 320", "11:30", "Баку", "C02", "По плану"],
  ["РД 890", "11:40", "Ош", "D11", "По плану"]
]
const filters = ["Все", "Посадка", "Задержан", "По плану", "Отменён"]

interface DeparturesProps {
  filter: string
  failed: boolean
}

export default function Departures({filter, failed}: DeparturesProps) {
  const [loading, setLoading] = useState(!filter)
  const [error, setError] = useState(failed)
  const selected = filters.find(el => el === filter) ?? "Все"
  const rows = flights.filter(el => selected === "Все" || el[4] === selected)

  useEffect(() => {
    if (filter) return
    const timer = setTimeout(() => setLoading(false), 420)
    return () => clearTimeout(timer)
  }, [filter])

  return <>
    <header>
      <strong><svg width="36" height="28" viewBox="0 0 36 28" fill="currentColor" aria-hidden="true"><path d="M0 13 36 0 15 24l1-9zm2 5 10-1-2 9z"/></svg>РАДАР</strong>
      <small>Демонстрация</small>
    </header>
    <section>
      <div className="head"><h1>Вылеты</h1><time>10:00 <span>МСК</span></time></div>
      <nav aria-label="Фильтр по статусу">{filters.map(el =>
        <a href={"?filter=" + encodeURIComponent(el)} aria-current={el === selected ? "page" : undefined} key={el}>
          {el} <b>{el === "Все" ? flights.length : flights.filter(item => item[4] === el).length}</b>
        </a>)}</nav>
      {loading && <p role="status">Загрузка рейсов…</p>}
      {!loading && error && <p role="alert">Рейсы недоступны. <button onClick={() => setError(false)}>Повторить</button></p>}
      {!loading && !error && rows.length === 0 && <p role="status">Нет отменённых рейсов. <a href="?filter=Все">Все вылеты</a></p>}
      {!loading && !error && rows.length > 0 &&
        <table aria-label="Расписание вылетов">
          <thead><tr><th>Время</th><th>Направление</th><th>Рейс</th><th>Выход</th><th>Статус</th></tr></thead>
          <tbody>{rows.map(el => <tr key={el[0]}>
            <td>{el[1]}</td><th scope="row">{el[2]}</th><td>{el[0]}</td><td><b>{el[3]}</b></td>
            <td data-state={el[4]}>{el[4]}</td>
          </tr>)}</tbody>
        </table>}
    </section>
  </>
}
