import Axios from "..";

class ParkApi{
    // Handles all HTTP CRUD operations against the /parks/ API endpoint

    static getParksInBoroughBBox(boroBBox){
        return Axios.get(`city/parks/?in_bbox=${boroBBox.join()}`)
    }
    static getAllParks(){
        return Axios.get(`city/parks/`)
    }

    static getPark(parkLink){
        return Axios.get(`city/parks/${parkLink}/`)
    }

    static addNewPark(new_park_data){
        return Axios.post(`city/parks/`, new_park_data)
    }
}

export default ParkApi