import {useState, useEffect} from 'react'
import {XAxis, YAxis, Tooltip, LineChart, Line} from 'recharts'

function TrendChart() {
    const [trends, setTrends] = useState({})

    useEffect(() => {
        fetch(`${import.meta.env.VITE_API_URL}/stats/trends`)
            .then(response => response.json())
            .then(data => setTrends(data))
    }, [])

    const trendData = Object.entries(trends).map(([week, count]) => ({week, count}))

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



