import Axios from "..";

class LibraryApi{
    // Handles HTTP CRUD ops against the /libraries/ API endpoint

    static getAllLibraries(){
        return Axios.get(`city/libraries/`)
    }

    static getLibrary(libraryLink){
        return Axios.get(`city/libraries/${libraryLink}`)
    }

    static addLibrary(new_library_data){
        return Axios.post(`city/libraries`, new_library_data)
    }

    static getLibrariesInBorough(boroughBounds){
        // let bbox = boroughBounds.join()
        console.log(`LibraryApi : boroughBounds: ${boroughBounds}`)
        return Axios.get(`city/libraries/?in_bbox=${boroughBounds}`)
    }
}

export default LibraryApi
