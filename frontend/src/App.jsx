import {useState, useEffect} from 'react'
import {BarChart, Bar, XAxis, YAxis, Tooltip, LineChart, Line} from 'recharts'

function App() {
    const [technologies, setTechnologies] = useState({})
    const [trends, setTrends] = useState({})

    useEffect(() => {
        fetch('http://localhost:8000/stats/technologies')
            .then(response => response.json())
            .then(data => setTechnologies(data))
    }, [])
    useEffect(() => {
        fetch('http://localhost:8000/stats/trends')
            .then(response => response.json())
            .then(data => setTrends(data))
    }, [])
    const chartData = Object.entries(technologies).map(([name, count]) => ({name, count}))

    const trendData = Object.entries(trends).map(([week, count]) => ({week, count}))
    return (
        <div>
            <h1>JobRadar PL — Dashboard</h1>
            <BarChart width={600} height={300} data={chartData}>
                <XAxis dataKey="name"/>
                <YAxis/>
                <Tooltip/>
                <Bar dataKey="count" fill="#8884d8"/>
            </BarChart>
            <LineChart width={600} height={300} data = {trendData}>
                <XAxis dataKey ="week"/>
                <YAxis/>
                <Tooltip/>
                <Line dataKey="count" stroke="#8884d8"/>
            </LineChart>
        </div>
    )
}

export default App