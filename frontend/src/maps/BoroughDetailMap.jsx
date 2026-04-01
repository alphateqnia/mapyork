import React, {useState, useRef, useEffect} from 'react'
import L from 'leaflet'
import BoroughApi from '../api/city/BoroughApi'
import ParkApi from '../api/city/ParkApi'
import LibraryApi from '../api/city/LibraryApi'
import { useParams } from 'react-router-dom'

const BoroughDetailMap = () => {
  const boroughMap = useRef(null)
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

  let getBoroughData = () =>{
    BoroughApi.getBorough(boroughLink)
      .then(geojsonResponse => setBorough(geojsonResponse.data))
      .catch(err => setBoroughError("Sorry, no matching Borough was found."))
  }

  const getLibrariesInBorough = () => {
    let boro = "" // Use this API call
    LibraryApi.getLibrariesInBorough(boroughLink)
      .then(geojson => setLibraries(geojson.data))
      .catch(err => setLibraryError("No matching Libraries data were found."))
  }

  const getParksInBorough = () => {
    ParkApi.getParksInBoroughBBox(borough.bbox)
      .then(geojson => {
        setParks(geojson.data)
        console.log(`Matching Parks: ${geojson.data.length}`)
      })
      .catch(err => setParkError("Sorry, no parks for this borough were found."))
  }
  
  useEffect(() => {

    getBoroughData()

    if(borough.boroname){
      getLibrariesInBorough()
      getParksInBorough()
    }else {
      setDataError("Sorry, no matching map data was found.")
    }

  }, [])

  return (
    <>
      <h3>BoroughDetailMap</h3>
      <div ref={boroughMap} style={{height:'85vh', width:'95vw'}}>
      </div>
    </>
  )
}

export default BoroughDetailMap