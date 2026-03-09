import Axios from "..";

class BoroughApi {
    // Handles HTTP CRUD operations against the /boroughs API endpoint

    static getAllBoroughs(){
        return Axios.get(`city/boroughs/`)
    }

    static getBorough(boroughLink){
        return Axios.get(`city/boroughs/${boroughLink}/`)
    }

}

export default BoroughApi