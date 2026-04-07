import React, {useEffect, useState, useRef} from 'react'
import ParkApi from '../api/city/ParkApi'
import { useParams } from 'react-router-dom'

const ParkDetailMap = () => {
  const {parkLink} = useParams()
  const [park, setPark] = useState({})
  const [parkError, setParkError] = useState("")

  const mapContainer = useRef(null)
  const mapInstance = useRef(null)

  const getParkData = () => {
    ParkApi.getPark(parkLink)
      .then(geojson => {
        if(geojson.data.properties.propertyna){
          L.geoJSON(geojson.data, {
            style: (feature) => {
              return {
                fillColor: 'green',
                color: 'white',
                opacity: 3,
                dashArray: 4,
                fillOpacity: 0.5
              }
            },
            onEachFeature: (feature, layer) => {
              // Add per-feature rendering logic 
              if(feature.id && feature.properties.propertyna){
                layer.bindPopup(`
                  <p>
                    <a href=${`/parks/${feature.id}`}> ${feature.properties.propertyna}</a>
                  </p>
                  `)
              }
            }
          }).addTo(mapInstance.current)
        }
      })
      .catch(err => setParkError("Sorry, no matching park was found. Please, try again."))
  }

  useEffect(() => {
    // Initialize the map 
    if(mapInstance.current) return 
    mapInstance.current = L.map(mapContainer.current).setView([40.7826, -73.9656],10)
    
    let osmAttribution = `&copy; <a href="http://www.openstreetmap.org/copyright">OpenStreetMap</a>`
        
    L.tileLayer(
      'https://tile.openstreetmap.org/{z}/{x}/{y}.png', {
      attribution: osmAttribution
    }).addTo(mapInstance.current)
    getParkData()
    return () => {
      // Cleanup when the component unmounts
      mapInstance.current.remove()
      mapInstance.current = null
    }
  }, [])


  return (
    <>
     <h3 className='text-center'>{parkLink}</h3> 
     <div ref={mapContainer} style={{height:'85vh', width:'95vw'}}></div>
    </>
  )
}

export default ParkDetailMap