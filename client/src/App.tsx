import {useEffect, useState} from 'react'
import Button from '@mui/material/Button'
import List from '@mui/material/List';
import ListItem from '@mui/material/ListItem';
import AddIcon from '@mui/icons-material/Add';
import RemoveIcon from '@mui/icons-material/Remove';

type Transaction = {
    id: number
    description: string
    amount: number
    direction: string
}

export default function App() {
    const [rows, setRows] = useState<Transaction[]>([])
    const [error, setError] = useState<string | null>(null)

    const getTransactionIcon = (direction: string) => {
        if (direction == 'credit') return <AddIcon/>
        else if (direction == 'debit') return <RemoveIcon/>
        else {
            console.error(direction);
            return <></>
        }
    }

    useEffect(() => {
        fetch('/api/transactions')
            .then((r) => (r.ok ? r.json() : Promise.reject(new Error(`${r.status} ${r.statusText}`))))
            .then(setRows)
            .catch((e) => setError(String(e)))
    }, [])

    const addTransaction = () => {
        fetch('/api/transactions', {
            method: 'POST',
            body: JSON.stringify({"description": "Rent", "amount": -1200, "category": "rent"}),
            headers: {
                'Content-type': 'application/json; charset=UTF-8'
            }
        })
            .then((response) => response.json())
            .then((data) => {
                console.log(data);
                setRows([...rows, data]);
            })
            .catch((err) => {
                console.log(err.message);
            });
    }

    if (error) return <p>Could not load: {error}</p>

    return (
        <>
            <List>
                {rows.map((t) => (
                    <ListItem key={t.id}>
                        <span className={`${
                            t.direction === 'debit' ? 'text-red-600' : 'text-emerald-600'
                        } flex`}>
                            {getTransactionIcon(t.direction)} {Math.abs(t.amount)} {t.description}
                        </span>
                    </ListItem>
                ))}
            </List>
            <Button variant="contained" onClick={() => {
                addTransaction()
            }}>Add Transaction</Button>
        </>
    )
}