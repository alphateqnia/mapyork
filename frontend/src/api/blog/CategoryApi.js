import Axios from "..";

export default class CategoryApi {
    // Handles all HTTP CRUD calls against the /categories API endpoint
    
    static getCategory(categoryLink){
        return Axios.get(`blog/categories/${categoryLink}/`);
    }

    static getAllCategories(){
        return Axios.get(`blog/categories/`);
    }

}

