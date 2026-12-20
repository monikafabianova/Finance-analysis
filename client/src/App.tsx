import { useEffect, useState } from 'react'

type Transaction = {
  id: number
  description: string
  amount: number
}

export default function App() {
  const [rows, setRows] = useState<Transaction[]>([])
  const [error, setError] = useState<string | null>(null)

  useEffect(() => {
    fetch('/api/transactions')
      .then((r) => (r.ok ? r.json() : Promise.reject(new Error(`${r.status} ${r.statusText}`))))
      .then(setRows)
      .catch((e) => setError(String(e)))
  }, [])

  if (error) return <p>Could not load: {error}</p>

  return (
    <ul>
     {rows.map((t) => (
       <li key={t.id}>
         {t.description}: {t.amount}
       </li>
     ))}
    </ul>
  )
}