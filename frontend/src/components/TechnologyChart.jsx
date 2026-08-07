import {useState, useEffect} from 'react'
import {BarChart, Bar, XAxis, YAxis, Tooltip} from 'recharts'


function TechnologyChart() {
    const [technologies, setTechnologies] = useState({})
    useEffect(() => {
        fetch(`${import.meta.env.VITE_API_URL}/stats/technologies`)
            .then(response => response.json())
            .then(data => setTechnologies(data))
    }, [])
    const chartData = Object.entries(technologies).map(([name, count]) => ({name, count}))
    return (
        <div>
            <BarChart width={600} height={300} data={chartData}>
                <XAxis dataKey="name"/>
                <YAxis/>
                <Tooltip/>
                <Bar dataKey="count" fill="#8884d8"/>
            </BarChart>
        </div>)

}

export default TechnologyChart