import {useState, useEffect} from 'react'

function RecentJobs(){
    const [jobs, setJobs]= useState([])
    const [loading, setLoading] = useState(true)
    const [error, setError] = useState(null)
    useEffect(()=>{
        fetch(`${import.meta.env.VITE_API_URL}/jobs?limit=10`)
            .then(response => response.json())
            .then(data=>{setJobs(data);setLoading(false)})
            .catch(err => {setError(err.message); setLoading(false)})
        }, []
    )
if (loading) return <p>Ładowanie...</p>
if (error) return <p>Błąd: {error}</p>

return (
<table>
    <thead>
        <tr>
            <th>Tytuł</th>
            <th>Firma</th>
            <th>Miasto</th>
        </tr>
    </thead>
    <tbody>
        {jobs.map(job => (
            <tr key={job.id}>
                <td>{job.title}</td>
                <td>{job.company}</td>
                <td>{job.location}</td>
            </tr>
        ))}
    </tbody>
</table>
)
}
export default RecentJobs