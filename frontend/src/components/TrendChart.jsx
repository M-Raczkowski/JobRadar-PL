import {useState, useEffect} from 'react'
import {XAxis, YAxis, Tooltip, LineChart, Line} from 'recharts'

function TrendChart() {
    const [trends, setTrends] = useState({})
    const [loading, setLoading]= useState(true)
    const [error, setError]= useState(null)

    useEffect(() => {
        fetch(`${import.meta.env.VITE_API_URL}/stats/trends`)
            .then(response => response.json())
            .then(data => {setTrends(data); setLoading(false)})
            .catch(err=>{setError(err.message); setLoading(false)})
    }, [])

    const trendData = Object.entries(trends).map(([week, count]) => ({week, count}))
if (loading) return <p>Ładowanie...</p>
    if (error) return <p>Błąd: {error}</p>
    return (
        <div>
            <LineChart width={600} height={300} data={trendData}>
                <XAxis dataKey="week"/>
                <YAxis/>
                <Tooltip/>
                <Line dataKey="count" stroke="#8884d8"/>
            </LineChart>
        </div>
    )
}

export default TrendChart



