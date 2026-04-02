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

  // let boroughCodeMapping = {
  //   'bx':'Bronx' // Complete mapping
  // }
  
  const getBoroughData = () => {
    console.log(`getBoroughData() ... called`)
    BoroughApi.getBorough(boroughLink)
      .then(geojson => {
        setBorough(geojson.data)
        if(geojson.data.id){
          const geojsonLayer = L.geoJSON(geojson.data, {})
            .bindPopup(function(layer){
              return layer.feature.properties.boroname
            }).addTo(mapInstance.current)

          //Center the map to the centroid of the Borough
          mapInstance.current.fitBounds(geojsonLayer.getBounds())
        }
      })
      .catch(err => setBoroughError("Sorry, no matching Borough was found."))
  }

  const getLibrariesInBorough = async () => {
    await LibraryApi.getLibrariesInBorough(boroughLink)
      .then(geojson => setLibraries(geojson.data))
      .catch(err => setLibraryError("No matching Libraries data were found."))
  }

  const getParksInBorough = async () => {
    await ParkApi.getParksInBoroughBBox(borough.bbox)
      .then(geojson => {
        setParks(geojson.data)
        console.log(`Matching Parks: ${geojson.data.length}`)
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
    console.log(`Supposed to be post-getBoroughData() call.`)

    // if(borough.boroname){
    //   getLibrariesInBorough()
    //   getParksInBorough()
    // }else {
    //   setDataError("Sorry, no matching map data was found.")
    // }

    return () => {
      // Cleanup the component map when the component unmounts
      mapInstance.current.remove()
      mapInstance.current = null;
    }

  }, [])

  return (
      <>
        <h3>BoroughDetailMap</h3>
        <div ref={mapContainer} style={{height:'85vh', width:'95vw'}}>
        </div>
      </>
  )
}

export default BoroughDetailMap