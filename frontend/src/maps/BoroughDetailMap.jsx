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

  let boroughCodeMapping = {
    'bx':'Bronx' // Complete mapping
  }

  const getBoroughData = async () =>{
    await BoroughApi.getBorough(boroughLink)
      .then(geojsonResponse => {
        setBorough(geojsonResponse.data)
        console.log(`Borough Center: ${borough.properties.center}`)
        if(geojsonResponse.data.properties.center){
          L.geojson(geojsonResponse.data, {})
            .bindPopup(function(layer){
              return layer.properties.boroname
            }).addTo(mapInstance.current)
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
    console.log("Hello Map!")
    // Initialize the map once the component mounts
    if(mapInstance.current) return 
    mapInstance.current = L.map(mapContainer.current).setView([40.7826, -73.9656],10)

    L.tileLayer(
      'https://tile.openstreetmap.org/{z}/{x}/{y}.png', {
      attribution: `&copy; <a href="http://www.openstreetmap.org/copyright">OpenStreetMap</a>`
    }).addTo(mapInstance.current)

    // Get the GeoJSON data for the Borough
    getBoroughData()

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