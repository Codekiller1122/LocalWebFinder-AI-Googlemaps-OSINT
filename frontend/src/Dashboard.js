import React, {useEffect, useState} from 'react';
import axios from 'axios';
import { GoogleMap, Marker, useJsApiLoader } from '@react-google-maps/api';

export default function Dashboard(){
  const [businesses,setBusinesses]=useState([]);
  const [loading,setLoading]=useState(true);
  const { isLoaded } = useJsApiLoader({ googleMapsApiKey: process.env.REACT_APP_GOOGLE_MAPS_KEY || '' });
  useEffect(()=>{ fetch(); },[]);
  async function fetch(){ const res = await axios.get('/api/businesses/').catch(()=>({data:[]})); setBusinesses(res.data || []); setLoading(false); }
  async function addDemo(){ const name = prompt('Business name'); if(!name) return; await axios.post('/api/businesses/add/', {name}); fetch(); }
  async function searchGoogle(){ const q = prompt('Search query (e.g. pizza near brooklyn)'); if(!q) return; const res = await axios.get('/api/google/search/?q=' + encodeURIComponent(q)).catch(()=>({data:[]})); alert(JSON.stringify(res.data,null,2)); }
  async function startCall(b){ const res = await axios.post('/api/verify/start-call/', {business_id: b.id}).catch(e=>{alert('failed'); console.error(e);}); if(res && res.data) alert('Call started: ' + JSON.stringify(res.data)); }
  return (<div>
    <div style={{marginBottom:12}}><button onClick={addDemo}>Add Business</button> <button onClick={searchGoogle}>Search Google Places</button></div>
    {isLoaded ? <GoogleMap mapContainerStyle={{height:'400px', width:'100%'}} center={{lat:40.7128,lng:-74.0060}} zoom={12}>{businesses.map(b=>(b.lat && b.lng ? <Marker key={b.id} position={{lat:b.lat,lng:b.lng}} /> : null))}</GoogleMap> : <div>Map loading (set REACT_APP_GOOGLE_MAPS_KEY)</div>}
    <h2>Businesses</h2>
    {loading? <div>Loading...</div> : <table border='1' cellPadding='8'><thead><tr><th>Name</th><th>City</th><th>Phone</th><th>Website</th><th>Actions</th></tr></thead><tbody>{businesses.map(b=>(<tr key={b.id}><td>{b.name}</td><td>{b.city}</td><td>{b.phone}</td><td>{b.website || '-'}</td><td><button onClick={()=>startCall(b)}>Verify by Call</button></td></tr>))}</tbody></table>}
    <p>Notes: This is a starter. AI/OSINT analysis and recording transcription require additional integrations (OpenAI, social APIs, transcription).</p>
  </div>);
}
