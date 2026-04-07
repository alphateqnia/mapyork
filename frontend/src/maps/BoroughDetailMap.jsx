import React, {useState, useRef, useEffect} from 'react'
import L from 'leaflet'
import BoroughApi from '../api/city/BoroughApi'
import ParkApi from '../api/city/ParkApi'
import LibraryApi from '../api/city/LibraryApi'
import { useParams } from 'react-router-dom'

const BoroughDetailMap = () => {
  const mapContainer = useRef(null)
  const mapInstance = useRef(null)
  const {boroughLink} = useParams()

  const [borough, setBorough] = useState({})
  const [boroughError, setBoroughError] = useState("")
  const [libraries, setLibraries] = useState([])
  const [libraryError, setLibraryError] = useState("")
  const [parks, setParks] = useState([])
  const [parkError, setParkError] = useState("")
  const [dataError, setDataError] = useState("")


  const getBoroughData = async () => {
    await BoroughApi.getBorough(boroughLink)
      .then(geojson => {
        if(geojson.data.id){
          const geojsonLayer = L.geoJSON(geojson.data, {})
            .bindPopup(function(layer){
              return layer.feature.properties.boroname
            }).addTo(mapInstance.current)
          
          // Zoom in the map to fit the brounds of the Borough
          mapInstance.current.fitBounds(geojsonLayer.getBounds())
          
          let boroBBox = geojson.data.bbox.join()
          getLibrariesInBorough(boroBBox)
          getParksInBorough(boroBBox)
          setBorough(geojson.data)
          setBoroughBBox(geojson.data.bbox)
        }
      })
      .catch(err => setBoroughError("Sorry, no matching Borough was found."))
  }

  const getLibrariesInBorough = (boroughBBox) => {
    LibraryApi.getLibrariesInBorough(boroughBBox)
      .then(geojson => {
        if(geojson.data.features.length > 0){
          let libraryLayer = L.geoJSON(geojson.data, {
            onEachFeature: function(feature, layer){
              if(feature.properties && feature.properties.name){
                layer.bindPopup(`<div className='text-center'>
                  <span className='font-bold'>${feature.properties.name}</span>
                  <br/>  ${feature.properties.streetname}
                  <br/>  ${feature.properties.zip}
                  </div>`)
              }
            }
          }).addTo(mapInstance.current)
        }
        setLibraries(geojson.data)
      })
      .catch(err => setLibraryError("No matching Libraries data were found."))
  }

  const getParksInBorough = async (boroughBBox) => {
    await ParkApi.getParksInBoroughBBox(boroughBBox)
      .then(geojson => {
        setParks(geojson.data)
        if(geojson.data.features.length > 0){
          L.geoJSON(geojson.data, {
            style: function(feature){
              return {
                fillColor: 'green',
                color:'white',
                opacity: 1,
                dashArray: '3',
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
          }}).addTo(mapInstance.current)
        }
      })
      .catch(err => setParkError("Sorry, no parks for this borough were found."))
  }
  
  useEffect(() => {
    // Initialize the map once the component mounts
    if(mapInstance.current) return 
    mapInstance.current = L.map(mapContainer.current).setView([40.7826, -73.9656],10)

    let osmAttribution = `&copy; <a href="http://www.openstreetmap.org/copyright">OpenStreetMap</a>`
    
    L.tileLayer(
      'https://tile.openstreetmap.org/{z}/{x}/{y}.png', {
      attribution: osmAttribution
    }).addTo(mapInstance.current)

    // Get the GeoJSON data for the Borough
    getBoroughData()
    return () => {
      // Cleanup the component map when the component unmounts
      mapInstance.current.remove()
      mapInstance.current = null;
    }

  }, [])

  return (
      <>
        {/* {borough.properties.boroname ? (
          <h3> {borough.properties.boroname} </h3>
        ):(<span> {boroughError} </span>)} */}
        <div ref={mapContainer} style={{height:'85vh', width:'95vw'}}>
        </div>
      </>
  )
}

export default BoroughDetailMap