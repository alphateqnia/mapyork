import React, {useRef, useEffect, useState} from 'react'
import {Link} from 'react-router-dom'
import L from 'leaflet'
import BoroughApi from '../api/city/BoroughApi'
import ParkApi from '../api/city/ParkApi'
import LibraryApi from '../api/city/LibraryApi'

const HomeMap = () => {
  const mapContainer = useRef(null)
  const mapInstance = useRef(null)

  const [boroughs, setBoroughs] = useState([])
  const [BoroughError, setBoroughError] = useState('')

  const getBoroughBoundaries = () => {
    BoroughApi.getAllBoroughs()
      .then(geojson => {
        console.log(`Borough #: ${geojson.data.features.length}`)
        setBoroughs(geojson.data)
        if(geojson.data.features.length > 0){
          console.log(`Boroughs: ${geojson.data.type}`)
          let geojsonLayer = L.geoJSON(geojson.data, {
            // style: function(feature){
            //   return {color: 'blue'};
            // }
          }).bindPopup(function(layer){
            return (`<a href=/boroughs/${layer.feature.id}> ${layer.feature.properties.boroname}</a>`)
          }).addTo(mapInstance.current)

          // Fit the map to the bounds of the geoJson layer
          mapInstance.fitBounds(geojsonLayer.getBounds())
        }
      })
      .catch(err => setBoroughError(`Error! No data. Try again.`))
  }

  useEffect(() => {
    // Initialize the map the first time the component mounts
    if(mapInstance.current) return 
    mapInstance.current = L.map(mapContainer.current).setView([40.7826, -73.9656], 10) // NYC City Hall: 40.7125, -74.0064

    L.tileLayer(
      'https://tile.openstreetmap.org/{z}/{x}/{y}.png', {
      attribution: `&copy; <a href="http://www.openstreetmap.org/copyright">OpenStreetMap</a>`
    }).addTo(mapInstance.current)

    getBoroughBoundaries()
    // Cleanup on component unmount
    return () => {
      mapInstance.current.remove();
      mapInstance.current = null;
    }

    },[])

  return (
   <>
     <div ref={mapContainer} style={{height:'85vh', width:'95vw'}}>
      
     </div>
   </>
  )
}

export default HomeMap