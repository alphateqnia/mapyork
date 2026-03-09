import Axios from "..";

export default class CategoryApi {
    // Handles all HTTP CRUD calls against the /categories API endpoint
    
    static getCategory(categoryUrl){
        return Axios.get(`categories/${categoryUrl}/`);
    }

    static getAllCategories(){
        return Axios.get(`categories/`);
    }

}

